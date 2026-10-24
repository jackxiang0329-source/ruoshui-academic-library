#!/usr/bin/env python3
"""Vol I 297--333: source-faithfulness + exact finite mathematical regressions.

Focused guards for Tapas 308, 311, 326, 327, 330, 332.
Does not certify all 37 theorems, the full XeLaTeX build or PDF visuals.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math
import re

ROOT=Path(__file__).resolve().parents[1]

# Whole-Volume-I structure guard: the 17 chapters referenced by main.tex
# must cover the ordered consecutive problem IDs 1..333 without duplicates.
main=(ROOT/"main.tex").read_text(encoding="utf8")
problem_chapters=re.findall(
    r"\\input\{chapters/(volume1-problems-[^}]+\.tex)\}",main)
assert len(problem_chapters)==17,(len(problem_chapters),problem_chapters)
ids=[]
for name in problem_chapters:
    source=(ROOT/"chapters"/name).read_text(encoding="utf8")
    ids.extend(int(n) for n in
               re.findall(r"\\tapaproblem\{(\d+)（",source))
assert ids==list(range(1,334)),(len(ids),len(set(ids)),
    [n for n in range(1,334) if n not in ids])

Q=(ROOT/"chapters/volume1-problems-297-314.tex").read_text(encoding="utf8")
A=(ROOT/"chapters/volume1-original-answers-320-327.tex").read_text(encoding="utf8")
C=(ROOT/"chapters/volume1-original-answers-328-333.tex").read_text(encoding="utf8")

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

print("PASS: Tapas 308,311,326,327,330,332 exact/source regressions")
print("PASS: 17 referenced Vol-I question chapters, exactly IDs 1..333")
print("Focused check only; not all 37 proofs nor a PDF build.")
