#!/usr/bin/env python3
"""Vol I 297--333: source-faithfulness + exact finite mathematical regressions.

Focused guards for Tapas 308, 311, 326, 327, 330, 332.
Does not certify all 37 theorems, the full XeLaTeX build or PDF visuals.
"""
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import math
import re

ROOT=Path(__file__).resolve().parents[1]

# Whole-Volume-I structure guard: five consolidated modules in main.tex
# must cover the ordered consecutive problem IDs 1..333 without duplicates.
main=(ROOT/"main.tex").read_text(encoding="utf8")
problem_chapters=re.findall(
    r"\\(?:input|TapaInput)\{chapters/(volume1-problems-[^}]+\.tex)\}",main)
assert len(problem_chapters)==5,(len(problem_chapters),problem_chapters)
ids=[]
for name in problem_chapters:
    source=(ROOT/"chapters"/name).read_text(encoding="utf8")
    ids.extend(int(n) for n in
               re.findall(r"\\tapaproblem\{(\d+)（",source))
assert ids==list(range(1,334)),(len(ids),len(set(ids)),
    [n for n in range(1,334) if n not in ids])

Q=(ROOT/"chapters/volume1-problems-297-333.tex").read_text(encoding="utf8")
A=(ROOT/"chapters/volume1-original-answers-258-333.tex").read_text(encoding="utf8")
C=(ROOT/"chapters/volume1-original-answers-258-333.tex").read_text(encoding="utf8")

# Original #308 third line used (tr A)^2/2, while the previous
# Chinese text silently substituted a stronger trace-variance factor.
assert r"\frac{(\operatorname{tr}A)^2}{2}" in Q
assert "2026-10-24原印逐符号纠正" in Q
assert r"\operatorname{tr}(A^2)" in Q
# Original #311 explicitly assumes S1*S2 symmetric: no false critique.
assert "正式撤销历史质检误判" in Q
assert "S_1S_2=(S_1S_2)^{\\mathsf T}=S_2S_1".replace(
    "\\\\", "\\") in Q
# Actual author #326 volume expansion is wrong; exact correct answer retained.
assert "原版物理第165页式(1)的确定数学错误" in A
assert r"V_{\mathrm{印}}" in A
assert "h^2+3ah+3a^2" in A
# Author #327 forgot the integer boundary n=5 in its growth statement.
assert "本轮新确认的原印整数边界错误" in A
assert r"1\le n\le4" in A
assert r"n\ge5" in A
assert "I_3" in C and "事实上不成立" in C

# 308: both printed and sharper trace inequalities hold. These diagonal
# samples are exact rationals and do not purport to prove all SPD cases.
for a,b,c,d in product((F(1,3),F(1),F(2),F(5)), repeat=4):
    tA=a+b; tB=c+d
    theta=a*d+b*c
    trA2=a*a+b*b; trB2=c*c+d*d; trAB=a*c+b*d
    RHS1=theta*theta+tA*tA*c*d
    assert theta*tA*tB>=RHS1
    assert theta*(tB+a*b)*tA>RHS1
    RHS3=(trAB-tA*tB/2)**2
    printed=tA*tA/2*(trB2-tB*tB/2)
    sharp=(trA2-tA*tA/2)*(trB2-tB*tB/2)
    assert printed>=sharp>=RHS3

def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

# 311: commuting symmetric PD matrices yield symmetric PD M(t), exactly.
S1=[[F(2),F(1)],[F(1),F(2)]]
S2=[[F(3),F(1)],[F(1),F(3)]]
assert mm(S1,S2)==mm(S2,S1)
for t in (F(k,20) for k in range(21)):
    P=mm(S1,S2)
    M=[[(1-t)*S2[i][j]+t*P[i][j] for j in range(2)]
       for i in range(2)]
    assert M[0][1]==M[1][0]
    assert M[0][0]>0 and M[0][0]*M[1][1]-M[0][1]**2>0

# 326: printed and integrated polynomials demonstrably differ.
r,a,h=F(3),F(1),F(1)
v=r*r*h-((a+h)**3-a**3)/3
v_wrong=r*r*h-h*(h*h+a*h+a*a)/3
assert v==F(20,3) and v_wrong==8
for n in (5,6):
    h=2*r/n
    vlist=[]
    for k in range(n):
        x=-r+k*h
        vlist.append(r*r*h-((x+h)**3-x**3)/3)
    winners=[k for k,w in enumerate(vlist) if w==max(vlist)]
    assert winners==([2] if n==5 else [2,3])

# 327: growth ratio strictly greater than 1 only for integer n<=4.
assert 2*math.pi/6>1>2*math.pi/7
V=lambda n:math.pi**(n/2)/math.gamma(n/2+1)
assert max(range(1,26),key=V)==5
assert max(range(1,26),key=lambda n:n*V(n))==7

# 330: coefficient-weighted norm makes polynomial derivative bounded.
for coeffs in ((F(1),F(2),F(3)),(F(-7),F(0),F(4),F(1,2))):
    norm=sum(math.factorial(k)*abs(c) for k,c in enumerate(coeffs))
    derived=sum(math.factorial(k)*abs(c) for k,c in enumerate(coeffs) if k)
    assert derived<=norm

# 332: previously logged counterexample remains valid (original I3 comment
# has no f(2pi)=f(0) or derivative endpoint boundary assumption).
L=2*math.pi
g=lambda x:x*x-4*x**3/(3*L)
assert abs(g(0))<1e-14 and abs(g(L)+L*L/3)<1e-12

# Additional independent regressions for problems 297--299.
# These finite witnesses supplement, rather than replace, their general proofs.
T=(ROOT/"chapters/volume1-translator-proofs.tex").read_text(encoding="utf8")
numbers=[int(n) for n in re.findall(r"\\tapastranslatoranswer\{(\d+)\}",T)]
assert numbers==sorted(set(numbers)),("translator answer numbering",numbers)
for number in (297,298,299):
    assert numbers.count(number)==1,("missing or duplicate strict solution",number)
assert "Jordan" in T and "H_{ij}" in T and "B_p" in T

def det_exact_297_299(matrix):
    """Signed permutation formula; exact for small rational test matrices."""
    n=len(matrix)
    total=F(0)
    for order in permutations(range(n)):
        sign=(-1)**sum(order[i]>order[j] for i in range(n)
                      for j in range(i+1,n))
        prod=F(1)
        for i,j in enumerate(order):
            prod*=matrix[i][j]
        total+=sign*prod
    return total

def sub_297_299(a,b):
    return [[a[i][j]-b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]

def block_297_299(a,b,c,d):
    return [a[i]+b[i] for i in range(2)]+[c[i]+d[i] for i in range(2)]

# 297: a nontrivial Jordan block degenerates into a diagonal matrix
# under similarities; trace and determinant stay fixed for every t>0.
J=[[F(2),F(1)],[F(0),F(2)]]
for k in (2,3,7,101):
    t=F(1,k)
    D=[[F(1),F(0)],[F(0),t]]
    inverse=[[F(1),F(0)],[F(0),1/t]]
    transformed=mm(mm(inverse,J),D)
    assert transformed==[[F(2),t],[F(0),F(2)]]
    assert transformed[0][0]+transformed[1][1]==4
    assert det_exact_297_299(transformed)==4

# 298: the traceless diagonal matrix is a midpoint of two
# genuinely nilpotent 2x2 matrices, without taking closures.
Nplus=[[F(1),F(1)],[-F(1),-F(1)]]
Nminus=[[F(1),-F(1)],[F(1),-F(1)]]
zero=[[F(0),F(0)],[F(0),F(0)]]
assert mm(Nplus,Nplus)==zero and mm(Nminus,Nminus)==zero
assert [[(Nplus[i][j]+Nminus[i][j])/2 for j in range(2)]
        for i in range(2)]==[[F(1),F(0)],[F(0),-F(1)]]

# 299: two simultaneously upper-triangularizable commuting families,
# then one noncommuting family for which the formula is false.
families=[
    (
        [[1,0],[0,2]],[[3,0],[0,-1]],
        [[5,0],[0,0]],[[2,0],[0,4]],-104,
    ),
    (
        [[1,1],[0,1]],[[2,-3],[0,2]],
        [[3,1],[0,3]],[[-1,2],[0,-1]],49,
    ),
]
for a,b,c,d,expected in families:
    family=(a,b,c,d)
    assert all(mm(x,y)==mm(y,x) for x in family for y in family)
    left=det_exact_297_299(block_297_299(a,b,c,d))
    right=det_exact_297_299(sub_297_299(mm(a,d),mm(c,b)))
    assert left==right==expected,(left,right,expected)

e22=[[0,0],[0,1]]
e12=[[0,1],[0,0]]
e21=[[0,0],[1,0]]
assert mm(e22,e12)!=mm(e12,e22)
left=det_exact_297_299(block_297_299(e22,e22,e12,e21))
right=det_exact_297_299(sub_297_299(mm(e22,e21),mm(e12,e22)))
assert (left,right)==(0,1), (left,right)
print("PASS: Tapas 297--299 Jordan, nilpotent hull and block determinants")
print("PASS: exact commuting examples (-104, 49), noncommuting 0 != 1")

# 300,301,303,304: exact finite witnesses for four new translator proofs.
for number in (300,301,303,304):
    assert numbers.count(number)==1,("missing or duplicated translator proof",number)
assert "e^{-1/\\theta^2}" in T and "Loewner" in T
assert r"\operatorname{co}(\mathcal N_n)" in T

# 300: choose cos(t)=3/5 and sin(t)=4/5 so every matrix entry
# and both eigenpairs can be verified over exact rationals.
cs,ss=F(3,5),F(4,5)
cc,si=cs*cs-ss*ss,2*cs*ss
RM=[[cc,-si],[-si,-cc]]
RN=[[cc,si],[si,-cc]]
for R,u,v,sign in (
    (RM,[[ss],[cs]],[[cs],[-ss]],-1),
    (RN,[[cs],[ss]],[[ss],[-cs]],1),
):
    assert mm(R,R)==[[1,0],[0,1]]
    assert mm(R,u)==[[sign*u[0][0]],[sign*u[1][0]]]
    assert mm(R,v)==[[-sign*v[0][0]],[-sign*v[1][0]]]

# 301: one block has distinct roots ±sqrt(ab), unless ab=0.
# Exactly one nonzero anti-diagonal entry yields a nonzero
# square-zero block, hence a Jordan obstruction.
for a,b in ((F(0),F(0)),(F(3),F(5)),
            (F(3),F(0)),(F(0),F(5))):
    block=[[0,b],[a,0]]
    assert mm(block,block)==[[a*b,0],[0,a*b]]
    assert det_exact_297_299(block)==-a*b
    if (a==0)!=(b==0):
        assert block!=[[0,0],[0,0]]

# 303: 0 <= A <= B does not imply A^2 <= B^2.
A0=[[F(1),F(0)],[F(0),F(0)]]
B0=[[F(2),F(1)],[F(1),F(1)]]
assert det_exact_297_299(sub_297_299(B0,A0))==0
assert sub_297_299(B0,A0)[0][0]>0
square_diff=sub_297_299(mm(B0,B0),mm(A0,A0))
assert square_diff==[[4,3],[3,2]]
assert det_exact_297_299(square_diff)==-1
# An exact positive-definite inverse-order witness.
Bpos=[[F(3),F(1)],[F(1),F(2)]]
Ainv=[[F(1,2),F(0)],[F(0),F(1)]]
Binv=[[F(2,5),-F(1,5)],[-F(1,5),F(3,5)]]
assert mm(Bpos,Binv)==[[1,0],[0,1]]
inv_diff=sub_297_299(Ainv,Binv)
assert inv_diff[0][0]>0 and det_exact_297_299(inv_diff)==0

# 304: verify an example in which the strengthened Cauchy--Schwarz
# bound is strict relative to the ordinary bound, with exact rationals.
x=(F(1),F(2),F(-3))
y=(F(3),F(-1),F(2))
h=sum(min(a*a,b*b) for a,b in zip(x,y))
mx=sum(max(a*a,b*b) for a,b in zip(x,y))
up=sum(max(0,a*a-b*b) for a,b in zip(x,y))
down=sum(max(0,b*b-a*a) for a,b in zip(x,y))
sx=sum(a*a for a in x)
sy=sum(b*b for b in y)
assert (h,mx,up,down,sx,sy)==(6,22,8,8,14,14)
assert sx*sy==h*mx+up*down
assert sum(a*b for a,b in zip(x,y))**2<=h*mx<sx*sy
# For f(t)=1,g(t)=2t on [0,1], split at t=1/2 and integrate
# min(1,4t^2) and max(1,4t^2) exactly.
h,mx,up,down=F(2,3),F(5,3),F(1,3),F(2,3)
assert F(4,3)==h*mx+up*down
assert F(1)<=h*mx

print("PASS: Tapas 300,301,303,304 exact spectral, matrix-order, CS checks")

print("PASS: Tapas 308,311,326,327,330,332 exact/source regressions")
print("PASS: 5 consolidated Vol-I question modules, exactly IDs 1..333")
print("Focused check only; not all 37 proofs nor a PDF build.")
