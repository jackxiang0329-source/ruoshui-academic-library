#!/usr/bin/env python3
"""Check the editable figure inventory and reproduce the caption examples."""
from cmath import exp, phase
from math import atan2, isclose, pi, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
figures = re.findall(r"(?m)^\\ComplexFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\ComplexFigure.+\}\{([^{}]+)\}$", main)
assert [int(name[:3]) for name in figures] == list(range(1, 18))
assert len(labels) == len(set(labels)) == len(figures)
assert sorted(p.stem for p in (ROOT / "figures").glob("*.tex")) == figures
for name in figures:
    source = (ROOT / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
    assert r"\includegraphics" not in source, name

# 001--006: plane geometry, principal argument, and regions.
z = 3+2j
assert isclose(abs(z)**2, 13)
assert isclose(phase(z), atan2(2,3))
assert isclose(phase(z)*180/pi, 33.69, abs_tol=.001)
z = 2+1j
assert (z+z.conjugate())/2 == 2 and abs(z) == abs(z.conjugate())
assert isclose(phase(-1-1j), -3*pi/4)
assert abs(exp(-3j*pi/4)-exp(5j*pi/4)) < 1e-12
a, b = -1+1j, 3+1j
for x in (-2, 0, 1, 2, 3):
    for y in (-1, 0, 2):
        z = complex(x,y)
        assert isclose(abs(z-a)**2-abs(z-b)**2, 8*(x-1), abs_tol=1e-12)
assert isclose(abs(1+2j-a)**2, 5)
assert abs(2+1j-(1+1j)) == 1
assert [1 < abs(z) < 2 for z in (1j, 1.5j, 2j)] == [False, True, False]
assert [(z.imag > 0) for z in (-1j, 1, 1j)] == [False, False, True]

# 007--013: operations and the regular polygons formed by roots.
assert (2+1j)+(1+2j) == 3+3j
assert (3+2j)-(1+1j) == 2+1j
a = 1.5*exp(1j*pi/3)
assert abs(2*a-(1.5+1.5*sqrt(3)*1j)) < 1e-12
assert isclose(abs(2*a), 3)
assert 2j/(1+1j) == 1+1j
assert isclose(phase(2j)-phase(1+1j), pi/4)
for n, radius, target in ((3,1,1),(4,2,16)):
    roots = [radius*exp(2j*pi*k/n) for k in range(n)]
    assert all(abs(z**n-target)<1e-12 for z in roots)
    sides = [abs(b-a) for a,b in zip(roots, roots[1:]+roots[:1])]
    assert all(isclose(side,2*radius*sqrt((1-exp(2j*pi/n).real)/2)) for side in sides)
assert all(z*z == -1 for z in (1j,-1j))

# 014--017: affine maps, power, exponential, and reciprocal.
assert (1+1j)*1+2 == 3+1j
for theta in (0,pi/8,pi/4):
    for radius in (.25,1):
        z = radius*exp(1j*theta)
        w = (1+1j)*z+2
        assert isclose(abs(w-2),sqrt(2)*radius)
        assert isclose(abs(z*z),radius**2)
        assert isclose(phase(z*z),2*theta,abs_tol=1e-12)
for y in (0,pi/4,pi/2):
    assert isclose(abs(exp(1j*y)),1)
    assert isclose(phase(exp(1j*y)),y)
assert abs(exp(1j*pi/2)-1j)<1e-12
for y in (-2,-1,0,1,2):
    w = 1/(1+1j*y)
    assert w != 0
    assert isclose(abs(w-.5),.5)
    assert isclose((1/w).real,1)
assert 1/(1+1j) == .5-.5j

print(f"PASS: {len(figures)} ordered editable TikZ figures and complex-variable checks.")
