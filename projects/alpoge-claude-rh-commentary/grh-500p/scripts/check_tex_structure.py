#!/usr/bin/env python3
"""主稿静态检查与无损展开；不代替 XeLaTeX 或数学核验。"""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
INPUT = re.compile(r"\\input\s*\{(chapters/[^{}]+)\}")
CHAPTER = re.compile(r"\\chapter\s*\{")
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref|nameref)\s*\{([^{}]+)\}")

def strip_comments(source):
    return re.sub(r"(?<!\\)%[^\n]*", "", source)

def span(name):
    m = re.fullmatch(r"chapters/(\d+)(?:_(\d+))?_.+", name)
    if not m:
        raise ValueError("不能识别章节区间：" + name)
    lo, hi = int(m[1]), int(m[2] or m[1])
    if hi < lo:
        raise ValueError("逆序章节区间：" + name)
    return lo, hi

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def audit(root):
    main = (root / "main.tex").read_text(encoding="utf-8")
    inputs = INPUT.findall(strip_comments(main))
    problems, numbers, records = [], [], []
    labels, refs = defaultdict(list), defaultdict(list)
    sources = {"main.tex": main}
    for name in inputs:
        path = root / (name + ".tex")
        lo, hi = span(name)
        numbers.extend(range(lo, hi + 1))
        if not path.is_file():
            problems.append("缺失输入：" + name)
            continue
        raw = path.read_bytes()
        s = raw.decode("utf-8")
        sources[name] = s
        actual = len(CHAPTER.findall(strip_comments(s)))
        if actual != hi - lo + 1:
            problems.append(f"{name}: 章命令{actual}，预期{hi-lo+1}")
        if re.search(r"\\(?:input|include)\s*\{", strip_comments(s)):
            problems.append("需要人工核验嵌套输入：" + name)
        records.append({"path": name + ".tex", "first": lo, "last": hi,
                        "chapter_commands": actual, "blob": git_blob(raw)})
    if len(inputs) != len(set(inputs)):
        problems.append("重复章节输入")
    if numbers != list(range(19, 709)):
        problems.append("章号未完整连续覆盖19—708")
    for name, source in sources.items():
        for i, line in enumerate(strip_comments(source).splitlines(), 1):
            for k in LABEL.findall(line):
                labels[k].append(f"{name}:{i}")
            for k in REF.findall(line):
                refs[k].append(f"{name}:{i}")
    dup = {k: v for k, v in labels.items() if len(v) > 1}
    missing = {k: v for k, v in refs.items() if k not in labels}
    if dup:
        problems.append("重复标签")
    if missing:
        problems.append("未定义交叉引用")
    result = {"inputs": len(inputs), "numbered_chapters": len(numbers),
              "chapter_commands": sum(r["chapter_commands"] for r in records),
              "labels": len(labels), "refs": sum(map(len, refs.values())),
              "duplicate_labels": dup, "undefined_refs": missing,
              "problems": problems, "files": records}
    return main, sources, inputs, result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--merge", action="store_true", help="生成单一候选源，不覆盖主稿")
    args = parser.parse_args()
    source, sources, inputs, result = audit(ROOT)
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    (out / "structure.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f'输入{result["inputs"]}，编号{result["numbered_chapters"]}，章命令{result["chapter_commands"]}')
    if result["problems"]:
        print(json.dumps({k:v for k,v in result.items() if k != "files"}, ensure_ascii=False, indent=2))
        return 1
    if args.merge:
        # 仅展开未注释的完整独立 input 行。其余原文不动。
        expanded = []
        seen = []
        for line in source.splitlines(keepends=True):
            matches = INPUT.findall(strip_comments(line))
            if not matches:
                expanded.append(line)
                continue
            m = re.fullmatch(r"\s*\\input\s*\{(chapters/[^{}]+)\}\s*(?:%[^\n]*)?\n?", line)
            if not m:
                raise ValueError("输入命令不是独立行，拒绝自动展开：" + line)
            name = m[1]
            seen.append(name)
            expanded.append("\n% 原始文件：" + name + ".tex\n")
            expanded.append(sources[name])
            if not sources[name].endswith("\n"):
                expanded.append("\n")
        if seen != inputs:
            raise ValueError("展开顺序不一致")
        merged = "".join(expanded)
        if INPUT.search(strip_comments(merged)):
            raise ValueError("仍有未展开章节")
        if len(CHAPTER.findall(strip_comments(merged))) != 690:
            raise ValueError("展开后章数不一致")
        (out / "merged.tex").write_text(merged, encoding="utf-8")
        print("候选单文件 build/merged.tex；尚未编译，禁止视为定稿。")
    print("静态检查通过；不表示 XeLaTeX 或数学证明通过。")
    return 0

if __name__ == "__main__":
    sys.exit(main())
