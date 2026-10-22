#!/usr/bin/env python3
"""Static source checks for Math Made Visual, run after restore_figures.sh.

Checks file completeness, graphic references and LaTeX cross-references.
This is NOT a mathematical or translation correctness proof.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
errors: list[str] = []
main = (root / "main.tex").read_text(encoding="utf-8")
inputs = re.findall(r"\\input\{([^}]+)\}", main)
expected = (
    ["chapters/intro"]
    + [f"chapters/ch{n:02d}" for n in range(1, 21)]
    + ["chapters/partII", "chapters/partIII", "chapters/references",
       "chapters/index_original", "chapters/authors"]
)
for required in expected:
    if required not in inputs:
        errors.append(f"missing chapter input in main.tex: {required}")

sections = [("main.tex", main)]
for name in inputs:
    path = root / (name + ".tex")
    if not path.is_file():
        errors.append(f"missing source: {name}.tex")
        continue
    sections.append((str(path.relative_to(root)), path.read_text(encoding="utf-8")))

figure_lookup = {
    "origfig": "fig-",
    "origfiglarge": "fig-",
    "parttwofig": "fig-II-",
    "parttwofiglarge": "fig-II-",
    "solfig": "sol-",
}
figure_uses: set[str] = set()
for source, content in sections[1:]:
    for cmd, prefix in figure_lookup.items():
        pattern = r"\\" + cmd + (r"(?:\[[^\]]*\])?" if cmd == "solfig" else "") + r"\{([^{}]+)\}"
        for key in re.findall(pattern, content):
            fname = prefix + key + ".pdf"
            figure_uses.add(fname)
            if not (root / "figures" / fname).is_file():
                errors.append(f"{source}: missing illustration {fname}")

    for filename in re.findall(
        r"\\includegraphics(?:\[[^\]]*\])?\{([^{}]+)\}", content
    ):
        if not (root / filename).is_file():
            errors.append(f"{source}: missing includegraphics file: {filename}")

full = "\n".join(content for _, content in sections)
labels = re.findall(r"\\label\{([^{}]+)\}", full)
counts = Counter(labels)
for name, num in counts.items():
    if num > 1:
        errors.append(f"duplicate LaTeX label: {name} ({num} times)")
label_set = set(labels)
for name in set(re.findall(r"\\(?:eqref|ref)\{([^{}]+)\}", full)):
    if name not in label_set:
        errors.append(f"unresolved cross-reference: {name}")

index = (root / "chapters/index_original.tex").read_text(encoding="utf-8")
if re.search(r"\\noindent\\textbf\{\d{1,3}\}\\hfill", index):
    errors.append("index contains isolated numeric pseudo-headings")

figure_count = len(list((root / "figures").glob("*.pdf")))
if figure_count != 250:
    errors.append(f"expected 250 source figure PDFs after restoration; got {figure_count}")
if errors:
    print("Source validation FAILED:", file=sys.stderr)
    for error in errors:
        print(" -", error, file=sys.stderr)
    sys.exit(1)
print(f"Source validation OK: {len(sections) - 1} chapter files, "
      f"{len(figure_uses)} referenced figures, {figure_count} restored figures, "
      f"{len(label_set)} LaTeX labels.")
