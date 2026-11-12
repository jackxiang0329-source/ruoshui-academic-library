#!/usr/bin/env python3
"""First-batch source inventory + exact/numerical mathematical sanity checks."""
from __future__ import annotations
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIGURES = [
    "01-intervals", "02-absolute-value", "03-parity",
    "04-inverse-functions", "05-compositions", "06-unit-circle",
    "07-one-sided-limits", "08-removable-discontinuity",
    "09-infinite-discontinuity", "10-horizontal-asymptote",
    "11-squeeze-limit", "12-epsilon-delta", "13-convergent-sequence",
    "14-divergent-sequence", "15-fundamental-sine-limit",
    "16-intermediate-value", "17-extreme-values",
]

main = (ROOT / "main.tex").read_text(encoding="utf-8")
files = sorted((ROOT / "figures").glob("*.tex"))
assert len(files) == len(FIGURES), f"expected {len(FIGURES)} files, found {len(files)}"
assert [p.stem for p in files] == FIGURES, "figure filenames/sequence mismatch"
assert main.count(r"\AtlasFigure{") == len(FIGURES) + 1, "figure references mismatch (including macro definition)"
for figure in FIGURES:
    tex = (ROOT / "figures" / (figure + ".tex")).read_text(encoding="utf-8")
    assert main.count(r"\AtlasFigure{" + figure + "}") == 1, figure
    assert tex.count(r"\begin{tikzpicture}") == 1, figure
    assert tex.count(r"\end{tikzpicture}") == 1, figure
    assert r"\includegraphics" not in tex, figure

assert abs(math.cos(math.radians(38))**2 + math.sin(math.radians(38))**2 - 1) < 1e-12
for x in (-1.4, -0.7, 0.2, 1.1):
    assert abs(math.log(math.exp(x)) - x) < 1e-12
    assert abs((x*x+1) - ((x+1)**2)) > 1e-5 or abs(x+0.5) < 1e-12
for x in (-0.9,-0.25,0.25,0.8):
    y=x*x*math.sin(1/x)
    assert -x*x-1e-12 <= y <= x*x+1e-12
for x in (0.72,0.97,1.12,1.29):
    assert abs(2*x+1-3)<0.6
assert (1**3-1-1)<0<(2**3-2-1)
root=1.324717957244746
assert abs(root**3-root-1)<1e-12
assert 2-(1-1)**2 == 2 and 2-(3-1)**2 == -2
for n in range(1,12):
    assert 1-1/n < 1-1/(n+1) < 1
for h in (1e-2,1e-4):
    assert abs(math.sin(h)/h-1)<h*h/6 + 1e-14
print(f"PASS: {len(FIGURES)} TikZ sources/references and numerical invariants. Visual and PDF QA still required.")
