#!/usr/bin/env python3
"""Check the source index and chapter structure. No third-party dependencies."""
import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MISSING = {12, 37}  # confirmed missing printed pages 11 and 31
# PDF 37 is a duplicate of printed page 30, included in the source for problem 36.
PAGE_EXCEPTIONS = {36: ("30", "36-37")}
BLOCK = re.compile(
    r"\\begin\{lectureproblem\}\{(\d+)\}\{([^}]+)\}\{([^}]+)\}"
    r"(.*?)\\end\{lectureproblem\}\s*"
    r"\\begin\{lecturesolution\}(.*?)\\end\{lecturesolution\}", re.S
)
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")
REF = re.compile(r"第\s*(\d+)\s*题")
LIMITS = {"upper": 407, "lower": 442}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--require-second-pass', action='store_true', help='Require all recorded questions to have second-pass mathematical review.')
args = parser.parse_args()
errors = []
rows = []
refs = []
counts = {}

def check(ok, message):
    if not ok:
        errors.append(message)

def check_tex(s, label):
    # Lexical checks only; TeX macro expansion and syntax need XeLaTeX.
    clean = re.sub(r"(?<!\\)%[^\n]*", "", s)
    stack = []
    for kind, name in ENV.findall(clean):
        if kind == "begin":
            stack.append(name)
        elif not stack or stack.pop() != name:
            errors.append(f"{label}: environment mismatch {name}")
            break
    check(not stack, f"{label}: unclosed environment {stack}")
    clean = re.sub(r"\\[{}$%]", "", clean)
    level = 0
    for char in clean:
        if char == "{":
            level += 1
        elif char == "}":
            level -= 1
        if level < 0:
            break
    check(level == 0, f"{label}: unbalanced braces")
    check(clean.count("$") % 2 == 0, f"{label}: unbalanced dollar delimiters")
    check(clean.count(r"\[") == clean.count(r"\]"), f"{label}: display delimiters")

for chapter in range(1, 17):
    path = ROOT / f"ch{chapter:02}.tex"
    s = path.read_text(encoding="utf-8")
    vol = "upper" if chapter <= 9 else "lower"
    check_tex(s, path.name)
    check(len(re.findall(r'\\chapter\{', s)) == 1, f'{path.name}: expected one chapter')
    check(r'\setcounter{chapter}' not in s, f'{path.name}: chapter counter belongs in main.tex')
    blocks = BLOCK.findall(s)
    counts[chapter] = len(blocks)
    check(len(blocks) == s.count(r"\begin{lectureproblem}") ==
          s.count(r"\begin{lecturesolution}"), f"{path.name}: problem/solution mismatch")
    for i, a, b, q, ans in blocks:
        i = int(i)
        a, b = a.replace("--", "-"), b.replace("--", "-")
        check(bool(q.strip()) and bool(ans.strip()), f"{i}: empty problem or solution")
        check_tex(q, f'{i}: problem')
        check_tex(ans, f'{i}: solution')
        check((vol == "upper") == (i <= 409), f"{i}: incorrect volume")
        rows.append((vol, str(i), a, b))
        refs.extend((i, int(j)) for j in REF.findall(q + "\n" + ans))
        try:
            pa, pb = [int(x) for x in a.split("-")], [int(x) for x in b.split("-")]
            check(1 <= len(pa) <= 2 and 1 <= len(pb) <= 2 and
                  pa == sorted(pa) and pb == sorted(pb) and
                  min(pa) > 0 and 1 <= min(pb) <= max(pb) <= LIMITS[vol],
                  f"{i}: invalid page range {a}/{b}")
            check([n+6 for n in pa] == pb or PAGE_EXCEPTIONS.get(i) == (a,b),
                  f"{i}: unexpected page offset {a}/{b}")
        except ValueError:
            errors.append(f"{i}: invalid numeric page range {a}/{b}")

ids = [int(row[1]) for row in rows]
expected = [i for i in range(1, 758) if i not in MISSING]
check(ids == expected, "Original IDs must be unique, in order, with only documented gaps.")
id_set = set(ids)
for i, j in refs:
    check(j in id_set, f"{i}: unresolved numeric question reference {j}")
with (ROOT / "qa/source-map.tsv").open(encoding="utf-8", newline="") as fp:
    reader = csv.DictReader(fp, delimiter="\t")
    check(reader.fieldnames == ["volume", "original_id", "printed_page", "pdf_page",
                                "math_review", "build_review"], "unexpected ledger header")
    ledger = list(reader)
keys = ["volume", "original_id", "printed_page", "pdf_page"]
check([tuple(row[k] for k in keys) for row in ledger] == rows,
      "source-map.tsv differs from chapter metadata")
math_counts = Counter(row['math_review'] for row in ledger)
build_counts = Counter(row['build_review'] for row in ledger)
for row in ledger:
    check(row['math_review'] in {'first_pass', 'second_pass'}, f"{row['original_id']}: invalid math_review")
    check(row['build_review'] in {'pending', 'passed', 'failed'}, f"{row['original_id']}: invalid build_review")
if args.require_second_pass:
    check(math_counts == {'second_pass': len(expected)}, 'second-pass review incomplete')
for vol, chapters in [("upper", range(1,10)), ("lower", range(10,17))]:
    s = (ROOT / vol / "main.tex").read_text(encoding="utf-8")
    check_tex(s, vol + "/main.tex")
    actual = re.findall(r"\\input\{selected-exercises-solutions/ch(\d\d)\}", s)
    check(actual == [f"{n:02}" for n in chapters], f"{vol}: chapter inputs wrong")
    counters = re.findall(r'\\setcounter\{chapter\}\{(\d+)\}', s)
    check(counters == (['9'] if vol == 'lower' else []), f'{vol}: incorrect chapter counter')
    check(s.count(r'\begin{document}') == s.count(r'\end{document}') == 1,
          f'{vol}: incorrect document structure')
    check(r'\documentclass[' in s and ']{elegantbook}' in s,
          f'{vol}: ElegantBook document class missing')
    check(r'\input{lecture-notes/layout}' in s, f'{vol}: shared layout missing')
if errors:
    print("\n".join("ERROR: " + e for e in errors), file=sys.stderr)
    sys.exit(1)
print("PASS: 16 chapters, 755 problems and solutions, 2 documented gaps.")
print("Chapter counts:", counts)
print("Numeric references checked:", len(refs))
print("Source-map rows:", len(ledger))
print('Mathematical review states:', dict(math_counts))
print('Build review states:', dict(build_counts))
print("This is a static audit, not a mathematical proof or successful compilation.")
