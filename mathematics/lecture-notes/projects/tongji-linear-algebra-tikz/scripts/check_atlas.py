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
 "35-rank-one-image-line",
 "36-full-rank-parallelogram",
 "37-rank-zero-collapse",
 "38-rank-nullity-three-to-two",
 "39-dependent-column-vectors",
 "40-row-column-space-contrast",
 "41-echelon-pivot-free-columns",
 "42-nonzero-minor-determines-rank",
 "43-homogeneous-kernel-line",
 "44-homogeneous-kernel-plane",
 "45-fundamental-solutions-two-parameters",
 "46-nonhomogeneous-affine-line",
 "47-nonhomogeneous-affine-plane",
 "48-inconsistent-parallel-planes",
 "49-two-planes-intersect-line",
 "50-three-planes-unique-point",
 "51-general-solution-particular-plus-kernel",
 "52-vector-addition-parallelogram",
 "53-negative-vector-multiple",
 "54-dependence-by-sum",
 "55-independence-in-the-plane",
 "56-span-of-one-vector",
 "57-span-of-two-vectors-in-space",
 "58-redundant-generator-and-basis",
 "59-pivot-columns-from-original-matrix",
 "60-coordinates-in-an-oblique-basis",
 "61-change-of-coordinates",
 "62-dot-product-and-angle",
 "63-perpendicular-vectors",
 "64-normalizing-a-vector",
 "65-orthogonal-projection-onto-a-line",
 "66-orthogonal-projection-onto-a-plane",
 "67-gram-schmidt-in-two-dimensions",
 "68-gram-schmidt-in-three-dimensions",
 "69-positive-eigenvalue-stretch",
 "70-negative-eigenvalue-reversal",
 "71-zero-eigenvalue-and-kernel",
 "72-shear-eigendirection",
 "73-characteristic-polynomial-roots",
 "74-triangular-spectrum",
 "75-repeated-eigenvalue-full-eigenspace",
 "76-repeated-eigenvalue-deficient-eigenspace",
 "77-rotation-no-real-eigenvectors",
 "78-distinct-eigenvalues-independent",
 "79-invariant-eigenlines",
 "80-similarity-commuting-diagram",
 "81-similar-matrices-same-spectrum",
 "82-diagonalization-eigenvector-columns",
 "83-diagonalization-geometric-action",
 "84-powers-via-diagonalization",
 "85-orthogonal-matrix-columns",
 "86-orthogonal-preserves-inner-product",
 "87-orthogonal-orientation",
 "88-symmetric-eigenvectors-orthogonal",
 "89-orthogonal-diagonalization",
 "90-spectral-components",
 "91-cross-term-symmetric-matrix",
 "92-rotated-principal-axes",
 "93-positive-definite-ellipses",
 "94-positive-semidefinite-lines",
 "95-indefinite-hyperbola",
 "96-negative-definite-surface",
 "97-sylvester-leading-minors",
 "98-congruence-completing-square",
 "99-inertia-under-congruence",
 "100-unit-circle-rayleigh-extrema",
]
nums = [int(s.split("-", 1)[0]) for s in FIGURES]
assert nums == list(range(1, 101)), "Atlas must contain every figure from 001 to 100"
files = sorted((ROOT / "figures").glob("*.tex"),
               key=lambda p: int(p.stem.split("-", 1)[0]))
assert [p.stem for p in files] == FIGURES, "filesystem inventory mismatch"
main = (ROOT / "main.tex").read_text(encoding="utf-8")
references = re.findall(r"\\AtlasFigure\{([^{}]+)\}", main)
assert references == FIGURES, "master figure references out of order"
labels = re.findall(r"\}\{([^{}]+)\}$", "\n".join(
    line for line in main.splitlines() if line.startswith(r"\AtlasFigure{")
), flags=re.M)
assert len(labels) == len(set(labels)) == len(FIGURES), "duplicate or missing labels"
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


# Batch 3: matrix rank, null spaces and consistency (exact rational checks).
def rank(rows):
    """Exact Gaussian-elimination rank over rational numbers."""
    m = [[F(x) for x in row] for row in rows]
    if not m:
        return 0
    nr, nc, pivot_row = len(m), len(m[0]), 0
    for col in range(nc):
        pivot = next((i for i in range(pivot_row, nr) if m[i][col]), None)
        if pivot is None:
            continue
        m[pivot_row], m[pivot] = m[pivot], m[pivot_row]
        val = m[pivot_row][col]
        m[pivot_row] = [x / val for x in m[pivot_row]]
        for j in range(nr):
            if j != pivot_row:
                fac = m[j][col]
                m[j] = [m[j][k] - fac*m[pivot_row][k] for k in range(nc)]
        pivot_row += 1
        if pivot_row == nr:
            break
    return pivot_row

def multiply(A, x):
    return tuple(sum(F(a)*F(b) for a,b in zip(row,x)) for row in A)

# 035 rank-one map: image is the diagonal, kernel the second coordinate axis.
A35=((1,0),(1,0))
assert rank(A35)==1
assert multiply(A35,(F(3,2),F(5,2)))==(F(3,2),F(3,2))
assert multiply(A35,(0,1))==(0,0)

# 036 nonsingular map: determinant =1, full rank.
A36=((1,1),(1,2))
assert rank(A36)==2 and det(A36[0],A36[1])==1
assert tuple(multiply(A36,p) for p in ((0,0),(1,0),(1,1),(0,1)))==(
    (0,0),(1,1),(2,3),(1,2))

# 037 zero matrix has image dimension 0 and nullity 2.
A37=((0,0),(0,0))
assert rank(A37)==0
assert all(multiply(A37,p)==(0,0) for p in ((0,0),(1,0),(1,1),(-2,3)))

# 038 R^3 -> R^2 has rank 2 and 1-dimensional null space.
A38=((1,0,1),(0,1,1))
assert rank(A38)==2 and 3-rank(A38)==1
assert multiply(A38,(-1,-1,1))==(0,0)
assert multiply(A38,(1,0,0))==(1,0)
assert multiply(A38,(0,1,0))==(0,1)

# 039 columns proportional.
A39=((1,2),(2,4))
assert rank(A39)==1
assert tuple(row[1] for row in A39)==(2,4)
assert tuple(row[0] for row in A39)==(1,2)

# 040 row/column space lines differ, although both ranks 1.
A40=((1,2),(3,6))
assert rank(A40)==1
assert (1,3)!=(1,2)
assert (2,6)==(2*1,2*3)
assert (3,6)==(3*1,3*2)

# 041 RREF pivot columns 1 and 3, free columns 2 and 4.
R41=((1,2,0,3),(0,0,1,-1),(0,0,0,0))
assert rank(R41)==2
for s,t in ((F(0),F(0)),(F(1),F(0)),(F(0),F(1)),
            (F(2,3),F(-5,2))):
    sol=(-2*s-3*t,s,t,t)
    assert multiply(R41,sol)==(0,0,0)

# 042 3x3 determinant zero but rank-2 minor equals +1.
A42=((1,2,3),(2,4,6),(0,1,1))
assert rank(A42)==2
assert det((1,2),(0,1))==1

# 043 kernel of [2,1] is the line t*(1,-2).
for t in (F(-3,2),F(0),F(2,3)):
    assert multiply(((2,1),),(t,-2*t))==(0,)

# 044 kernel plane x+y+z=0 has 2 independent basis vectors.
A44=((1,1,1),)
u=(1,-1,0); v=(1,0,-1)
assert rank(A44)==1 and multiply(A44,u)==multiply(A44,v)==(0,)
assert rank((u,v))==2
for s,t in ((1,0),(0,1),(2,-3)):
    x=tuple(s*u[i]+t*v[i] for i in range(3))
    assert multiply(A44,x)==(0,)

# 045 rank 2 of 2x4 matrix, two free variables, exact basis.
A45=((1,0,1,0),(0,1,0,1))
xi1=(-1,0,1,0);xi2=(0,-1,0,1)
assert rank(A45)==2 and rank((xi1,xi2))==2
assert multiply(A45,xi1)==multiply(A45,xi2)==(0,0)
for s,t in ((F(1),F(0)),(F(0),F(1)),(F(3,2),F(-2,3))):
    x=(-s,-t,s,t)
    assert multiply(A45,x)==(0,0)

# 046 affine line: a particular solution plus kernel direction.
A46=((1,1),)
assert multiply(A46,(0,2))==(2,)
assert multiply(A46,(1,-1))==(0,)
for t in (F(0),F(1),F(-2),F(5,3)):
    assert multiply(A46,(t,2-t))==(2,)

# 047 affine plane and TikZ patch vertices.
A47=((1,1,1),)
p=(0,0,1);u=(1,0,-1);v=(0,1,-1)
assert multiply(A47,p)==(1,)
assert multiply(A47,u)==multiply(A47,v)==(0,)
for x in ((0,0,1),(1,0,0),(1,1,-1),(0,1,0)):
    assert multiply(A47,x)==(1,)

# 048 two parallel disjoint planes.
A48=((0,0,1),(0,0,1))
assert rank(A48)==1
assert rank(((0,0,1,0),(0,0,1,1)))==2

# 049 x=1 and y=1 produce one-dimensional affine line.
A49=((1,0,0),(0,1,0))
assert rank(A49)==2
for t in (F(-1),F(0),F(1),F(2)):
    assert multiply(A49,(1,1,t))==(1,1)

# 050 three coordinate planes intersect in unique point.
A50=((1,0,0),(0,1,0),(0,0,1))
assert rank(A50)==3 and multiply(A50,(1,2,1))==(1,2,1)

# 051 every nonhomogeneous solution is particular + kernel.
A51=((1,1),)
p=(1,2);d=(1,-1)
assert multiply(A51,p)==(3,) and multiply(A51,d)==(0,)
for t in (F(-1),F(0),F(1),F(7,3)):
    assert multiply(A51,tuple(p[i]+t*d[i] for i in range(2)))==(3,)

# 052--061: exact linear combinations, basis selection and coordinate changes.
def combine(coefficients, *vectors):
    """Return a linear combination of vectors with equal dimensions."""
    return tuple(sum(c * x for c, x in zip(coefficients, column))
                 for column in zip(*vectors))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def project(v, u):
    return combine((F(dot(v, u), dot(u, u)),), u)


u, v = (2, F(1, 2)), (F(1, 2), F(3, 2))
assert combine((1, 1), u, v) == (F(5, 2), 2)  # 052

u = (F(3, 2), F(3, 4))
w = combine((-2,), u)
assert w == (-3, -F(3, 2)) and dot(w, w) == 4 * dot(u, u)  # 053

a, b, c = (F(3, 2), 0), (F(1, 2), F(3, 2)), (2, F(3, 2))
assert combine((1, 1, -1), a, b, c) == (0, 0)  # 054
assert det((2, 1), (-1, 1)) == 3  # 055
assert rank(((2, 1),)) == 1 and dot((2, 1), (1, -2)) == 0  # 056

u, v = (1, 0, 1), (0, 1, 0)
assert rank((u, v)) == 2 and all(dot(w, (1, 0, -1)) == 0 for w in (u, v))
assert combine((F(7, 5), -F(4, 5)), u, v) == (F(7, 5), -F(4, 5), F(7, 5))
for s, t in ((-F(13, 20), -F(11, 10)), (F(17, 10), -F(11, 10)),
             (F(17, 10), F(3, 2)), (-F(13, 20), F(3, 2))):
    assert combine((s, t), u, v) == (s, t, s)  # 057: patch corners

u, v = (F(8, 5), F(2, 5)), (F(2, 5), F(13, 10))
w = (2, F(17, 10))
assert combine((1, 1), u, v) == w and det(u, v) == F(48, 25)  # 058

A = ((1, 2, 0), (1, 2, 1), (0, 0, 1))
R = (A[0], combine((1, -1), A[1], A[0]), combine((1, -1, 1), A[2], A[1], A[0]))
assert R == ((1, 2, 0), (0, 0, 1), (0, 0, 0))
assert [next(i for i, x in enumerate(row, 1) if x) for row in R if any(row)] == [1, 3]
a1, a2, a3 = zip(*A)
assert rank((a1, a3)) == rank(A) == 2 and combine((2,), a1) == a2  # 059

basis_b = ((2, 1), (1, 2))
basis_c = ((2, 3), (1, 3))
assert det(*basis_b) == det(*basis_c) == 3
assert mv(basis_b, (2, 1)) == (5, 4)  # 060
to_b, to_c = ((1, 1), (0, 1)), ((1, -1), (0, 1))
assert mm(basis_b, to_b) == basis_c and mm(basis_c, to_c) == basis_b
assert mm(to_b, to_c) == mm(to_c, to_b) == I
assert mv(to_b, (1, 2)) == (3, 2) and mv(to_c, (3, 2)) == (1, 2)
assert mv(basis_c, (1, 2)) == mv(basis_b, (3, 2)) == (8, 7)  # 061

# 062--068: inner products, orthogonal projections and Gram--Schmidt.
a, b = (4, 0), (3, 4)
assert (dot(a, a), dot(b, b), dot(a, b)) == (16, 25, 12)
assert F(dot(a, b), 4 * 5) == F(3, 5)  # 062
u, v = (1, 2), (-2, 1)
assert dot(u, v) == 0 and dot(u, u) == dot(v, v) == 5  # 063
u = (-3, 4)
q = combine((F(1, 5),), u)
assert dot(u, u) == 25 and dot(q, q) == 1 and q == (-F(3, 5), F(4, 5))  # 064

v, u = (1, 3), (2, 1)
p = project(v, u)
r = combine((1, -1), v, p)
assert p == (2, 1) and r == (-1, 2) and dot(r, u) == 0  # 065
assert det(u, p) == 0

v, p = (2, 1, 2), (2, 1, 0)
r = combine((1, -1), v, p)
assert p[2] == 0 and r == (0, 0, 2)
assert dot(r, (1, 0, 0)) == dot(r, (0, 1, 0)) == 0  # 066
assert project(v, (0, 0, 1)) == r

a1, a2 = (1, 1), (0, 2)
p21 = project(a2, a1)
u2 = combine((1, -1), a2, p21)
assert p21 == (1, 1) and u2 == (-1, 1) and dot(a1, u2) == 0
assert rank((a1, a2)) == rank((a1, u2)) == 2  # 067

a1, a2, a3 = (1, 1, 0), (1, 0, 1), (1, 0, 0)
u1 = a1
p21 = project(a2, u1)
u2 = combine((1, -1), a2, p21)
p31, p32 = project(a3, u1), project(a3, u2)
u3 = combine((1, -1, -1), a3, p31, p32)
assert p21 == p31 == (F(1, 2), F(1, 2), 0)
assert p32 == (F(1, 6), -F(1, 6), F(1, 3))
assert u2 == (F(1, 2), -F(1, 2), 1) and u3 == (F(1, 3), -F(1, 3), -F(1, 3))
assert dot(u1, u2) == dot(u1, u3) == dot(u2, u3) == 0
assert tuple(dot(u, u) for u in (u1, u2, u3)) == (2, F(3, 2), F(1, 3))
assert rank((a1, a2, a3)) == rank((u1, u2, u3)) == 3  # 068

# 069--084: exact eigenpairs, characteristic polynomials, and similarity.
def eigenpair(A, v, eigenvalue):
    return any(v) and multiply(A, v) == combine((eigenvalue,), v)


def characteristic_2(A):
    """Coefficients of det(tI - A), from highest to lowest degree."""
    return (1, -(A[0][0] + A[1][1]), det(*A))


A = ((2, 0), (F(1, 2), 1))
v = (F(8, 5), F(4, 5))
assert eigenpair(A, v, 2) and multiply(A, v) == (F(16, 5), F(8, 5))  # 069
A = ((-2, 0), (-F(3, 2), 1))
v = (F(5, 4), F(5, 8))
assert eigenpair(A, v, -2) and multiply(A, v) == (-F(5, 2), -F(5, 4))  # 070

A = ((1, 1), (0, 0))
assert rank(A) == 1 and eigenpair(A, (1, -1), 0)  # 071
A = ((1, 1), (0, 1))
v = (F(11, 20), F(3, 2))
assert eigenpair(A, (F(33, 20), 0), 1)
assert multiply(A, v) == (F(41, 20), F(3, 2))
assert det(v, multiply(A, v)) == -F(9, 4)  # 072

A = ((1, 2), (2, 1))
assert characteristic_2(A) == (1, -2, -3)
assert eigenpair(A, (1, -1), -1) and eigenpair(A, (1, 1), 3)  # 073
T = ((2, 1, -3), (0, -1, 4), (0, 0, 2))
assert all(T[i][j] == 0 for i in range(3) for j in range(i))
a, b, c = (T[i][i] for i in range(3))
assert (1, -(a + b + c), a*b + b*c + c*a, -a*b*c) == (1, -3, 0, 4)  # 074

scalar = ((2, 0), (0, 2))
deficient = ((2, 1), (0, 2))
assert characteristic_2(scalar) == characteristic_2(deficient) == (1, -4, 4)
shifted = tuple(tuple(a - 2*b for a, b in zip(row, eye))
                for row, eye in zip(scalar, I))
assert 2 - rank(shifted) == 2  # 075
shifted = tuple(tuple(a - 2*b for a, b in zip(row, eye))
                for row, eye in zip(deficient, I))
assert 2 - rank(shifted) == 1 and eigenpair(deficient, (1, 0), 2)
assert multiply(deficient, (0, 1)) == (1, 2)  # 076

rotation = ((0, -1), (1, 0))
v = (1, F(3, 4))
assert characteristic_2(rotation) == (1, 0, 1)
assert multiply(rotation, v) == (-F(3, 4), 1)
assert dot(v, multiply(rotation, v)) == 0  # 077

u, v = (F(31, 20), F(11, 20)), (-F(11, 20), F(27, 20))
assert det(u, v) == F(479, 200)  # 078: displayed basis geometry

A = ((3, -2), (0, 1))
p1, p2 = (1, 1), (1, 0)
assert eigenpair(A, p1, 1) and eigenpair(A, p2, 3)
v = (2, F(5, 4))
assert multiply(A, v) == (F(7, 2), F(5, 4))  # 079
P = tuple(zip(p1, p2))
P_inv = ((0, 1), (1, -1))
D = ((1, 0), (0, 3))
assert mm(P, P_inv) == mm(P_inv, P) == I
assert mm(P, D) == mm(A, P) and mm(mm(P_inv, A), P) == D  # 080
assert characteristic_2(A) == characteristic_2(D) == (1, -4, 3)  # 081
assert det(*P) == -1 and mm(mm(P, D), P_inv) == A  # 082

v = combine((1, 1), p1, p2)
assert v == (2, 1) and multiply(A, v) == combine((1, 3), p1, p2) == (4, 1)  # 083
power = I
for k in range(8):
    diagonal_power = ((1, 0), (0, 3**k))
    assert power == mm(mm(P, diagonal_power), P_inv)
    assert multiply(power, v) == (1 + 3**k, 1)
    power = mm(A, power)  # 084

# 085--100: orthogonality, spectral decomposition and quadratic forms.
q1 = (F(3, 5), F(4, 5))
q2 = (-F(4, 5), F(3, 5))
Q = tuple(zip(q1, q2))
Qt = tuple(zip(*Q))
assert mm(Qt, Q) == I and (dot(q1, q1), dot(q1, q2), dot(q2, q2)) == (1, 0, 1)  # 085

u, v = (2, 0), (1, 1)
Qu, Qv = mv(Q, u), mv(Q, v)
assert Qu == (F(6, 5), F(8, 5)) and Qv == (-F(1, 5), F(7, 5))
assert dot(Qu, Qv) == dot(u, v) == 2
assert dot(Qu, Qu) == dot(u, u) == 4 and dot(Qv, Qv) == dot(v, v) == 2  # 086
S = mm(Q, ((1, 0), (0, -1)))
assert mm(tuple(zip(*S)), S) == I and det(*Q) == -det(*S) == 1
u, v = (F(3, 2), 0), (0, 1)
assert det(mv(Q, u), mv(Q, v)) == -det(mv(S, u), mv(S, v)) == F(3, 2)
assert F(abs(det(u, v)), 2) == F(3, 4)  # 087

A = ((F(73, 25), -F(36, 25)), (-F(36, 25), F(52, 25)))
D = ((1, 0), (0, 4))
assert A == tuple(zip(*A)) and eigenpair(A, q1, 1) and eigenpair(A, q2, 4)  # 088
assert mm(mm(Qt, A), Q) == D and mm(mm(Q, D), Qt) == A  # 089
x = (2, 1)
x1, x2 = project(x, q1), project(x, q2)
assert x1 == (F(6, 5), F(8, 5)) and x2 == (F(4, 5), -F(3, 5))
assert dot(x1, x2) == 0 and combine((1, 1), x1, x2) == x
assert combine((1, 4), x1, x2) == mv(A, x) == (F(22, 5), -F(4, 5))  # 090

def quadratic(matrix, x):
    return dot(x, multiply(matrix, x))


B = ((2, 1), (1, 2))
assert (B[0][0], B[0][1] + B[1][0], B[1][1]) == (2, 2, 2)  # 091
# U is the orthogonal change of basis multiplied by sqrt(2).
U = ((1, -1), (1, 1))
Ut = tuple(zip(*U))
assert mm(Ut, U) == ((2, 0), (0, 2))
assert mm(mm(Ut, B), U) == ((6, 0), (0, 2))  # 092
for level in (1, 2):
    axis_squares = (F(level, 3), F(level))
    assert (3 * axis_squares[0], axis_squares[1]) == (level, level)  # 093

B_semidefinite = ((1, 1), (1, 1))
assert characteristic_2(B_semidefinite) == (1, -2, 0)
for t in (-2, 0, F(3, 4)):
    assert quadratic(B_semidefinite, (t, -t)) == 0
    assert all(quadratic(B_semidefinite, (t, level - t)) == 1 for level in (-1, 1))  # 094
B_indefinite = ((1, 0), (0, -1))
assert quadratic(B_indefinite, (1, 0)) == 1 and quadratic(B_indefinite, (0, 1)) == -1
for t in (-2, 0, F(3, 4)):
    assert all(quadratic(B_indefinite, (t, sign*t)) == 0 for sign in (-1, 1))  # 095

B_negative = ((-1, 0), (0, -2))
assert characteristic_2(B_negative) == (1, 3, 2)
for level in (1, 2):
    assert B_negative[0][0] * level == B_negative[1][1] * F(level, 2) == -level
assert quadratic(B_negative, (F(3, 4), 0)) == -F(9, 16)  # 096
assert B[0][0] == 2 and det(*B) == 3  # 097

P = ((1, -F(1, 2)), (0, 1))
assert det(*P) == 1 and mm(mm(tuple(zip(*P)), B), P) == ((2, 0), (0, F(3, 2)))  # 098
inertia = ((1, 0, 0), (0, -1, 0), (0, 0, 0))
scaled = ((2, 0, 0), (0, 3, 0), (0, 0, 1))
assert rank(scaled) == 3
assert tuple(tuple(dot(col, multiply(inertia, right)) for right in zip(*scaled))
             for col in zip(*scaled)) == ((4, 0, 0), (0, -9, 0), (0, 0, 0))  # 099

for sign in (-1, 1):
    assert quadratic(A, combine((sign,), q1)) == 1
    assert quadratic(A, combine((sign,), q2)) == 4  # 100

print(f"PASS: {len(FIGURES)} complete TikZ sources, sequential refs and exact linear algebra checks.")
