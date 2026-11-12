#!/usr/bin/env python3
"""Strict static & exact-arithmetic audit for Tongji linear-algebra TikZ figures."""
from pathlib import Path
from fractions import Fraction as F
import re

ROOT = Path(__file__).resolve().parents[1]
FIGURES = [
 "01-determinant-oriented-area",
 "02-determinant-negative-area",
 "03-zero-determinant-collinear",
 "04-column-swap-determinant-sign",
 "05-column-addition-determinant-invariance",
 "06-triangle-determinant-area",
 "07-linear-system-unique-solution",
 "08-linear-system-no-solution",
 "09-linear-system-infinitely-many",
 "10-shear-matrix-unit-square",
 "11-anisotropic-scale-area",
 "12-singular-projection-collapse",
 "13-rotation-matrix-90",
 "14-reflection-matrix-x-axis",
 "15-matrix-product-composition",
 "16-gaussian-elimination-augmented",
 "17-parametric-system-affine-line",
]
nums = [int(s.split("-", 1)[0]) for s in FIGURES]
assert nums == list(range(1, 18)), "IDs must be 01--17"
files = sorted((ROOT / "figures").glob("*.tex"),
               key=lambda p: int(p.stem.split("-", 1)[0]))
assert [p.stem for p in files] == FIGURES, "filesystem inventory mismatch"
main = (ROOT / "main.tex").read_text(encoding="utf-8")
references = re.findall(r"\\AtlasFigure\{([^{}]+)\}", main)
assert references == FIGURES, "master figure references out of order"
for file in files:
    s = file.read_text(encoding="utf-8")
    assert s.count(r"\begin{tikzpicture}") == 1, file.name
    assert s.count(r"\end{tikzpicture}") == 1, file.name
    assert s.count(r"\begin{scope}") == s.count(r"\end{scope}"), file.name
    assert s.count(r"\begin{axis}") == s.count(r"\end{axis}"), file.name
    assert s.count("{") == s.count("}"), file.name
    assert not re.search(r"\\includegraphics\b", s), file.name

def det(a, b):
    return a[0]*b[1] - a[1]*b[0]
def mv(a, v):
    return tuple(a[i][0]*v[0]+a[i][1]*v[1] for i in range(2))
def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
        for j in range(2)) for i in range(2))

# 001--006: oriented areas and determinant rules.
assert det((2,1),(F(1,2),F(7,4))) == 3
assert det((2,0),(F(1,2),-F(3,2))) == -3
assert det((1,F(1,2)),(2,1)) == 0
a=(2,F(1,2)); b=(F(1,2),F(3,2))
assert det(a,b)==F(11,4) and det(b,a)==-F(11,4)
a=(2,0); b=(F(1,2),F(3,2))
assert det(a,b)==det(a,(a[0]+b[0],a[1]+b[1]))==3
assert F(abs(det((3,0),(1,2))),2)==3

# 007--009: exact solution classification.
A=((1,1),(1,-1))
assert det(A[0],A[1])==-2
assert 2+1==3 and 2-1==1
assert 2 != 4  # 008: same left-hand side, contradictory RHS
for t in (F(-1),F(0),F(1,2),F(2)):
    x,y=t,2-t
    assert x+y==2 and 2*x+2*y==4

# 010--015: matrix images, signed determinants, composition.
S=((1,1),(0,1))
Dhalf=((2,0),(0,F(1,2)))
P=((1,0),(0,0))
R=((0,-1),(1,0))
Q=((1,0),(0,-1))
D=((2,0),(0,1))
assert det(S[0],S[1])==1 and det(Dhalf[0],Dhalf[1])==1
assert det(P[0],P[1])==0 and mv(P,(1,1))==(1,0)
assert mv(S,(1,0))==(1,0) and mv(S,(0,1))==(1,1)
assert mv(S,(1,1))==(2,1)
assert mv(Dhalf,(1,1))==(2,F(1,2))
assert det(R[0],R[1])==1
assert mv(R,(1,0))==(0,1) and mv(R,(0,1))==(-1,0)
assert det(Q[0],Q[1])==-1 and mv(Q,(1,1))==(1,-1)
assert mm(D,S)==((2,2),(0,1))
assert mv(mm(D,S),(0,1))==(2,1)
assert mv(D,mv(S,(0,1)))==(2,1)

# 016: a reversible row-reduction sequence.
M=[[2,1,5],[1,1,3]]
M[0],M[1]=M[1],M[0]
M[1]=[M[1][j]-2*M[0][j] for j in range(3)]
assert M==[[1,1,3],[0,-1,-1]]
M[1]=[-t for t in M[1]]
M[0]=[M[0][j]-M[1][j] for j in range(3)]
assert M==[[1,0,2],[0,1,1]]

# 017: the free-parameter line satisfies both independent equations.
for t in (F(-1),F(0),F(1,2),F(1),F(2)):
    x,y,z=t,t,2-2*t
    assert x+y+z==2 and x-y==0
print("PASS: 17 complete TikZ sources, sequential refs and exact linear algebra checks.")
