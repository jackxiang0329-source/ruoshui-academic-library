#!/usr/bin/env python3
"""Static smoke checks: references, included sources, and source-range bookkeeping.
Run in GitHub Actions; this intentionally does not pretend to validate proofs.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
problems = []
errors = []
for relative in re.findall(r"\\input\{([^}]+)\}", main):
    if not (ROOT / (relative + ".tex")).is_file():
        errors.append(f"Missing included TeX: {relative}.tex")
if "elegantbook" not in main or "\\documentclass" not in main:
    errors.append("ElegantBook class missing")
if "\\begin{document}" not in main or "\\end{document}" not in main:
    errors.append("Document boundaries missing")
text = "\n".join(
    file.read_text(encoding="utf-8")
    for file in sorted((ROOT / "chapters").glob("*.tex"))
)
for prefix in (r"\begin{proof}", r"\end{proof}"):
    pass
if text.count(r"\begin{proof}") != text.count(r"\end{proof}"):
    errors.append("Unbalanced proof environments")
for kind in ("enumerate", "description"):
    if text.count(r"\begin{" + kind + "}") != text.count(r"\end{" + kind + "}"):
        errors.append(f"Unbalanced {kind} environment")
for item in ("\\label{prop:2-3-1}", "\\label{prop:2-3-9}", "\\label{thm:2-3}", "\\label{thm:2-4}"):
    if item not in text:
        errors.append(f"Missing theorem/property label: {item}")
if "第 1/6 批" not in (ROOT / "progress.md").read_text(encoding="utf-8"):
    errors.append("Progress ledger missing current batch")
if errors:
    print("CHECK FAILED:")
    for err in errors:
        print("-", err)
    sys.exit(1)
print("Static source smoke checks passed; real XeLaTeX and human proof review remain required.")
