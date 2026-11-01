#!/usr/bin/env python3
"""Independently integrate Chapter 7 Cauchy formula examples and counterexample.

Standard Python only. Finite analytic contour quadrature is a regression
check, not a proof of Cauchy's theorem or a substitute for printed-page QC.
"""
from pathlib import Path
import cmath
import math

ROOT = Path(__file__).resolve().parents[1]
files = {name: (ROOT / "chapters" / name).read_text(encoding="utf-8")
         for name in ("ch07-baby-triangle.tex", "ch07-star.tex",
                      "ch07-general-integral.tex", "ch07-exercises.tex")}
main = (ROOT / "main.tex").read_text(encoding="utf-8")


def insist(ok, message):
    if not ok:
        raise AssertionError(message)


for filename in files:
    insist(r"\input{chapters/" + filename[:-4] + "}" in main,
           f"Chapter 7 source input missing: {filename}")
general = files["ch07-general-integral.tex"]
for marker in (r"\pi i", r"-9\pi i",
               r"-2\pi^2(\sin1+i\cos1)",
               r"\int_\gamma f(z)\,dz=\int_\beta f(z)\,dz",
               r"\frac1z+\frac1{z-2}"):
    insist(marker in general, "Chapter 7 source term lost: "+marker)

def circle_integral(center, radius, func, samples=4096):
    total = 0j
    for k in range(samples):
        t = 2*math.pi*k/samples
        ez = cmath.exp(1j*t)
        z = center+radius*ez
        total += func(z)*(1j*radius*ez)
    return total*(2*math.pi/samples)

examples = (
    # §7.6.4(1): f(z)=sin z/(2z-pi), |z-1|=2.
    (1+0j, 2, lambda z:cmath.sin(z)/(2*z-math.pi),
     math.pi*1j, "7.6.4(1)"),
    # §7.6.4(2): z^3/(z^2+9), |z-2i|=2.
    (2j, 2, lambda z:z**3/(z*z+9),
     -9j*math.pi, "7.6.4(2)"),
    # §7.6.4(3): sin(pi z)e^(iz)/(z+1)^2, |z+3|=4.
    (-3+0j, 4, lambda z:cmath.sin(math.pi*z)*cmath.exp(1j*z)/(z+1)**2,
     -2j*math.pi**2*cmath.exp(-1j), "7.6.4(3)"),
)
for center,r,fn,expected,label in examples:
    got = circle_integral(center,r,fn)
    insist(abs(got-expected)<1e-7,
           f"{label}: contour quadrature {got!r} != {expected!r}")

# §7.6.5 as originally overbroad is demonstrably false when the
# curves lie in G but their interiors contain distinct excluded points.
def f(z):
    return 1/z+1/(z-2)
small=circle_integral(0j,1,f)
large=circle_integral(0j,3,f)
insist(abs(small-2j*math.pi)<1e-8, "7.6.5 smaller-circle residue")
insist(abs(large-4j*math.pi)<1e-8, "7.6.5 larger-circle residue")
insist(abs(large-small-2j*math.pi)<1e-8,
       "7.6.5 geometry/domain assumptions insufficient")

# §7.4.3: shifting the coordinate axes in the image means that
# local grid (x,y) corresponds to the complex number x+1+i*y.
# The red dot at local (-1,0) is exactly the singular point z=0.
poly = [(-3,3),(3,3),(3,0),(2,0),(2,2),(-2,2),(-2,-2),
        (0,-2),(0,1),(1,1),(1,-3),(-3,-3)]
w = [complex(x+1,y) for x,y in poly]
total_angle=sum(cmath.phase(b/a)
                for a,b in zip(w,w[1:]+w[:1]))
insist(abs(total_angle)<1e-12,
       "7.4.3 purported external singularity is actually enclosed")
print("Chapter 7 three Cauchy examples, lemma counterexample and winding: PASS")
