#!/usr/bin/env python3
"""Structural regression for Volume I source pages 1--10; not full PDF QA."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT/"main.tex").read_text(encoding="utf-8")
FILES = [
    "volume1-original-imprint.tex",
    "volume1-original-foreword.tex",
    "volume1-original-notations.tex",
    "volume1-original-classification.tex",
]
BUNDLE = ROOT/"chapters"/"volume1-original-frontmatter.tex"
merged = BUNDLE.read_text(encoding="utf-8")
sources = {}
starts = re.findall(
    r"(?m)^% === BEGIN ORIGINAL: ([\w.-]+\.tex) ===$",
    merged,
)
ends = re.findall(
    r"(?m)^% === END ORIGINAL: ([\w.-]+\.tex) ===$",
    merged,
)
assert starts == ends == FILES, ("frontmatter source order/boundaries", starts, ends)
for name in FILES:
    pattern = re.compile(
        r"(?ms)^% === BEGIN ORIGINAL: " + re.escape(name) +
        r" ===\n% Legacy Git blob SHA: ([a-f0-9]{40})\n(.*?)"
        r"^% === END ORIGINAL: " + re.escape(name) + r" ===$"
    )
    matches = pattern.findall(merged)
    assert len(matches) == 1, ("missing/duplicate original", name)
    sha, wrapped = matches[0]
    assert wrapped.endswith("\n\n"), ("missing separator LF", name)
    source = wrapped[:-1]
    raw = source.encode("utf-8")
    actual = hashlib.sha1(
        b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    ).hexdigest()
    assert actual == sha, ("modified original Git blob", name, actual, sha)
    assert not (ROOT/"chapters"/name).exists(), ("obsolete split file", name)
    sources[name] = source

needle = r"\input{chapters/volume1-original-frontmatter.tex}"
assert MAIN.count(needle) == 1
assert MAIN.index(needle) < MAIN.index(r"\chapter{题目}\label{chap:volume-one}")
for name in FILES:
    assert r"\input{chapters/" + name + "}" not in MAIN, name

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
assert imprint.count(r"\item ") == 7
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
# Original Volume I PDF physical pp. 9-10, independently extracted
# item-by-item after Unicode ligature normalization; not copied from the
# translated index. Counts alone could miss substitutions with equal length.
source_index = """
208,209,210,211,212,233,234,235,236,238,239,240,241,243,244,249,250,257,266,327
72,178,304,305
65,66,99,103
57,128,133,134,135,136,137,196,207,208,223,226,265,288,298,313,320,321,322,325,330,333
43,44,45,46,47,50,51,53,54,55,56,59,60,119,121,123,124,125,126,127,130,131,132,140,141,142,165,214,215,245,287,293,294
237,241,242,262,263
61,62,63,110,149,258,259,260,261,273,278,279,280,284,317,318,319
14,22,52,67,84,85
30,106,107,108,138,139,276,277,289
6,23,25,26,28,29,33,34,35,39,40,41,42,43,81,89,102,104,105,111,112,119,225,282,283,290
74,147,206,213,216,225,227,232,245,324
75,152,153,154,155,231,237,246,247,248,249,250,262,263,315,328,329
64,150,151,157,295
77,78,79,80
1,2,3,4,5,7,16,36,76,83,84,86,209
8,9,10,11,15,17,19,268,269
31,34,49,113,114,116,117,122,128,144,146,245,285,291,292,326
68,143,158,159,161,224,302
69,70,71,73,148,157,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,189,190,191,192,199,200,201,202,203,204,205,206,207,222,295,296,297,298,299,300,301,302,307,309,310,313,323
48,58,74,145,153,197,198,217,218,219,220,228,229,230,247,248,312,332,333
33,52,67,115,118,129,156,163,213,214,215,281,286,314,316
73,173,179,180,181,182,184,185,186,187,188,303,308,311
175,176,177,182,183,197,198,199,200,306,320
12,13,14,27,267,270
18,20,21,24,32,87,88,90,91,92,93,94,95,96,97,98,100,101,202,271,272,273,274,275
251,252,253,254,255,256,264,331
37,38,41,109,120,121,124,221
""".strip().splitlines()
expected_numbers=[[int(v) for v in line.split(",")] for line in source_index]
assert len(expected_numbers)==27
actual_numbers=[]
for group in groups:
    numbers=[int(x) for x in re.findall(r"\b\d+\b",group)]
    assert len(numbers)==len(set(numbers)), numbers
    assert all(1<=n<=333 for n in numbers)
    actual_numbers.append(numbers)
assert actual_numbers == expected_numbers, [
    (i+1,actual,expected)
    for i,(actual,expected) in enumerate(zip(actual_numbers,expected_numbers))
    if actual!=expected
]
assert sum(len(x) for x in actual_numbers)==380
print("PASS: Vol I original pages 1-10, imprint, foreword, notation and 27 topics")
print("PASS: 380 in-range original topic references and three difficulty bands")
print("Source content and full PDF mathematical review remain separate.")
