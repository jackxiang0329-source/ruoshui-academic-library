#!/usr/bin/env python3
"""Only static structural QA. No claims about maths, compilation or PDF."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent
questions = [
    "chapters/01-hilbert-complete.tex",
    "chapters/01-hilbert-fourier.tex",
    "chapters/01-linear-operators-a.tex",
    "chapters/01-linear-operators-b.tex",
    "chapters/01-linear-operators-c.tex",
    "chapters/01-linear-operators-d.tex",
    "chapters/01-linear-operators-f.tex",
    "chapters/01-linear-operators-g.tex",
    "chapters/01-linear-operators-h.tex",
]
solutions = [
    "solutions/01-hilbert-complete.tex",
    "solutions/01-hilbert-fourier.tex",
    "solutions/01-linear-operators-a.tex",
    "solutions/01-linear-operators-b.tex",
    "solutions/01-linear-operators-c.tex",
    "solutions/01-linear-operators-d.tex",
    "solutions/01-linear-operators-e.tex",
    "solutions/01-linear-operators-f.tex",
    "solutions/01-linear-operators-g.tex",
    "solutions/01-linear-operators-h.tex",
    "solutions/01-linear-operators-i.tex",
]
main = (root / "main.tex").read_text(encoding="utf-8")
expected = list(range(1, 133))
for label, paths, macro in [("questions", questions, "Pb"), ("solutions", solutions, "Sol")]:
    found = []
    for p in paths:
        source = (root / p).read_text(encoding="utf-8")
        found += [int(n) for n in re.findall(r"\\" + macro + r"\{1\.(\d+)\}", source)]
        if f"\\input{{{p}}}" not in main:
            sys.exit(f"FAIL: main.tex missing input {p}")
        begins = re.findall(r"\\begin\{([a-zA-Z*]+)\}", source)
        ends = re.findall(r"\\end\{([a-zA-Z*]+)\}", source)
        if sorted(begins) != sorted(ends):
            sys.exit(f"FAIL: environment counts inconsistent in {p}")
    if found != expected:
        sys.exit(f"FAIL: {label} numbering {found}; expected {expected}")
print("PASS: 132 consecutive unique original problem numbers and matching solutions; main.tex input and simple environment check.")
