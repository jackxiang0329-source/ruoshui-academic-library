#!/usr/bin/env python3
"""Sixth-round source cross-audit for Math Made Visual.

Scope: chapter/answer labels, source hygiene, stable mathematical corrections,
formatting diagnostics, and picture/term inventories.
Not a proof checker, original-image visual diff, or translation oracle.
"""
from pathlib import Path
from collections import Counter
import re
import sys
from qa_backmatter_archive import original_text, verify

verify()

root = Path(__file__).resolve().parent
paths = (
    ["main.tex","chapters/cover.tex","chapters/intro.tex"]
    + [f"chapters/ch{n:02}.tex" for n in range(1,21)]
    + ["chapters/partII.tex","chapters/partIII.tex",
       "chapters/references.tex","chapters/index_original.tex","chapters/authors.tex"]
)
archive_paths = {"chapters/references.tex","chapters/index_original.tex","chapters/authors.tex"}
files = {p:(original_text(p) if p in archive_paths else (root/p).read_text(encoding="utf-8")) for p in paths}
errors = []
warnings = []
source = "\n".join(files.values())

# A parser for escaped comments/braces, rather than blindly counting glyphs.
for path,body in files.items():
    depth = 0
    for line_number,line in enumerate(body.splitlines(),1):
        raw = re.split(r"(?<!\\)%",line,maxsplit=1)[0]
        for m in re.finditer(r"(?<!\\)[{}]",raw):
            depth += 1 if m.group(0)=="{" else -1
            if depth < 0:
                errors.append(f"{path}:{line_number}: extra closing brace")
                depth=0
    if depth:
        errors.append(f"{path}: unbalanced unescaped braces ({depth})")
    for token in ("**", "\uFFFD", "\u0000", "TODO", "FIXME",
                  "待翻译","待补充","草稿占位","插图占位","完整中文译稿"):
        if token in body:
            errors.append(f"{path}: draft/control marker {token!r}")
    if re.search(r"\\(?:begin|end)\{document\}",body) and path!="main.tex":
        errors.append(f"{path}: second document environment")

challenges=[]
for chapter in range(1,21):
    p=f"chapters/ch{chapter:02}.tex"
    actual=[f"{a}.{b}" for a,b in re.findall(r"\\challenge\{(\d+)\.(\d+)\}",files[p])]
    if actual!=[f"{chapter}.{k}" for k in range(1,len(actual)+1)]:
        errors.append(f"{p}: out-of-order challenge numbers")
    challenges+=actual
if len(challenges)!=102 or len(set(challenges))!=102:
    errors.append(f"Expected 102 unique challenges: {len(challenges)}, distinct {len(set(challenges))}")
answer=files["chapters/partIII.tex"]
groups=[int(n) for n in re.findall(r"\\solchapter\{(\d+)\}\{",answer)]
answers=re.findall(r"\\sol\{([^{}]+)\}",answer)
if groups != list(range(1,21)):
    errors.append(f"Wrong solution chapter sequence: {groups}")
if len(answers)!=101 or len(set(answers))!=101:
    errors.append(f"Wrong answer inventory: {len(answers)}/{len(set(answers))}")
wanted=set(challenges)-{"10.5","10.6"}
normal=set(answers)-{"10.5—10.6"}
if "10.5—10.6" not in answers or normal!=wanted:
    errors.append(f"Challenge-answer mismatch: missing={sorted(wanted-normal)} extra={sorted(normal-wanted)}")

chapter_figs = []
for n in range(1,21):
    p=f"chapters/ch{n:02}.tex"
    chapter_figs.extend(re.findall(r"\\origfig(?:large)?\{(\d+-\d+)\}",files[p]))
    chapter_figs.extend(f"{a}-{b}" for a,b in re.findall(
        r"\\includegraphics(?:\[[^\]]*\])?\{figures/fig-(\d+)-(\d+)\.pdf\}",files[p]))
p2=re.findall(r"\\parttwofig(?:large)?\{([^{}]+)\}",files["chapters/partII.tex"])
p3=re.findall(r"\\solfig(?:\[[^\]]*\])?\{([^{}]+)\}",answer)
if len(chapter_figs)!=184 or len(set(chapter_figs))!=184:
    errors.append(f"Incorrect Part I figure inventory: {len(chapter_figs)}")
if p2!=[str(i) for i in range(1,26)]:
    errors.append("Part II figures out of numeric order 1..25")
if len(p3)!=41 or len(set(p3))!=41:
    errors.append(f"Part III figure inventory wrong: {len(p3)}")
for p in paths:
    if "█" in files[p]:
        errors.append(f"{p}: black box placeholder glyph")

# Meaning-bearing caveats retained across the five prior review rounds.
must_contain={
    "chapters/ch03.tex":(r"n\ge3",),
    "chapters/ch18.tex":(r"a<b<2a",),
    "chapters/ch20.tex":(r"\boxed{h\le\sqrt3\,r}",r"原著题干写作"),
    "chapters/partIII.tex":(r"\sol{10.5—10.6}",r"\sol{16.2}",r"\sol{19.1}",r"\sol{20.7}"),
    "main.tex":(r"\documentclass{elegantbook}",r"\tableofcontents",r"\texorpdfstring{\quad}{ }"),
}
for path,checks in must_contain.items():
    for token in checks:
        if token not in files[path]:
            errors.append(f"{path}: missing reviewed invariant {token}")

bib=files["chapters/references.tex"]
references=sum(line.startswith(r"\noindent\hangindent") for line in bib.splitlines())
if references!=156:
    errors.append(f"Bibliography entries: {references}; expected 156")
idx=files["chapters/index_original.tex"]
terms=re.findall(r"\\noindent\\textbf\{(.+?)\}\\hfill\{\\footnotesize ([^}]+)\}\\par",idx)
if len(terms)<280 or len({t for t,_ in terms})!=len(terms):
    errors.append(f"Index has too few or duplicate terms ({len(terms)})")

# No declaration that the (unavailable here) latest private Release PDF has
# been visually inspected, or that all mathematically true claims are verified.
if warnings:
    for line in warnings:print("NOTE:",line)
if errors:
    print("Full-book sixth-round source audit FAILED:",file=sys.stderr)
    for e in errors:print(" -",e,file=sys.stderr)
    sys.exit(1)
print(f"Full-book QA 6/6 source OK: {len(challenges)} challenges / "
      f"{len(answers)} answers / {len(groups)} answer sections; "
      f"{len(chapter_figs)}+{len(p2)}+{len(p3)} figure calls; "
      f"{references} references / {len(terms)} index terms.")
