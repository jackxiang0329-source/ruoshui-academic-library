#!/usr/bin/env python3
"""Check the figure inventory and recompute the atlas's geometric examples."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
figures = re.findall(r"(?m)^\\GeometryFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\GeometryFigure.+\}\{([^{}]+)\}$", main)
assert [int(name[:3]) for name in figures] == list(range(1, 35))
assert len(labels) == len(set(labels)) == len(figures)
assert sorted(p.stem for p in (ROOT / "figures").glob("*.tex")) == figures
for name in figures:
    source = (ROOT / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
    assert r"\includegraphics" not in source, name

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))

def scale(a, k):
    return tuple(k*x for x in a)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)

# 001--005: coordinate planes, squared distances, and sphere sections.
point = (3, 2, 2)
assert add(add((3, 0, 0), (0, 2, 0)), (0, 0, 2)) == point
octants = set(product((-1, 1), repeat=3))
assert len(octants) == 8
for index, foot in enumerate(((0, 2, 2), (3, 0, 2), (3, 2, 0))):
    assert foot[index] == 0
    assert sub(point, foot) == tuple(point[index] if i == index else 0 for i in range(3))
ah, hb = (2, 3, 0), (0, 0, 6)
assert dot(ah, hb) == 0 and dot(ah, ah) == 13
assert dot(add(ah, hb), add(ah, hb)) == 49
assert [25-c*c for c in (0, 3, 5, 6)] == [25, 16, 0, -11]

# 006--011: operations on components and the orthogonal decomposition.
assert sub((2, 1), (0, 0)) == sub((3, 3), (1, 2)) == (2, 1)
assert add((3, 1), (1, 2)) == (4, 3)
assert scale((2, 1), 2) == (4, 2)
assert scale((2, 1), Fraction(-3, 2)) == (-3, Fraction(-3, 2))
assert tuple(dot(point, u) for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))) == point
a, b = (3, 0), (2, 2)
assert dot(a, b) == 6 and Fraction(dot(a, b)**2, dot(a, a)*dot(b, b)) == Fraction(1, 2)
v, u = (3, 2), (1, 0)
proj = scale(u, Fraction(dot(v, u), dot(u, u)))
assert proj == (3, 0) and dot(sub(v, proj), u) == 0

# 012--017: right-hand orientation, area, volume, and perpendicular feet.
assert cross((2, 0, 0), (0, 2, 0)) == (0, 0, 4)
assert cross((0, 2, 0), (2, 0, 0)) == (0, 0, -4)
assert cross((4, 0, 0), (Fraction(3, 2), Fraction(5, 2), 0)) == (0, 0, 10)
assert dot(cross((3, 0, 0), (0, 2, 0)), (1, Fraction(1, 2), 2)) == 12
assert cross((2, 3, 0), (1, 0, 0)) == (0, 0, -3)
assert dot(sub((2, 3, 0), (2, 0, 0)), (1, 0, 0)) == 0
assert sub((1, 1, 3), (1, 1, 0)) == scale((0, 0, 1), 3)
ab = (0, 0, 2)
assert dot(ab, (1, 0, 0)) == dot(ab, (0, 1, 0)) == 0
assert dot(ab, ab) == 4

# 018--024: parametric lines and their relative positions.
p0, u = (1, Fraction(-2, 5), Fraction(13, 10)), (2, 1, 1)
line18 = (ROOT / "figures/018-parametric-line.tex").read_text()
point_data = re.search(r"\\foreach \\x/\\y/\\z/\\label in \{(.+)\} \{", line18).group(1)
for t, match in zip((-1, 0, 1, 2), re.finditer(r"(-?[\d.]+)/(-?[\d.]+)/(-?[\d.]+)/\{[^}]+\}", point_data), strict=True):
    assert tuple(map(Fraction, match.groups())) == add(p0, scale(u, t))
for t in (-2, 0, 3):
    x, y, z = add((1, 0, 0), scale((0, 2, 1), t))
    assert x == 1 and y == 2*z
n1, n2 = (0, 1, 0), (1, 0, 0)
assert cross(n1, n2) == (0, 0, -1)
assert dot((0, 0, 1), n1) == dot((0, 0, 1), n2) == 0
u, v = (-1, 0, 0), (1, 1, 0)
assert dot(u, v) < 0 and Fraction(dot(u, v)**2, dot(u, u)*dot(v, v)) == Fraction(1, 2)
assert add((0, 1, 1), (1, 1, 0)) == add((0, 3, 1), (1, -1, 0)) == (1, 2, 1)
assert cross((1, 1, 0), (1, -1, 0)) != (0, 0, 0)
u, v = (1, 0, 0), (2, 0, 0)
assert cross(u, v) == cross((Fraction(12, 5), 0, 0), u) == (0, 0, 0)
assert cross((0, 2, 0), u) != (0, 0, 0)
assert dot((1, 1, 2), cross((1, 0, 0), (0, 1, 0))) == 2

# 025--030: plane equations, intersection direction, and plane angle.
p0, n = (0, 0, 2), (0, 0, 1)
assert dot(sub((1, Fraction(-4, 5), 2), p0), n) == 0
n = cross((2, 0, 0), (0, 2, 2))
assert n == (0, -4, 4)
assert dot(n, (2, 0, 0)) == dot(n, (0, 2, 2)) == 0
for axis, intercept in enumerate((2, 3, 4)):
    vertex = tuple(intercept if i == axis else 0 for i in range(3))
    assert dot(vertex, (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4))) == 1
assert dot(sub((0, 0, 2), (0, 0, 0)), (0, 0, 1)) == 2
assert scale((0, 0, 1), 2) == (0, 0, 2)
assert cross((0, 1, 0), (0, 0, 1)) == (1, 0, 0)
for x in (-2, 0, 3):
    point = (x, 0, 1)
    assert dot(point, (0, 1, 0)) == 0 and dot(point, (0, 0, 1)) == 1
n1, n2 = (0, 0, 1), (0, -1, 1)
assert cross(n1, n2) == (1, 0, 0)
assert Fraction(dot(n1, n2)**2, dot(n1, n1)*dot(n2, n2)) == Fraction(1, 2)

# 031--034: line-plane incidence, inclination, and orthogonal projection.
n = (0, 0, 1)
assert dot((0, 0, 1), n) != 0
assert dot((1, 0, 0), n) == 0
assert [dot(p, n) for p in ((0, 0, 1), (0, 0, 0))] == [1, 0]
p0, u = (0, 0, 2), (1, 0, -1)
t = Fraction(-dot(p0, n), dot(u, n))
assert t == 2 and add(p0, scale(u, t)) == (2, 0, 0)
u = (1, 0, 1)
assert Fraction(dot(u, n)**2, dot(u, u)*dot(n, n)) == Fraction(1, 2)
for t in (0, 1, Fraction(-1, 2)):
    point = (3*t, t, 1+Fraction(3, 2)*t)
    foot = sub(point, scale(n, dot(point, n)))
    assert foot == (3*t, t, 0)
    assert cross(sub(point, foot), n) == (0, 0, 0)

print(f"PASS: {len(figures)} ordered editable TikZ figures and geometric checks.")
