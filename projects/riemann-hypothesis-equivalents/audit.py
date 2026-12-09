#!/usr/bin/env python3
"""核对百条讲义结构与第083条有限区间；不是数学证明检查器。"""
from pathlib import Path
import re
from math import gcd

source = Path(__file__).with_name("main.tex").read_text(encoding="utf-8")
entries = re.findall(r"\\section\{判据 (\d+)", source)
assert entries == [f"{i:03d}" for i in range(1, 101)]
labels = re.findall(r"\\label\{([^}]+)\}", source)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)) <= set(labels)
for title in ("RH 推出判据", "判据推出 RH"):
    assert source.count(r"\paragraph{" + title + "}") == 100
assert source.count(r"\textbf{文献定位：}") == 100
assert r"\textbf{双向证明路线：}" not in source
stack = []
for op, name in re.findall(r"\\(begin|end)\{([^}]+)\}", source):
    if op == "begin":
        stack.append(name)
    else:
        assert stack and stack.pop() == name, name
assert not stack

q, D, d, f3, p = 1, 1, 0, 1, 0
for n in range(1, 30):
    if n > 1:
        j = n - 1
        d = 2*j*d - 2*(-1)**j*D
        D *= 2*j
        g = gcd(q, n)
        p += int(g == 1)
        q = q//g*n
        f3 *= 2*n+3
    l = q.bit_length()-1
    assert p*p*(d*l-n*D) < f3, n
print("100 条结构核查、交叉引用、环境配对及第083条 n=1..29 整数核验通过。")
