#!/usr/bin/env python3
"""Check the figure inventory and recompute the first batch's geometry."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
figures = re.findall(r"(?m)^\\GeometryFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\GeometryFigure.+\}\{([^{}]+)\}$", main)
assert [int(name[:3]) for name in figures] == list(range(1, 18))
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

print(f"PASS: {len(figures)} ordered editable TikZ figures and geometric checks.")
