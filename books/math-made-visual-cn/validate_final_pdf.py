#!/usr/bin/env python3
"""PDF preflight after successful XeLaTeX; never substitutes for visual review."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("main.pdf")
if not pdf.is_file() or pdf.stat().st_size < 1_000_000:
    raise SystemExit("PDF missing or implausibly small")
with pdf.open("rb") as fh:
    if fh.read(5)!=b"%PDF-":
        raise SystemExit("PDF file signature invalid")

for cmd in ("pdfinfo","pdftotext"):
    if not shutil.which(cmd):
        raise SystemExit(f"Required PDF preflight tool not installed: {cmd}")
meta=subprocess.check_output(["pdfinfo",str(pdf)],text=True,errors="replace")
def info(name):
    hit=re.search(rf"(?m)^{re.escape(name)}:\s*(.+)$",meta)
    if not hit:raise SystemExit(f"Missing PDF metadata: {name}")
    return hit.group(1).strip()
pages=int(info("Pages"))
if not 150<=pages<=300:
    raise SystemExit(f"Unexpected page count: {pages}")
if info("Encrypted").lower().startswith("yes"):
    raise SystemExit("Release PDF should not be encrypted")
page_size=info("Page size")
numbers=re.findall(r"\d+(?:\.\d+)?",page_size)
if len(numbers)<2 or not (593<float(numbers[0])<597 and 840<float(numbers[1])<844):
    raise SystemExit(f"Unexpected non-A4 page geometry: {page_size}")
out=subprocess.check_output(["pdftotext","-layout","-enc","UTF-8",str(pdf),"-"])
txt=out.decode("utf-8",errors="replace")
plain=re.sub(r"\s+","",txt)
if len(plain)<20_000:
    raise SystemExit(f"Too little extractable PDF text: {len(plain)} chars")
for needle in ("数学可视化","海伦公式","参考文献","挑战题"):
    if needle not in plain:
        raise SystemExit(f"Missing expected extractable PDF section/text: {needle}")
# Report, but do not label graphics-heavy or intentionally empty pages as bad.
sparse=[i+1 for i,v in enumerate(txt.split("\f")[:pages]) if len(re.sub(r"\s+","",v))<15]
print(f"Final PDF QA 6/6 OK: {pages} A4 pages, {pdf.stat().st_size} bytes, "
      f"{len(plain)} extractable nonspace characters.")
if sparse:
    print(f"Review visually: {len(sparse)} pages have little text "
          f"(could be illustrations/front matter): {sparse[:35]}")
