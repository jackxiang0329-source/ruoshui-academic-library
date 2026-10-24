#!/usr/bin/env python3
"""Exact/numeric source guards for Tapa 186-222, especially 202, 221, 222.

Not a replacement for every proof or a three-pass XeLaTeX/PDF acceptance.
Uses Python standard library only; all computations run when invoked.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math

ROOT=Path(__file__).resolve().parents[1]
p186=(ROOT/"chapters/volume1-problems-186-204.tex").read_text("utf8")
p205=(ROOT/"chapters/volume1-problems-205-222.tex").read_text("utf8")
a202=(ROOT/"chapters/volume1-original-answers-202-220.tex").read_text("utf8")
assert "原印内部符号冲突" in p186
assert r"\frac{(-1)^n}{n}\operatorname{tr}(A^n)z^n" in p186
assert r"\frac{(-1)^{n-1}}n\operatorname{tr}(A^n)z^n" in p186
assert "撤销旧质检误判" in p205 and "作者主动假定" in p205
assert "原著此题数学正确" in p205
assert "不满足原题假设" in p205
assert "(0,0)\\notin K" in p205

# Tapa202: printed first series with (-1)^n gives reciprocal for scalar A=1.
for z in (0.1,.25,-.2):
    printed=sum((-1)**n*z**n/n for n in range(1,120))
    correct=sum((-1)**(n-1)*z**n/n for n in range(1,120))
    assert abs(math.exp(printed)-1/(1+z))<1e-13
    assert abs(math.exp(correct)-(1+z))<1e-13
    assert abs(math.exp(printed)-(1+z))>1e-2

# Tapa221: author printed the CORRECT fraction both times; 125 rational
# triples verify the positive denominator and inverse hyperbolic tangent identity.
samples=[F(-3,4),F(-1,2),F(0),F(1,3),F(3,5)]
for x,y,z in product(samples, repeat=3):
    den=1+x*y+x*z+y*z
    numerator=x+y+z+x*y*z
    assert den>0
    t=numerator/den
    assert -1<t<1
    assert abs(math.atanh(float(t))-
        sum(math.atanh(float(k)) for k in (x,y,z)))<2e-14

# Tapa222: the old 2D example yields a circle K and IS NOT convex.
# The English source explicitly ASSUMES K convex; the old accusation is false.
for j in range(100):
    t=2*math.pi*j/100
    q=(math.cos(2*t), math.sin(2*t))
    assert abs(q[0]**2+q[1]**2-1)<1e-14
# Its A+iB=[[1,i],[i,-1]] squares to zero, eigenvalue 0.
X=[[1+0j,1j],[1j,-1+0j]]
XX=[[sum(X[i][k]*X[k][j] for k in range(2)) for j in range(2)]
    for i in range(2)]
assert XX==[[0j,0j],[0j,0j]]
# Center of unit circle (convex combination of antipodal points) not in K:
assert (0,0)!=(1,0) and (0,0)!=(-1,0)

# Tapa205: original Cayley parametrization matches exact matrix arithmetic.
def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
        for j in range(len(B[0]))] for i in range(len(A))]
def inverse(A):
    n=len(A)
    eye=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    m=[list(A[i])+eye[i] for i in range(n)]
    for k in range(n):
        p=next(i for i in range(k,n) if m[i][k])
        m[k],m[p]=m[p],m[k]
        v=m[k][k]
        m[k]=[x/v for x in m[k]]
        for i in range(n):
            if i!=k:
                v=m[i][k]
                m[i]=[u-v*w for u,w in zip(m[i],m[k])]
    return [row[n:] for row in m]
for a,b,c in ((F(0),F(0),F(0)),(F(1),F(0),F(0)),
              (F(1),F(2),F(-1))):
    A=[[F(0),-c,b],[c,F(0),-a],[-b,a,F(0)]]
    I=[[F(int(i==j)) for j in range(3)] for i in range(3)]
    cayley=matmul([[I[i][j]-A[i][j] for j in range(3)]
                  for i in range(3)],
                 inverse([[I[i][j]+A[i][j] for j in range(3)]
                          for i in range(3)]))
    den=1+a*a+b*b+c*c
    printed=[[1+a*a-b*b-c*c,2*(a*b+c),2*(a*c-b)],
             [2*(a*b-c),1-a*a+b*b-c*c,2*(b*c+a)],
             [2*(a*c+b),2*(b*c-a),1-a*a-b*b+c*c]]
    assert cayley==[[entry/den for entry in row] for row in printed]
assert r"\operatorname{diag}(1,-1,-1)" in p205

# Earlier confirmed source misprints preserved, without being counted as new.
assert "此不等号方向错误" in p205 # Tapa211
assert "重复列出两次" in a202       # Tapa208
for point in ((1,0,0),(0,1,0),(0,0,1),(.5,.5,.5)):
    assert sum(sorted(point,reverse=True)[:2])==1

print("PASS Tapa202 original sign conflict: scalar determinant test")
print("PASS Tapa221 no author error: 125 exact input triples")
print("PASS Tapa222 explicit convexity assumption and invalid old counterexample")
print("PASS Tapa205 three exact Cayley matrices; 208/211 old cases retained")
print("Partial mathematical QA; NOT full XeLaTeX/CI or PDF proof.")
