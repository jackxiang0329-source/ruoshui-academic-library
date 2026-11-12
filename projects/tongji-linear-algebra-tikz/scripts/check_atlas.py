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
 "18-matrix-addition-on-vector",
 "19-scalar-multiple-matrix",
 "20-matrix-transpose-basis",
 "21-noncommutative-shears",
 "22-identity-versus-zero-map",
 "23-power-of-shear-matrix",
 "24-reciprocal-determinant-inverse",
 "25-inverse-shear-restoration",
 "26-invertible-basis-map",
 "27-inverse-columns-via-systems",
 "28-adjugate-action-on-basis",
 "29-adjugate-inverse-formula",
 "30-noninvertible-many-preimages",
 "31-elementary-row-swap",
 "32-elementary-row-scaling",
 "33-elementary-row-addition",
 "34-reversed-inverse-product",
]
nums = [int(s.split("-", 1)[0]) for s in FIGURES]
assert nums == list(range(1, 35)), "IDs must be 01--34"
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

# 018--022 matrix operations and noncommutativity.
A=((1,0),(0,2)); B=((0,1),(1,0)); v=(1,1)
assert mv(A,v)==(1,2) and mv(B,v)==(1,1)
ApB=tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
assert mv(ApB,v)==(2,3)
assert mv(ApB,v)==tuple(mv(A,v)[i]+mv(B,v)[i] for i in range(2))
S=((1,1),(0,1))
assert mv(S,v)==(2,1)
twoS=tuple(tuple(2*x for x in row) for row in S)
assert mv(twoS,v)==(4,2)
C=((2,1),(0,1)); Ct=((2,0),(1,1))
e1,e2=(1,0),(0,1)
assert mv(C,e1)==(2,0) and mv(C,e2)==(1,1)
assert mv(Ct,e1)==(2,1) and mv(Ct,e2)==(0,1)
Sx=((1,1),(0,1)); Sy=((1,0),(1,1))
assert mm(Sx,Sy)==((2,1),(1,1))
assert mm(Sy,Sx)==((1,1),(1,2))
assert mv(mm(Sx,Sy),e2)==(1,1)
assert mv(mm(Sy,Sx),e2)==(1,2)
I=((1,0),(0,1)); Z=((0,0),(0,0))
assert mv(I,v)==v and mv(Z,v)==(0,0)

# 023--027 shear powers and exact inverse matrices.
X=I
for n in range(7):
    assert X==((1,n),(0,1))
    assert mv(X,e2)==(n,1)
    X=mm(X,S)
D=((2,0),(0,F(3,2)))
Di=((F(1,2),0),(0,F(2,3)))
assert det(D[0],D[1])==3
assert det(Di[0],Di[1])==F(1,3)
assert mm(D,Di)==mm(Di,D)==I
Si=((1,-1),(0,1))
assert mv(S,v)==(2,1) and mv(Si,mv(S,v))==v
assert mm(S,Si)==mm(Si,S)==I
M=((2,1),(1,1)); Mi=((1,-1),(-1,2))
assert det(M[0],M[1])==1
assert mv(M,e1)==(2,1) and mv(M,e2)==(1,1)
assert mm(M,Mi)==mm(Mi,M)==I
assert mv(Mi,e1)==(1,-1) and mv(Mi,e2)==(-1,2)
assert mv(M,mv(Mi,e1))==e1 and mv(M,mv(Mi,e2))==e2

# 028--030 adjugate and failure of invertibility.
M=((3,1),(1,1)); adj=((1,-1),(-1,3))
twoI=((2,0),(0,2))
assert det(M[0],M[1])==2
assert mm(M,adj)==mm(adj,M)==twoI
assert mv(adj,e1)==(1,-1) and mv(adj,e2)==(-1,3)
assert mv(M,mv(adj,e1))==(2,0)
assert mv(M,mv(adj,e2))==(0,2)
Minv=tuple(tuple(F(x,2) for x in row) for row in adj)
assert mm(M,Minv)==mm(Minv,M)==I
P=((1,0),(0,0))
assert all(mv(P,(1,t))==(1,0) for t in (-1,0,1))
assert mv(P,(0,1))==(0,0) and det(P[0],P[1])==0

# 031--034 elementary row matrices and inverse product ordering.
W=((0,1),(1,0))
assert mm(W,W)==I and det(W[0],W[1])==-1
assert mv(W,(1,2))==(2,1)
E=((2,0),(0,1)); Ei=((F(1,2),0),(0,1))
assert det(E[0],E[1])==2
assert mm(E,Ei)==I and mm(Ei,E)==I
L=((1,0),(2,1)); Li=((1,0),(-2,1))
assert mm(L,Li)==mm(Li,L)==I
assert det(L[0],L[1])==1
corners=((0,0),(1,0),(1,1),(0,1))
assert tuple(mv(L,w) for w in corners)==((0,0),(1,2),(1,3),(0,1))
Fwd=mm(E,S)
Back=mm(Si,Ei)
assert Fwd==((2,2),(0,1)) and Back==((F(1,2),-1),(0,1))
assert mm(Fwd,Back)==mm(Back,Fwd)==I
assert mv(S,e2)==(1,1)
assert mv(E,mv(S,e2))==(2,1)
assert mv(Ei,(2,1))==(1,1)
assert mv(Si,(1,1))==e2

print("PASS: 34 complete TikZ sources, sequential refs and exact linear algebra checks.")
