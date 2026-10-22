#!/usr/bin/env python3
"""Part II / III vector crop catalog validation (not pixel-level visual QA)."""
from __future__ import annotations

import ast
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
part2 = (root / "chapters/partII.tex").read_text(encoding="utf-8")
part3 = (root / "chapters/partIII.tex").read_text(encoding="utf-8")
errors: list[str] = []
PAGE_W, PAGE_H = 504, 720


def literal(file: str, variable: str):
    tree = ast.parse((root / file).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            if any(isinstance(target, ast.Name) and target.id == variable for target in node.targets):
                return ast.literal_eval(node.value)
    raise ValueError(f"Missing source crop manifest {variable} in {file}")


def crop(ident, page, bounds):
    if not 1 <= page <= 190:
        errors.append(f"{ident}: source page {page} outside original PDF")
    x0, y0, x1, y1 = bounds
    if not (0 <= x0 < x1 <= PAGE_W and 0 <= y0 < y1 <= PAGE_H):
        errors.append(f"{ident}: bad crop rectangle {bounds}")


def pdf(prefix, ident):
    file = root / "figures" / f"{prefix}{ident}.pdf"
    if not file.is_file():
        errors.append(f"Missing {file.name}")
    else:
        with file.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                errors.append(f"Invalid vector PDF header: {file.name}")


def commands(text, name):
    regex = (
        r"\\" + name + (r"(?:\[[^\]]*\])?" if name == "solfig" else "") +
        r"\{([^{}]+)\}\{([^{}]+)\}\{"
    )
    return [(m.group(1), m.group(2), m.start()) for m in re.finditer(regex, text)]


part2_calls = sorted(
    commands(part2, "parttwofig") + commands(part2, "parttwofiglarge"),
    key=lambda item: item[2]
)
ids2 = [ident for ident, _, _ in part2_calls]
expected2 = [str(n) for n in range(1, 26)]
if ids2 != expected2:
    errors.append(f"Part II expected II.1 to II.25 in order, got {ids2}")
crops2 = literal("extract_round6_figures.py", "figs")
if set(crops2) != {f"II-{n}" for n in expected2}:
    errors.append("Part II crop manifest must contain exactly II-1 to II-25")
for ident, width, _ in part2_calls:
    if not .1 <= float(width) <= 1:
        errors.append(f"Bad Part II width for II.{ident}")
    pdf("fig-II-", ident)
    if f"II-{ident}" in crops2:
        page, *rect = crops2[f"II-{ident}"]
        crop(f"II-{ident}", page, rect)
for m in re.finditer(r"图\s*~?\s*II\.(\d+)", part2):
    if m.group(1) not in expected2:
        errors.append(f"Unresolved text reference II.{m.group(1)}")

part3_calls = commands(part3, "solfig")
ids3 = [ident for ident, _, _ in part3_calls]
if len(ids3) != 41 or len(set(ids3)) != 41:
    errors.append(f"Expected 41 distinct solution diagram IDs, got {len(ids3)}")
manifest3 = literal("extract_round7_figures.py", "CLIPS")
keys3 = [ident for ident, _, _ in manifest3]
if len(keys3) != 41 or len(set(keys3)) != 41 or set(keys3) != set(ids3):
    errors.append("Part III crop source IDs differ from LaTeX answer illustration IDs")
solutions = [(m.start(), m.group(1)) for m in re.finditer(r"\\sol\{(\d+\.\d+(?:—\d+\.\d+)?)\}", part3)]
for ident, width, offset in part3_calls:
    if not .1 <= float(width) <= 1:
        errors.append(f"Bad Part III width for {ident}")
    pdf("sol-", ident)
    relevant = [id_ for position, id_ in solutions if position < offset]
    if not relevant:
        errors.append(f"{ident}: solution diagram has no preceding numbered solution")
    else:
        active = ("10-5-6" if relevant[-1] == "10.5—10.6"
                  else relevant[-1].replace(".", "-", 1))
        if ident != active and not ident.startswith(active + "-") and not (
            ident == "10-5-6" and active == "10-5"
        ):
            errors.append(f"{ident}: unexpectedly included under solution {relevant[-1]}")
for ident, page, rect in manifest3:
    crop(f"sol-{ident}", page, rect)
if r"\solfig[12pt 0pt 0pt 0pt]{16-1}" not in part3:
    errors.append("Solution 16.1 lost its verified crop removing stray original text")

if errors:
    print("Part II and III vector catalog FAILED:", file=sys.stderr)
    for error in errors:
        print(" -", error, file=sys.stderr)
    sys.exit(1)
print("Part II and III catalog OK: 25 + 41 figure calls, original crop "
      "coordinates, solution IDs and recovered PDF files verified.")
