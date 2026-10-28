#!/usr/bin/env python3
"""Focused first-volume Tapas 149--185: source guards + independent exact witnesses.

Standard library only.  This is not 37 complete proofs or a PDF acceptance test.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
from math import cos, sin, pi, factorial, sqrt

ROOT=Path(__file__).resolve().parents[1]
P1=(ROOT/"chapters/volume1-problems-149-222.tex").read_text(encoding="utf-8")
P2=(ROOT/"chapters/volume1-problems-149-222.tex").read_text(encoding="utf-8")
A=(ROOT/"chapters/volume1-original-answers-149-257.tex").read_text(encoding="utf-8")
A2=(ROOT/"chapters/volume1-original-answers-149-257.tex").read_text(encoding="utf-8")

def matrix_product(X,Y):
    return [[sum(X[i][k]*Y[k][j] for k in range(len(Y)))
             for j in range(len(Y[0]))] for i in range(len(X))]
def transpose(X):
    return [list(row) for row in zip(*X)]
def determinant(M):
    n=len(M)
    return sum(
        (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        * __import__("math").prod(M[i][p[i]] for i in range(n))
        for p in permutations(range(n))
    )
def add(X,Y):
    return [[a+b for a,b in zip(x,y)] for x,y in zip(X,Y)]

# 149: source left-ODE Y''=AY but printed candidate gives Y''(0)=M0 A.
a=[[Q(1),Q(0)],[Q(0),Q(0)]]
m=[[Q(0),Q(1)],[Q(1),Q(0)]]
assert matrix_product(m,a)!=matrix_product(a,m)
assert "Y_{\\mathrm{印}}''(0)" in P1 and "C(t)M_0+S(t)M_1" in P1

# 152: the printed secondary Heron formula wrongly includes another 1/4.
p=Q(3+4+5,2)
product=p*(p-3)*(p-4)*(p-5)
assert product==36
assert Q(1,4)*6==Q(3,2)!=Q(6)
assert "第143页" in A and "确实印有" in A
assert "3\\cdot4/2=6" in A

# 159: source image shows equality with a radical, not a dubious sign.
assert "物理第51页" in P1 and "等号成立当且仅当" in P1
# E.g. n=4,p=1, V=span(1,1,1,1): all squared distances 3/4.
assert 1-Q(1,4)==Q(3,4)
# But V=span(e1) has distances squared 0,1,1,1.
assert max([0,1,1,1])>Q(3,4)

# 160: explicit path exp(i pi t) never hits 0 and joins 1 with -1.
for t in (0,Q(1,4),Q(1,2),Q(3,4),1):
    z=complex(cos(pi*float(t)),sin(pi*float(t)))
    assert abs(abs(z)-1)<1e-14
assert "路径连通" in A and "不连通" in A

# 162: source printed extra outer modulus is redundant, not an erratum.
assert "物理第52页" in P1 and "Frobenius" in P1
for X in ([[1,2],[3,4]], [[1,0],[0,-1]], [[0,0],[0,0]]):
    energy=sum(v*v for row in X for v in row)
    trace=X[0][0]+X[1][1]
    assert Q(energy)-Q(trace*trace,2)>=0

# 165: for f(x)=exp(x), at x=0 every derivative is 1,
# and Delta_n = exp(n*x)/n!, checked by exact determinants.
for n in range(1,8):
    M=[[Q(1,factorial(i-j+1)) if i-j+1>=0 else Q(0)
        for j in range(n)] for i in range(n)]
    assert determinant(M)==Q(1,factorial(n)),n

# 169: three exact block examples (invertible/singular/zero D).
AA=[[Q(2),Q(3)],[Q(4),Q(6)]]
BB=[[Q(1),Q(2)],[Q(3),Q(5)]]
for C,D,rank_d in [
    ([[Q(0),Q(2)],[Q(0),Q(7)]], [[Q(1),Q(0)],[Q(0),Q(0)]],1),
    ([[Q(0),Q(2)],[Q(-2),Q(0)]],[[Q(1),Q(0)],[Q(0),Q(1)]],2),
    ([[Q(1),Q(2)],[Q(3),Q(4)]],[[Q(0),Q(0)],[Q(0),Q(0)]],0)
]:
    assert add(matrix_product(C,transpose(D)),matrix_product(D,transpose(C)))==[[0,0],[0,0]]
    M=[AA[i]+BB[i] for i in range(2)]+[C[i]+D[i] for i in range(2)]
    X=add(matrix_product(AA,transpose(D)),matrix_product(BB,transpose(C)))
    assert determinant(M)==(-1)**(2-rank_d)*determinant(X)
    assert determinant(M)**2==determinant(X)**2

# 174: half-turn around z has diagonal(-1,-1,1), trace -1.
assert "1+2\\cos r" in A
assert abs((1+cos(pi))-0)<1e-12
assert abs((1+2*cos(pi))-(-1))<1e-12

# 180: a=0,q=0 makes (b) PSD but violates strict (a).
assert "A=0" in P2 and "Q=0" in P2
# 185: original indefinite counterexample to both diagonal blocks positive.
assert "1&-2" in A2 and "-2&1" in A2
assert determinant([[Q(1),Q(-2)],[Q(-2),Q(1)]])==-3

print("PASS: 149/152/159/160/162/165/169/174/180/185")
print("Exact algebra/source guards only; no 37-problem or whole-book PDF acceptance.")
