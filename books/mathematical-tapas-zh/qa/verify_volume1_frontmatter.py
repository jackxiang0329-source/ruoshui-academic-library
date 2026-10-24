#!/usr/bin/env python3
"""Structural regression for Volume I source pages 6--10; not full PDF QA."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT/"main.tex").read_text(encoding="utf-8")
FILES = [
    "volume1-original-imprint.tex",
    "volume1-original-foreword.tex",
    "volume1-original-notations.tex",
    "volume1-original-classification.tex",
]
sources = {
    name: (ROOT/"chapters"/name).read_text(encoding="utf-8")
    for name in FILES
}

# These inputs must occur once, in source order, before Chapter 1.
positions = []
for name in FILES:
    needle = r"\input{chapters/" + name + "}"
    assert MAIN.count(needle) == 1, (name, "not referenced exactly once")
    positions.append(MAIN.index(needle))
assert positions == sorted(positions)
assert positions[-1] < MAIN.index(r"\chapter{题目}\label{chap:volume-one}")

# Validate environment nesting, not only begin/end counts.
pattern = re.compile(r"\\(begin|end)\{([^}]+)\}")
for name, source in sources.items():
    stack=[]
    for match in pattern.finditer(source):
        direction, env = match.groups()
        if direction == "begin":
            stack.append(env)
        else:
            assert stack and stack.pop() == env, (name, env)
    assert not stack, (name, stack)
    assert "TODO" not in source and "待补" not in source

imprint=sources["volume1-original-imprint.tex"]
assert all(s in imprint for s in [
    "978-3-319-42185-8", "978-3-319-42186-5",
    "1615-2085", "2197-4144", "2016945771",
    "00A07", "26Axx", "26Bxx", "26Dxx",
    "15-XX", "52Axx", "90Cxx",
    "Springer International Publishing", "2016",
])
assert imprint.count(r"\\item ") == 7
foreword=sources["volume1-original-foreword.tex"]
assert "2014—2015" in foreword and "333" in foreword
assert "The American Mathematical Monthly" in foreword
assert "Quadrature" in foreword and r"\footnote{" in foreword

notes=sources["volume1-original-notations.tex"]
assert all(term in notes for term in [
    r"\mathbb R^*", r"\operatorname{tr}", r"\det A",
    r"\nabla f(a)", r"\binom nk", r"\wedge", "聚点"
])

classification=sources["volume1-original-classification.tex"]
assert "第1—75题" in classification
assert "第76—265题" in classification
assert "第266—333题" in classification
pattern_item=re.compile(
    r"\\item\s+\\textbf\{[^}]*\}\s*(.*?)(?=\\item\s+\\textbf\{|\\end\{itemize\})",
    re.DOTALL
)
groups=pattern_item.findall(classification)
expected_counts=[20,4,4,22,33,5,17,6,9,26,10,17,5,4,
                 13,9,16,7,48,19,15,14,11,6,24,8,8]
actual=[]
for group in groups:
    numbers=[int(x) for x in re.findall(r"\b\d+\b",group)]
    assert len(numbers)==len(set(numbers)), numbers
    assert all(1<=n<=333 for n in numbers)
    actual.append(len(numbers))
assert actual==expected_counts,(actual,expected_counts)
assert sum(actual)==380
print("PASS: Vol I original pages 1-10, imprint, foreword, notation and 27 topics")
print("PASS: 380 in-range original topic references and three difficulty bands")
print("Source content and full PDF mathematical review remain separate.")
