#!/usr/bin/env python3
"""Final cross-book source QA.

Checks challenge/answer alignment, structure and common draft artifacts.
Deliberately does not claim to prove every equation or visually audit PDFs.
"""
from pathlib import Path
import re
import sys
from qa_backmatter_archive import original_text, verify

verify()

root = Path(__file__).resolve().parent
chapter_files = [root / "chapters" / f"ch{i:02}.tex" for i in range(1, 21)]
errors = []
challenges = []

for chapter_no, path in enumerate(chapter_files, 1):
    if not path.is_file():
        errors.append(f"Missing chapter source: {path.name}")
        continue
    src = path.read_text(encoding="utf-8")
    if not re.search(r"\\chapter(?:\[[^\]]*\])?\{", src):
        errors.append(f"Missing chapter heading: {path.name}")
    ids = re.findall(r"\\challenge\{(\d+)\.(\d+)\}", src)
    actual = [f"{a}.{b}" for a,b in ids]
    expected = [f"{chapter_no}.{i}" for i in range(1,len(actual)+1)]
    if not actual or actual != expected:
        errors.append(f"{path.name} challenge order inconsistent: {actual}")
    challenges.extend(actual)

if len(challenges) != 102 or len(set(challenges)) != 102:
    errors.append(f"Expected 102 distinct challenges, found {len(challenges)}")

answers = (root / "chapters/partIII.tex").read_text(encoding="utf-8")
groups = re.findall(r"\\solchapter\{(\d+)\}\{([^{}]+)\}", answers)
if [int(k) for k,_ in groups] != list(range(1,21)):
    errors.append("Solution chapter headings must run 1..20 exactly once")
solution_ids = re.findall(r"\\sol\{([^{}]+)\}", answers)
expected_answers = set(challenges) - {"10.5","10.6"}
if len(solution_ids) != 101 or len(set(solution_ids)) != 101:
    errors.append(f"Expected 101 distinct solution titles; found {len(solution_ids)}")
if solution_ids.count("10.5—10.6") != 1:
    errors.append("Solutions 10.5/10.6 must share the documented joint title")
normalized = [x for x in solution_ids if x != "10.5—10.6"]
if set(normalized) != expected_answers:
    errors.append(
        f"Challenge/solution discrepancy: missing={sorted(expected_answers-set(normalized))}, "
        f"extra={sorted(set(normalized)-expected_answers)}"
    )
# Chapter numbers must progress monotonically through the solution section.
sol_order = [(int(m.group(1)),m.start()) for m in
             re.finditer(r"\\solchapter\{(\d+)\}\{",answers)]
for index,(num,start) in enumerate(sol_order):
    end = sol_order[index+1][1] if index+1 < len(sol_order) else len(answers)
    for m in re.finditer(r"\\sol\{(\d+)\.",answers[start:end]):
        if int(m.group(1)) != num:
            errors.append(f"Solution of chapter {m.group(1)} in section {num}")

front = (root / "main.tex").read_text(encoding="utf-8")
sources = [("main.tex",front)]
for p in chapter_files + [root / "chapters" / p for p in
    ("intro.tex","partII.tex","partIII.tex")]:
    if p.is_file():
        sources.append((p.name,p.read_text(encoding="utf-8")))
for archived in ("chapters/references.tex","chapters/index_original.tex","chapters/authors.tex"):
    sources.append((archived,original_text(archived)))
draft_tokens = (
    "TODO", "FIXME", "待翻译", "待补充", "插图占位", "本累计版",
    "完整中文译稿", "翻译草稿", "尚未译完"
)
for name,src in sources:
    for token in draft_tokens:
        if token in src:
            errors.append(f"{name}: lingering draft-language token {token}")
    for token in ("\uFFFD", "\x00"):
        if token in src:
            errors.append(f"{name}: invalid replacement/control character")
if r"\boxed{h\le\sqrt3\,r}" not in (root/"chapters/ch20.tex").read_text(encoding="utf-8"):
    errors.append("The corrected cone inequality in Challenge 20.7 is missing")
if "原著题干写作" not in (root/"chapters/ch20.tex").read_text(encoding="utf-8"):
    errors.append("The original misprint disclosure in Challenge 20.7 is missing")

if errors:
    print("Final manuscript source QA FAILED:",file=sys.stderr)
    for error in errors:
        print(" -",error,file=sys.stderr)
    sys.exit(1)
print(f"Final manuscript source QA OK: {len(chapter_files)} chapters, "
      f"{len(challenges)} challenges, {len(solution_ids)} answer titles, "
      "20 solution sections; no prohibited draft tokens.")
