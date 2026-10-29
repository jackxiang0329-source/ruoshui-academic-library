#!/usr/bin/env python3
"""Check final terminology index and bibliography integrity, not external accuracy."""
from pathlib import Path
import re
import sys
from qa_backmatter_archive import original_text, verify

verify()

root = Path(__file__).resolve().parent
bib = original_text("chapters/references.tex")
idx = original_text("chapters/index_original.tex")
errors = []
references = [line for line in bib.splitlines() if line.startswith(r"\noindent\hangindent")]
if len(references) != 156:
    errors.append(f"Expected 156 bibliography entries; found {len(references)}")
for token in ["to appear", "homepage. html", "Synthese, 3(2)", "Cambridge, University Press"]:
    if token in bib:
        errors.append(f"Uncorrected bibliography token: {token}")
entries = re.findall(r"\\noindent\\textbf\{(.+?)\}\\hfill\{\\footnotesize ([^}]+)\}\\par", idx)
if len(entries) < 280:
    errors.append(f"Unexpectedly few index entries: {len(entries)}")
names = [term for term, _ in entries]
if len(names) != len(set(names)):
    errors.append("Duplicate Chinese index headwords remain")
for term, pages in entries:
    if not re.fullmatch(r"\d+(?:\s*[–-]\s*\d+)?(?:,\s*\d+(?:\s*[–-]\s*\d+)?)*", pages):
        errors.append(f"Index has malformed page list: {term} => {pages}")
        continue
    for segment in pages.split(","):
        pair = re.split(r"\s*[–-]\s*", segment.strip())
        bounds = [int(x) for x in pair]
        if not all(1 <= x <= 172 for x in bounds) or len(bounds) == 2 and bounds[0] > bounds[1]:
            errors.append(f"Index has invalid original page: {term} => {pages}")
expected_terms = ("圆锥", "圆锥曲线", "螺旋线", "平面螺线", "正切", "切线", "塞瓦线")
for term in expected_terms:
    if not any(term == name or term in name for name in names):
        errors.append(f"Missing terminology index term: {term}")
if errors:
    print("Bibliography/index validation FAILED", file=sys.stderr)
    for error in errors:
        print(" -", error, file=sys.stderr)
    sys.exit(1)
print(f"Bibliography/index validation OK: {len(references)} bibliographic entries; "
      f"{len(entries)} unique index terms; original-page values validated.")
