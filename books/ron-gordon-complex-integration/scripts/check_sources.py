#!/usr/bin/env python3
"""Static structure check for the independent Ron Gordon Chinese TeX book."""
from __future__ import annotations
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.tex"

def strip_comments(src: str) -> str:
    return "\n".join(re.split(r"(?<!\\)%", line, 1)[0]
                     for line in src.splitlines())

def check_tex(path: pathlib.Path) -> list[str]:
    src = strip_comments(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    depth = 0
    for char in src:
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth < 0:
                errors.append(f"{path}: unexpected closing brace")
                break
    if depth != 0:
        errors.append(f"{path}: unbalanced TeX braces ({depth})")
    stack: list[str] = []
    for action, env in re.findall(r"\\(begin|end)\{([^}]+)\}", src):
        if action == "begin":
            stack.append(env)
        elif not stack or stack.pop() != env:
            errors.append(f"{path}: mismatched closing environment {env}")
            break
    if stack:
        errors.append(f"{path}: unclosed environments: {stack}")
    return errors

def main() -> int:
    errors: list[str] = []
    if not MAIN.is_file():
        print("ERROR: main.tex missing", file=sys.stderr)
        return 1
    main = strip_comments(MAIN.read_text(encoding="utf-8"))
    refs = re.findall(r"\\input\{([^}]+)\}", main)
    if len(refs) != len(set(refs)):
        errors.append("duplicate \\input reference in main.tex")
    sources = [MAIN]
    for ref in refs:
        path = ROOT / (ref if ref.endswith(".tex") else ref + ".tex")
        if not path.is_file():
            errors.append(f"referenced TeX file is missing: {ref}")
        else:
            sources.append(path)
    for path in sources:
        errors.extend(check_tex(path))
    ch = ROOT / "chapters/ch01-01.tex"
    if ch.is_file():
        body = ch.read_text(encoding="utf-8")
        numbers = re.findall(r"\\tag\{(1\.\d+)\}", body)
        expected = [f"1.{n}" for n in range(1, 15)]
        if numbers != expected:
            errors.append(f"chapter formula numbers {numbers} != {expected}")
    else:
        errors.append("chapter 1 source missing")
    if errors:
        for error in errors:
            print("ERROR:", error, file=sys.stderr)
        return 1
    print(f"PASS: {len(sources)} TeX files; all main inputs exist; formula (1.1)--(1.14) sequential")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
