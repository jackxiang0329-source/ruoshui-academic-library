#!/usr/bin/env python3
"""Exact finite QA for Mathematical Tapas Vol I, problems 112--148.

MATH_ONLY=1 checks independent algebra without repository source guards;
CI (the default) additionally reads and checks the actual committed TeX.
Neither mode proves the full book or produces a PDF.
"""
import math
import os
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(os.environ.get('ROOT_OVERRIDE',Path(__file__).resolve().parents[1]))
MATH_ONLY=os.environ.get('MATH_ONLY')=='1'
if not MATH_ONLY:
    p112=(ROOT/'chapters/volume1-problems-075-148.tex').read_text('utf-8')
    p131=(ROOT/'chapters/volume1-problems-075-148.tex').read_text('utf-8')
    a125=(ROOT/'chapters/volume1-original-answers-001-148.tex').read_text('utf-8')

# Tapa132: n=1 leaves (a1,a1) empty. Test meaningful n>=2 cases
# by constructing polynomial coefficients independently of product evaluation.
if not MATH_ONLY:
    assert '原印适用范围校勘' in p131 and r'\textbf{$n\ge2$}' in p131
    assert '连续应用 Rolle 定理 $n$ 次' in p131
def multiply_linear(coeff,root):
    out=[F(0)]*(len(coeff)+1)
    for i,c in enumerate(coeff):
        out[i]-=root*c
        out[i+1]+=c
    return out
for roots in ((F(0),F(1)),(F(-1),F(1,2),F(2)),
              (F(-2),F(-1),F(1),F(3))):
    n=len(roots)
    x=sum(roots)/n+F(1,13)
    coeff=[F(1)]
    for a in roots:
        coeff=multiply_linear(coeff,a)
    lhs=sum((c*x**i for i,c in enumerate(coeff)),F())
    nth=math.factorial(n)*coeff[n]
    rhs=math.prod(x-a for a in roots)*nth/math.factorial(n)
    assert lhs==rhs,(n,x,lhs,rhs)

# Tapa140: the historical printed rows conflict with Stirling S(n,k).
if not MATH_ONLY:
    assert '(1,4,1)' in a125 and '(1,17,8,1)' in a125
    assert '3&1&3&1' in a125 and '4&1&7&6&1' in a125
S={(1,1):1}
for n in range(1,9):
    for k in range(1,n+1):
        expected=sum((-1)**j*math.comb(k,j)*(k-j)**n
                     for j in range(k+1))
        assert expected%math.factorial(k)==0
        expected//=math.factorial(k)
        assert S.get((n,k),0)==expected,(n,k,S.get((n,k),0),expected)
    for k in range(1,n+2):
        S[(n+1,k)]=k*S.get((n,k),0)+S.get((n,k-1),0)
assert [S[3,k] for k in range(1,4)]==[1,3,1]
assert [S[4,k] for k in range(1,5)]==[1,7,6,1]
# Independent benchmark: if f(t)=t^3 then f(e^x)=e^(3x).
for n in range(1,9):
    actual=sum(S[(n,k)]*math.factorial(3)//math.factorial(3-k)
               for k in range(1,min(n,3)+1))
    assert actual==3**n,(n,actual,3**n)
assert 3+4*6+6==33 != 27
assert 3+17*6+8*6==153 != 81

# Tapa146: arbitrary real continuous functions, not probability densities.
if not MATH_ONLY:
    assert '没有' in p131 and '非负性假设' in p131
for mu in (F(0),F(1,7),F(1,2),F(5,7),F(1)):
    A=6*(mu-F(1,2))
    B=30*(mu*mu-mu+F(1,6))
    coeff=(1-A+B,2*A-6*B,6*B)
    moments=[sum((coeff[i]/F(i+k+1) for i in range(3)),F())
             for k in range(3)]
    assert moments==[1,mu,mu*mu],(mu,moments)

# Tapa130: retain the source-printed (y-x) coefficient instead of silently
# changing the historical problem to match the author's polynomial answer.
if not MATH_ONLY:
    assert "(y-x)f'(x)" in p112 and "原印公式的全部解" in p112
x,y=F(1),F(0)
lhs=x*x-y*y
rhs=(y-x)*2*x+F((x-y)**2,2)*2
assert lhs==1 and rhs==-1

print('PASS 132: n=1 is a missing exception; exact polynomial examples')
print('PASS 140: Stirling S(n,k) n=1..8 and independent cubic benchmark')
print('PASS 146: five rational parameters, all three exact signed moments')
print('PASS 130: original sign fails nonconstant quadratic test')
print('Local checks are finite and do not certify full XeLaTeX/PDF QA.')
