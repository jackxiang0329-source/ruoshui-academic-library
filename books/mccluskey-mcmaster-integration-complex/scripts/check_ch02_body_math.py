#!/usr/bin/env python3
"""Scoped chapter-2 regression of source alignment and mathematical edge cases.

Static checks and independent finite arithmetic, NOT a full TeX/PDF build.
"""
from pathlib import Path
import cmath
import math
import re

BASE = Path(__file__).resolve().parents[1]
ch21 = (BASE / "chapters/ch02-what-are-complex-numbers.tex").read_text(encoding="utf-8")
ch22 = (BASE / "chapters/ch02-complex-plane.tex").read_text(encoding="utf-8")
ch23 = (BASE / "chapters/ch02-series-de-moivre.tex").read_text(encoding="utf-8")
ex = (BASE / "chapters/ch02-exercises.tex").read_text(encoding="utf-8")
main = (BASE / "main.tex").read_text(encoding="utf-8")


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


for path in ("ch02-what-are-complex-numbers", "ch02-complex-plane",
             "ch02-series-de-moivre", "ch02-exercises"):
    check(r"\input{chapters/" + path + "}" in main,
          "Chapter 2 main.tex does not input " + path)

for text, count, label in (
    (ch21, 7, "2.1"),
    (ch22, 9, "2.2"),
    (ch23, 17, "2.3 and 2.4"),
):
    num = len(re.findall(r"^\\subsection\{", text, re.M))
    check(num == count, f"Expected {count} subsections in {label}, found {num}")

check("尚未录入" not in ch21, "Obsolete 'untranslated' notice in 2.1")
check("判别式为零的边界情况" in ch21
      and r"$b^2-4ac=0$" in ch21
      and r"$x=-b/(2a)$" in ch21,
      "2.1 original quadratic formula overlooked zero discriminant")
for token in (
    "(-9.0,-2.7) rectangle (7.0,7.9)",
    "(-20,-3.9) rectangle (8.5,24)",
    r"\node[above left,font=\scriptsize] at (B)",
    r"\node[below right,font=\scriptsize] at (A)",
):
    check(token in ch21, "2.1 math picture label/viewport regression: " + token)

check("译者注：这里讨论辐角及非退化相似三角形时须有" in ch22,
      "Missing nonzero-argument restriction")
check("$z\\ne0$ 且 $w\\ne0$" in ch22,
      "Both factors must be nonzero to discuss their arguments")
check("当 $z=0$ 时，级数只有常数项 $1$ 非零" in ch23,
      "Missing geometric-series zero exception")
check("以下设 $0<|z|<1$" in ch23,
      "Invalid geometric ratio test at z=0")
check("$0/0$" in ch23, "Missing explicit ratio-test warning")
check(r"\section{习题}" in ex and r"\begin{enumerate}" in ex,
      "Chapter 2 original numbered exercises section absent")

# Two algebraic representations must agree.
a, b = 3 - 0.5j, -7 + 6j
check(abs(a*b - (-18 + 21.5j)) < 1e-13, "2.1 complex product fails")
check(abs((4-18j)*(2+9j) - 170) < 1e-13, "2.1 real-valued product fails")

# Original PDF pp33--34: both conjugate/modulus and polar-coordinate
# diagrams include horizontal coordinate projection segments, plus properly
# placed Re/Im labels inside the editable figure border.
for marker in (
    "(-1.95,-2.85) rectangle (5.45,3.55)",
    r"\draw[gray!70] (0,2)--(Z)",
    "(-2.2,-.9) rectangle (6.9,3.95)",
    r"\draw[gray!65] (0,2.6)--(Z) (Z)--(4,0)",
    r"\node[left] at (0,2.6) {$\operatorname{Im}(z)=y$}",
):
    check(marker in ch22, "2.2 coordinate-projection TikZ regressed: " + marker)

# Original printed p.22: arctan(|y|/|x|) is only defined if x != 0,
# and the reference angle on the imaginary axis is pi/2, not acute.
check("$x\\ne0$" in ch22 and "参考角就是 $\\pi/2$" in ch22,
      "2.2 coordinate-axis inverse-trig boundary case disappeared")
check("可能退化为共线三点" in ch22,
      "2.2 nondegenerate similar-triangle caveat disappeared")

# Source p.26: parallelogram has z upper-left, w lower-right, their
# sum slightly left of the imaginary axis; check vector addition exactly.
W = complex(2.9,-.25)
Z = complex(-3.25,2.7)
S = complex(-.35,2.45)
check(abs(W+Z-S) < 1e-12, "2.2 parallelogram does not represent w+z")
check(Z.real < S.real < 0 < W.real,
      "2.2 parallelogram no longer matches original source point order")
for marker in ("(2.9,-.25)","(-3.25,2.7)","(-.35,2.45)",
               "(Z)--(S)--(W)"):
    check(marker in ch22, "2.2 parallelogram source geometry changed: "+marker)

# Original p.27 fig: 1 at (1.5,0), w slightly above/right of 1,
# z far upper-right, wz higher and to the left of z. Red/blue
# triangles are similar because P = W*Z/E under scale=1.5.
E = 1.5
W = 1.8+.9j
Z = 3.3+2.7j
P = 2.34+5.22j
check(abs(W*Z/E-P)<1e-12, "2.2 red similar triangle incorrectly scaled")
check(0 < W.imag < Z.imag < P.imag and W.real < P.real < Z.real,
      "2.2 multiplication diagram original ordering lost")
for marker in ("(1.5,0)","(1.8,.9)","(3.3,2.7)","(2.34,5.22)",
               r"\draw[red!75!black,thick] (O)--(Z)--(P)--cycle"):
    check(marker in ch22, "2.2 multiplication TikZ changed: "+marker)

# Every point e^{2*pi*i*k/7} is a 7th root of 1; no duplicates.
roots = [cmath.exp(2j*math.pi*k/7) for k in range(7)]
check(max(abs(z**7-1) for z in roots) < 1e-12, "2.4 roots invalid")
check(min(abs(roots[i]-roots[j]) for i in range(7) for j in range(i)) > 0.86,
      "2.4 roots not all distinct")

# For z=0 the result is 1, even though adjacent-term ratios are undefined.
for z in (0j, 0.15 + .25j, -0.5j):
    partial = sum(z**n for n in range(100))
    check(abs(partial - 1/(1-z)) < 1e-12, "2.3 geometric series discrepancy")

print("Chapter 2 source/zero-edge-case, TikZ multiplication and arithmetic checks: PASS")
