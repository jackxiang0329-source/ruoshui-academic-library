#!/usr/bin/env python3
"""Static source preflight for the McCluskey–McMaster translation.

This is not a substitute for a full XeLaTeX build, source-page collation,
mathematical proof checking, or visual inspection of the PDF.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
INPUT = re.compile(r"\\(?:input|include)\s*\{([^}]+)\}")
ENVS = re.compile(r"\\(begin|end)\s*\{([^}]+)\}")
LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref)\*?\{([^}]+)\}")


def remove_comments(s: str) -> str:
    # Treat percent signs preceded by an odd backslash count as escaped.
    lines = []
    for line in s.splitlines():
        out = []
        for i, ch in enumerate(line):
            if ch == "%":
                j = i - 1
                while j >= 0 and line[j] == "\\":
                    j -= 1
                if (i - j - 1) % 2 == 0:
                    break
            out.append(ch)
        lines.append("".join(out))
    return "\n".join(lines)


def check_delimiters(path: Path, s: str) -> list[str]:
    problems = []
    brace_depth = 0
    env_stack: list[str] = []
    for i, ch in enumerate(s):
        if ch not in "{}":
            continue
        k = i - 1
        while k >= 0 and s[k] == "\\":
            k -= 1
        if (i - k - 1) % 2:
            continue
        brace_depth += 1 if ch == "{" else -1
        if brace_depth < 0:
            problems.append(f"{path.name}: stray closing brace")
            break
    if brace_depth:
        problems.append(f"{path.name}: brace balance {brace_depth}")
    for m in ENVS.finditer(s):
        typ, name = m.groups()
        if typ == "begin":
            env_stack.append(name)
        elif not env_stack:
            problems.append(f"{path.name}: unexpected end({name})")
        else:
            actual = env_stack.pop()
            if actual != name:
                problems.append(f"{path.name}: begin({actual}) / end({name})")
    if env_stack:
        problems.append(f"{path.name}: unclosed environments {env_stack!r}")
    for left, right in [(r"\[", r"\]"), (r"\(", r"\)")]:
        # Do not mistake LaTeX row spacing like \\\\[2pt] for display math.
        actual_left = len(re.findall(r"(?<!\\\\)" + re.escape(left), s))
        actual_right = len(re.findall(r"(?<!\\\\)" + re.escape(right), s))
        if actual_left != actual_right:
            problems.append(f"{path.name}: unmatched math delimiters {left} {right} ({actual_left}/{actual_right})")
    return problems


def collect_files() -> tuple[dict[Path, str], list[str]]:
    pending = [ROOT / "main.tex"]
    seen: dict[Path, str] = {}
    problems = []
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        if not path.is_file():
            problems.append(f"missing TeX input: {path.relative_to(ROOT)}")
            continue
        body = remove_comments(path.read_text(encoding="utf-8"))
        seen[path] = body
        for name in INPUT.findall(body):
            relative = Path(name + ("" if name.endswith(".tex") else ".tex"))
            if relative.is_absolute() or ".." in relative.parts:
                problems.append(f"{path.name}: unsafe input {name}")
            else:
                pending.append(ROOT / relative)
    return seen, problems


def math_regression() -> list[str]:
    problems = []
    ex = (ROOT / "chapters/ch11-uniform-examples.tex").read_text(encoding="utf-8")
    la = (ROOT / "chapters/ch11-uniform-series.tex").read_text(encoding="utf-8")
    if r"2n-n^2x" not in ex:
        problems.append("11.3.3 corrected second branch (2n-n^2x) missing")
    if r"\frac{I_2}{2\pi i}" not in la:
        problems.append("11.3.16 Laurent normalization 1/(2pi i) missing")
    # Exact area and endpoint checks for n=1..16 (independent of the text).
    for n in range(1, 17):
        t1 = Fraction(1, 2)  # integral(n^2*x, 0, 1/n)
        t2 = 2 * n * Fraction(1, n) - Fraction(n*n, 2) * (
            Fraction(4, n*n) - Fraction(1, n*n)
        )
        if t1 + t2 != 1 or 2*n - n*n*Fraction(1,n) != n \
                or 2*n - n*n*Fraction(2,n) != 0:
            problems.append(f"spike correction failed at n={n}")
    return problems


def main() -> int:
    files, problems = collect_files()
    labels: dict[str, Path] = {}
    refs: list[tuple[Path, str]] = []
    for path, s in files.items():
        problems.extend(check_delimiters(path, s))
        for m in LABEL.finditer(s):
            value = m.group(1)
            if value in labels:
                problems.append(f"duplicate label {value}: {labels[value].name} and {path.name}")
            else:
                labels[value] = path
        refs.extend((path, m.group(1)) for m in REF.finditer(s))
    for path, value in refs:
        if value not in labels:
            problems.append(f"{path.name}: undefined reference {value}")
    main_body = files.get(ROOT / "main.tex", "")
    if main_body.count(r"\documentclass") != 1 or main_body.count(r"\end{document}") != 1:
        problems.append("main.tex needs exactly one documentclass and end{document}")
    if len(files) < 55:
        problems.append(f"expected at least 55 linked TeX files; found {len(files)}")
    problems.extend(math_regression())
    print(f"Checked {len(files)} TeX files; {len(labels)} labels; {len(refs)} references")
    for item in problems:
        print("FAIL:", item, file=sys.stderr)
    if problems:
        return 1
    print("PASS static structure and recorded math regressions")
    print("NOT VERIFIED: full compilation, mathematics beyond recorded checks, source fidelity, visual PDF")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
