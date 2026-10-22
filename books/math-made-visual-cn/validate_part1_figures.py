#!/usr/bin/env python3
"""Check numbering and structural integrity of the first 184 figure PDFs.

Run after restore_figures.sh. Does NOT visually inspect crop rectangles.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
counts = (5,10,11,7,6,7,7,12,4,15,7,11,11,4,8,7,7,18,17,10)
macro = re.compile(r"\\(?:origfiglarge|origfig)\{(\d+-\d+)\}\{(\.?\d+(?:\.\d+)?)\}\{")
direct = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{figures/fig-(\d+)-(\d+)\.pdf\}")
reference = re.compile(r"图\s*~?\s*(\d{1,2})\.(\d{1,2})")
errors, ids, sources = [], set(), []

def caption(text, opening):
    depth = 0
    for index in range(opening, len(text)):
        if index > 0 and text[index-1] == "\\":
            continue
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[opening+1:index]
    return None

for ch, number in enumerate(counts, 1):
    name = f"chapters/ch{ch:02}.tex"
    source = (root/name).read_text(encoding="utf-8")
    sources.append(source)
    calls = []
    for m in macro.finditer(source):
        calls.append((m.start(),m[1]))
        if not 0 < float(m[2]) <= 1:
            errors.append(f"{name}: invalid width of figure {m[1]}")
        if not (caption(source,m.end()-1) or "").strip():
            errors.append(f"{name}: missing caption on {m[1]}")
    manuals = list(direct.finditer(source))
    if ch == 1:
        if len(manuals) != 2 or source.count(r"\begin{figure}") != 2 or source.count(r"\caption{") != 2:
            errors.append("Chapter 1 should have two separately captioned figures")
    elif manuals or r"\begin{figure}" in source:
        errors.append(f"{name}: unexpected manual figure")
    calls += [(m.start(),f"{m[1]}-{m[2]}") for m in manuals]
    actual = [x for _,x in sorted(calls)]
    expected = [f"{ch}-{i}" for i in range(1,number+1)]
    if actual != expected:
        errors.append(f"{name}: expected {expected} but found {actual}")
    for fid in actual:
        if fid in ids:
            errors.append(f"duplicate figure ID: {fid}")
        ids.add(fid)
        file = root/"figures"/f"fig-{fid}.pdf"
        if not file.is_file():
            errors.append(f"missing {file.name}")
        else:
            with file.open("rb") as stream:
                if stream.read(5) != b"%PDF-":
                    errors.append(f"invalid PDF header: {file.name}")

for i,source in enumerate(sources,1):
    for m in reference.finditer(source):
        if f"{m[1]}-{m[2]}" not in ids:
            errors.append(f"ch{i:02}: missing text-referenced figure {m[1]}.{m[2]}")
if len(ids)!=184:
    errors.append(f"expected 184 figure IDs; found {len(ids)}")
ii = (root/"chapters/partII.tex").read_text(encoding="utf-8")
iii = (root/"chapters/partIII.tex").read_text(encoding="utf-8")
ii_ids = re.findall(r"\\parttwofig(?:large)?\{([^{}]+)\}",ii)
iii_ids = re.findall(r"\\solfig(?:\[[^\]]*\])?\{([^{}]+)\}",iii)
if ii_ids != [str(x) for x in range(1,26)]:
    errors.append("Part II needs 25 consecutively numbered figures")
if len(iii_ids)!=41 or len(set(iii_ids))!=41:
    errors.append("Part III needs 41 uniquely named figure groups")
if errors:
    print("Part I figure validation FAILED", file=sys.stderr)
    for error in errors:
        print(" -",error,file=sys.stderr)
    sys.exit(1)
print("Part I figure validation OK: 184 figures in 20 chapters; 25 Part II; 41 Part III.")
