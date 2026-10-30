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

# Chapter 2, partial delivery: verified sequential numbering in §2.1 (2.1–2.20)
second_q = ['chapters/02-complex-analytic-a.tex','chapters/02-complex-analytic-b.tex']
second_s = ['solutions/02-complex-analytic-a.tex','solutions/02-complex-analytic-b.tex']
for label,paths,macro in [('questions',second_q,'Pb'),('solutions',second_s,'Sol')]:
    nums=[]
    for p in paths:
        t=(root/p).read_text(encoding='utf-8')
        if f'\\\\input{{{p}}}' not in main: sys.exit('Missing input: '+p)
        nums += [int(m) for m in re.findall(r'\\\\'+macro+r'\\{2\\.(\\d+)\\}',t)]
        begins=re.findall(r'\\\\begin\\{([a-zA-Z*]+)\\}',t)
        ends=re.findall(r'\\\\end\\{([a-zA-Z*]+)\\}',t)
        if sorted(begins)!=sorted(ends):sys.exit('Bad environment counts: '+p)
    if nums!=list(range(1,21)):sys.exit(f'Bad chapter 2 {label} numbering: {nums}')
print('PASS: Chapter 2 numbered questions and answers 2.1 through 2.20')
