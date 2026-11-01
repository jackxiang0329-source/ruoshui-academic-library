#!/usr/bin/env python3
"""Chapter 9 scoped source-regression + independent numerical residues.

Analytic derivations remain in qc-ch09-laurent-residues-20261101.md.
No original-PDF image comparison, TeX compilation, or publication acceptance.
"""
from pathlib import Path
import cmath
import math

ROOT = Path(__file__).resolve().parents[1]
part1 = (ROOT / "chapters/ch09-laurent-part1.tex").read_text(encoding="utf-8")
part2 = (ROOT / "chapters/ch09-laurent-part2.tex").read_text(encoding="utf-8")
resid = (ROOT / "chapters/ch09-residue-theorem-tools.tex").read_text(encoding="utf-8")
main = (ROOT / "main.tex").read_text(encoding="utf-8")

def check(ok, detail):
    if not ok:
        raise AssertionError(detail)

for name in ("ch09-laurent-part1", "ch09-laurent-part2",
             "ch09-residue-theorem-tools", "ch09-exercises"):
    check(r"\input{chapters/" + name + "}" in main, "missing TeX "+name)

for marker in (r"\frac1{2\pi i}",r"\sum_{n=-\infty}^{\infty}",
               r"\frac{f(w)}{(w-a)^{n+1}}"):
    check(marker in part1, "Laurent coefficient normalization: "+marker)
check(r"M\varepsilon^m" in part2, "removable singularity bound")
check(r"$\C\setminus\{0\}$ 上正则" in part1,
      "e^(1/z) complex regularity domain incorrectly rendered")
check("将复平面误写为实数集" in part1,
      "original printed PDF p196 R-vs-C typo correction note missing")
check(r"\frac1{2\pi i}\int_K f(z)" in resid,
      "residue contour coefficient missing 1/(2pi i)")

# §9.3.3 is a complex-variable limit. Its updated Taylor-based proof
# avoids invoking the real-variable l'Hopital theorem without extension.
for marker in (
    r"\sin z-z\cos z=\frac{z^3}{3}+O(z^5)",
    r"\frac{2z}{3}+O(z^3)\longrightarrow0",
    "避免将实变量洛必达法则未经说明直接推广到复变量",
):
    check(marker in resid, "9.3.3 rigorous complex Taylor limit lost: "+marker)
for z in (.05+.01j, .11+.07j, .2j, .3+.1j):
    ratio=2*(cmath.sin(z)-z*cmath.cos(z))/(z*cmath.sin(z))
    # Asymptotics: ratio = 2z/3 + O(z^3), not just a real-axis limit.
    check(abs(ratio-2*z/3)<.06*abs(z)**3,
          f"9.3.3 complex asymptotic expansion failed at z={z}")

for marker in (r"-\frac1{24}",r"\operatorname{Res}(e^{1/z},0)=1",
               r"\frac i2",r"-\frac i2",r"-1/120",
               r"\frac e{54}"):
    check(marker in resid, "chapter 9 residue source changed: "+marker)

# A separate trapezoidal numerical circle integral, normalized by 2pi*i.
# For periodic analytic functions, convergence is exceptionally rapid.
def true_residue(fn, center=0j, radius=0.71):
    # Direct trapezoid integral: integral/(2pi i) = sum f(z) dz/dtheta /(i*N).
    count=4096
    return sum((
        fn(center+radius*cmath.exp(2j*math.pi*k/count)) *
        radius*cmath.exp(2j*math.pi*k/count)
        for k in range(count)),0j)/count

cases=[
    (lambda z:(1-cmath.cos(z))/z**5, 0j, -1/24),
    (lambda z:cmath.exp(1/z), 0j, 1),
    (lambda z:(z-cmath.sin(z))/z**3, 0j, 0),
    (lambda z:(z-cmath.sin(z))/z**4, 0j, 1/6),
    (lambda z:(z-cmath.sin(z))/z**5, 0j, 0),
    (lambda z:(z-cmath.sin(z))/z**6, 0j, -1/120),
    (lambda z:2/(1-cmath.cos(2*z)), 0j, 0),
    (lambda z:1/(z*z+1), 1j, -0.5j),
    (lambda z:1/(z*z+1), -1j, 0.5j),
    (lambda z:cmath.exp(1j*z**3)/((z*z+1)*(z+2j)**3), 1j, math.e/54),
]
for n,(fn,a,expected) in enumerate(cases,1):
    radius=0.36 if a in (1j,-1j) else 0.71
    actual=true_residue(fn,a,radius)
    check(abs(actual-expected)<1e-7,
          f"independent contour residue {n}: {actual!r} != {expected!r}")

# Original p.183 typo must not restrict analyticity of exp(1/z) to R.
# The Laurent coefficient a_-1 is unchanged on any CCW centred circle
# in the punctured complex plane, regardless of its positive radius.
for radius in (0.3, 0.7, 1.5, 3.0):
    res=true_residue(lambda z: cmath.exp(1/z), 0j, radius)
    check(abs(res-1)<1e-9,
          f"p183 exp(1/z) residue on complex circle r={radius}: {res}")

print("Chapter 9 Laurent normalization, source values and ten contour residues: PASS")
