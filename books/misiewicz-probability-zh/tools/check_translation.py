#!/usr/bin/env python3
"""Static source check for the private Misiewicz Chinese translation.

Not a XeLaTeX compilation and not an independent mathematical proof audit.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
SEEN = set()

def fail(s):
    ERRORS.append(s)

def strip_comments(src):
    return "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("%"))

def read_tex(path):
    full = ROOT / path
    if not full.is_file():
        fail(f"Missing TeX include: {path}")
        return ""
    return strip_comments(full.read_text(encoding="utf-8"))

def trace_inputs(path):
    if path in SEEN:
        return
    SEEN.add(path)
    s = read_tex(path)
    for relative in re.findall(r"\\input\{([^}]+)\}", s):
        target = relative if relative.endswith(".tex") else relative + ".tex"
        trace_inputs(target)

main = read_tex("main.tex")
if r"\documentclass" not in main or "elegantbook" not in main:
    fail("ElegantBook documentclass missing")
if r"\begin{document}" not in main or r"\end{document}" not in main:
    fail("Missing document boundaries")
if r"\version{6/6 全书初译}" not in main:
    fail("Expected batch version 4/6 missing")
trace_inputs("main.tex")
alltex = []
for folder in ("chapters", "figures"):
    alltex.extend(sorted((ROOT / folder).glob("*.tex")))
text = "\n".join(strip_comments(p.read_text(encoding="utf-8")) for p in alltex)
for env in ("proof", "enumerate", "description", "figure", "tikzpicture", "array", "aligned", "cases", "gathered", "equation"):
    starts = len(re.findall(r"\\begin\{" + env + r"\}", text))
    ends = len(re.findall(r"\\end\{" + env + r"\}", text))
    if starts != ends:
        fail(f"Unbalanced {env}: begin={starts}, end={ends}")
labels = re.findall(r"\\label\{([^}]+)\}", text)
dups = sorted(set(k for k in labels if labels.count(k) > 1))
if dups:
    fail("Duplicate labels: " + ", ".join(dups))
for required in ("thm:5-3", "thm:5-6", "lem:5-14", "thm:6-4", "thm:6-8", "thm:6-18", "thm:6-23", "thm:7-1", "thm:7-13", "thm:7-15", "thm:8-4", "thm:8-6", "thm:8-16", "thm:8-19"):
    if required not in labels:
        fail(f"Missing required theorem label: {required}")

EXPECTED = {
    "ch05-1-exercises.tex": (256, 18),
    "ch05-2-exercises.tex": (274, 7),
    "ch05-3-exercises.tex": (281, 13),
    "ch05-4-exercises.tex": (294, 8),
    "ch06-1-exercises.tex": (302, 14),
    "ch06-2-exercises.tex": (316, 6),
    "ch06-3-exercises.tex": (322, 8),
    "ch06-4-exercises.tex": (330, 6),
    "ch07-1-exercises.tex": (336, 3),
    "ch07-2-exercises.tex": (339, 6),
    "ch07-3-exercises.tex": (345, 10),
    "ch08-1-exercises.tex": (355, 6),
    "ch08-3-exercises.tex": (361, 6),
    "ch08-4-exercises.tex": (367, 9),
}
count_sum = 0
for filename, (start, count) in EXPECTED.items():
    s = read_tex("chapters/" + filename)
    start_match = re.search(r"\\begin\{enumerate\}\[[^\]]*start=(\d+)", s)
    if not start_match or int(start_match.group(1)) != start:
        fail(f"{filename}: expected start {start}")
    depth = 0
    actual = 0
    for token in re.finditer(r"\\begin\{enumerate\}|\\end\{enumerate\}|\\item(?=\s|\[)", s):
        match = token.group()
        if match.startswith(r"\begin"):
            depth += 1
        elif match.startswith(r"\end"):
            depth -= 1
        elif depth == 1:
            actual += 1
    if depth:
        fail(f"{filename}: unclosed enumerations")
    if actual != count:
        fail(f"{filename}: expected {count} problems, got {actual}")
    count_sum += actual


END_MATTER = [
    "chapters/ch09-hints-01.tex",
    "chapters/ch09-hints-02.tex",
    "chapters/ch09-hints-03.tex",
    "chapters/ch09-hints-04.tex",
    "chapters/ch09-hints-05.tex",
    "chapters/ch09-hints-06.tex",
    "chapters/appendix-normal-table.tex",
    "chapters/references.tex",
    "chapters/book-index.tex",
]
for item in END_MATTER:
    if item not in SEEN:
        fail(f"Missing end-matter from main.tex: {item}")
hints = "\\n".join(read_tex(f) for f in END_MATTER if "ch09-hints" in f)
authors_hints = re.findall(r"\\\\item\\[\\\\textbf\\{(\\d+)\\.", hints)
if len(authors_hints) < 100:
    fail(f"Only {len(authors_hints)} numbered chapter-9 hints detected")
reftext = read_tex("chapters/references.tex")
if len(re.findall(r"\\\\bibitem\\{", reftext)) != 19:
    fail("Expected 19 original bibliography entries")
table = read_tex("chapters/appendix-normal-table.tex")
if "0.8&.7881" not in table or "0.8051" not in table:
    fail("Normal distribution table missing expected 0.8 row")

if "第6/6批" not in (ROOT / "progress.md").read_text(encoding="utf-8"):
    fail("Batch-6 progress entry missing")
if ERRORS:
    print("STATIC CHECK FAILED")
    for err in ERRORS:
        print("  -", err)
    sys.exit(1)
print(f"Static check OK; {len(SEEN)} included files, {len(labels)} labels, {count_sum} exercises in batches 4–5, plus book-end documents.")
print("This is not an XeLaTeX or PDF quality certificate.")
