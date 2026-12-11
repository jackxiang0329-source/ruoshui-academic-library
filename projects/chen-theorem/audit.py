#!/usr/bin/env python3
"""结构及有限整数回归；不是解析证明的机器验证。"""
from pathlib import Path
from fractions import Fraction
import re
import sys
import runpy

# 本脚本以 assert 表达有限数学断言，禁止 -O 或 PYTHONOPTIMIZE 静默跳过。
if not __debug__:
    raise SystemExit("禁止使用优化模式运行数学审计（请移除 -O / PYTHONOPTIMIZE）")

root = Path(__file__).resolve().parent
tex = (root / "main.tex").read_text(encoding="utf-8")
bib = (root / "references.bib").read_text(encoding="utf-8")
labels = re.findall(r"\\label\{([^}]+)\}", tex)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\ref\{([^}]+)\}", tex)) <= set(labels)
keys = set(re.findall(r"@\w+\{([^,]+),", bib))
cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", tex) for k in group.split(",")}
assert cites == keys
stack = []
for typ, name in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
    if typ == "begin":
        stack.append(name)
    else:
        assert stack and stack.pop() == name, name
assert not stack
# 章节重组后，以稳定章标签核查结构，而非沿用原先五章的断言。
chapter_labels = re.findall(r"\\chapter\{[^}]+\}\\label\{(ch:[^}]+)\}", tex)
assert chapter_labels == [
    "ch:scope", "ch:finite", "ch:1966", "ch:1973base",
    "ch:conversion", "ch:remainder", "ch:mainterm", "ch:theoremone",
    "ch:theoremtwo", "ch:1978", "ch:half", "ch:strong",
    "ch:mixed", "ch:verification",
], chapter_labels
# 仅检查显式 LaTeX 引用，不把无环性误作数学独立性或完整性。
nodes = re.findall(
    r"\\begin\{(?:cllemma|clprop)\}\[[^\n]*?\]\\label\{([^}]+)\}"
    r"([\s\S]*?)\\end\{proof\}", tex)
assert len(nodes) == len(re.findall(r"\\begin\{proof\}", tex))
proof_index = {label: i for i, (label, _) in enumerate(nodes)}
assert len(proof_index) == len(nodes)
edges = {
    label: set(re.findall(r"\\ref\{([^}]+)\}", body)) & proof_index.keys()
    for label, body in nodes
}
# 所有显式证明间引用须指向本书已在前文出现的结论。
assert all(proof_index[dep] < proof_index[label]
           for label, deps in edges.items() for dep in deps), "出现前向证明依赖"
print(f"结构检查：{len(chapter_labels)}章、{len(nodes)}项编号证明、"
      f"{sum(map(len, edges.values()))}条显式证明依赖")
assert Fraction("9.976") - (Fraction("15.355") + Fraction("4.4")) / 2 == Fraction("0.0985")

assert not re.search(r"\\(?:AA|PP|ind|lcm)(?![A-Za-z])", tex)

if "--log" in sys.argv:
    log = Path(sys.argv[sys.argv.index("--log")+1]).read_text(errors="replace")
    bad = r"undefined references|undefined citations|Citation .* undefined|Reference .* undefined|Missing character:|Overfull \\[hv]box|LaTeX Error|Rerun to get cross-references right"
    assert not re.search(bad, log, re.I), "编译日志存在待修问题"
    print("通过：最终 TeX 日志检查")
    sys.exit(0)

if sys.argv[1:] == ["--structure-only"]:
    print("通过：仅源码结构、书目与显式依赖检查")
    sys.exit(0)
if sys.argv[1:]:
    raise SystemExit("用法：python audit.py [--structure-only | --log main.log]")

# 独立数学入口可不依赖LaTeX环境运行；数学断言与专项范围保留。
runpy.run_path(str(root / "audit_math.py"), run_name="__main__")
