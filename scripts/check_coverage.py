#!/usr/bin/env python3
"""Static coverage check: NOT a XeLaTeX or mathematical proof verification."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent
question_files = [
    root / "chapters/01-hilbert-complete.tex",
    root / "chapters/01-hilbert-fourier.tex",
]
solution_files = [
    root / "solutions/01-hilbert-complete.tex",
    root / "solutions/01-hilbert-fourier.tex",
]
main = (root / "main.tex").read_text(encoding="utf-8")
expected = list(range(1, 42))
def collect(paths, macro):
    text = "\n".join(p.read_text(encoding="utf-8") for p in paths)
    return [int(x) for x in re.findall(r"\\" + macro + r"\{1\.(\d+)\}", text)]
for label, paths, macro in [
    ("questions", question_files, "Pb"),
    ("solutions", solution_files, "Sol"),
]:
    found = collect(paths, macro)
    if found != expected:
        print(f"ERROR: {label} expected 1..41, found {found}", file=sys.stderr)
        sys.exit(1)
    for p in paths:
        if f"\\input{{{p.relative_to(root).as_posix()}}}" not in main:
            sys.exit(f"ERROR: main.tex does not include {p}")
for p in [*question_files, *solution_files]:
    t = p.read_text(encoding="utf-8")
    begins = re.findall(r"\\begin\{([A-Za-z*]+)\}", t)
    ends = re.findall(r"\\end\{([A-Za-z*]+)\}", t)
    if sorted(begins) != sorted(ends):
        sys.exit(f"ERROR: environment counts differ in {p}")
print("PASS: 41 numbered questions and 41 solutions; inputs and environment counts verified.")
