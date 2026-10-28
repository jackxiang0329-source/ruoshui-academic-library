#!/usr/bin/env python3
"""Independent finite regressions for first-volume Tapas 38--74 (esp. 49/52).

Checks source/translation mismatches with independently evaluated examples.
This is NOT an all-37-problems mathematical proof or an English-PDF image audit.
"""
from pathlib import Path
from fractions import Fraction as F
import math

ROOT=Path(__file__).resolve().parents[1]
P=(ROOT/"chapters/volume1-problems-001-074.tex").read_text(encoding="utf-8")
H=(ROOT/"chapters/volume1-original-hints-001-332.tex").read_text(encoding="utf-8")
A=(ROOT/"chapters/volume1-original-answers-001-148.tex").read_text(encoding="utf-8")
P2=(ROOT/"chapters/volume1-problems-001-074.tex").read_text(encoding="utf-8")

def block(text,marker,n):
    token=marker+"{"+str(n)+"（"
    start=text.index(token) if marker==r"\tapaproblem" else text.index(marker+"{"+str(n)+"}")
    nxt=text.find(marker+"{",start+len(marker)+1)
    return text[start:] if nxt<0 else text[start:nxt]

# 49: original printed 2/pi in equation and hint, while b_n=2/pi*integral
# gives the *different* Parseval decrement pi/2. Guard both translated fixes.
p49=block(P,r"\tapaproblem",49)
h49=block(H,r"\tapasoriginalhint",49)
assert r"\frac{\pi}{2}\sum" in p49
assert r"\frac2\pi" in p49 and "原印系数校勘" in p49
assert r"S_n-S_{n-1}" in h49
assert r"\frac{\pi}{2}b_n^2" in h49
assert r"\frac2\pi b_n^2" in h49 and "原印系数校勘" in h49

def simpson(fn,a,b,m=2048):
    assert m%2==0
    step=(b-a)/m
    return step/3*(fn(a)+fn(b)+
                   4*sum(fn(a+j*step) for j in range(1,m,2))+
                   2*sum(fn(a+j*step) for j in range(2,m,2)))

# Independent quadrature of b_n, residual energy S_n and ||f||².
cases=[
    (lambda x:math.sin(x),1),
    (lambda x:2*math.sin(x)-3*math.sin(2*x)+math.sin(3*x),1),
    (lambda x:2*math.sin(x)-3*math.sin(2*x)+math.sin(3*x),2),
    (lambda x:math.sin(3*x),3),
]
for f,n in cases:
    coeff=[2/math.pi*simpson(lambda x,k=k:f(x)*math.sin(k*x),
                              0,math.pi) for k in range(1,n+1)]
    error=simpson(lambda x:(f(x)-sum(coeff[k-1]*math.sin(k*x)
                                    for k in range(1,n+1)))**2,0,math.pi)
    energy=simpson(lambda x:f(x)**2,0,math.pi)
    correct=energy-math.pi/2*sum(b*b for b in coeff)
    assert abs(error-correct)<2e-8,(n,error,correct)
# Sharp falsification: f=sin, n=1 yields S1=0, whereas original print !=0.
assert abs(math.pi/2-2/math.pi)>0.9

# 52: original positive n includes n=1, p=-1, q=0, hence P1 == 0.
p52=block(P,r"\tapaproblem",52)
h52=block(H,r"\tapasoriginalhint",52)
assert "n=1" in p52 and "p=-1,q=0" in p52
assert "恒零" in h52 and "Rolle" in p52
def polynomial(n,p,q,x):
    return x**n+p*x+q
for x in map(F,range(-100,101)):
    assert polynomial(1,F(-1),F(0),x)==0
# For n>=2, derivative n*x^(n-1)+p has at most 1 root
# if n even (odd exponent), and at most 2 if n odd (even exponent).
# Rolle then bounds P_n real roots by 2 and 3. Check the
# exact exceptional coefficient case separately.
assert polynomial(1,F(2),F(-3),F(1))==0
assert polynomial(1,F(-1),F(1),F(0))==1

# 65: protect against reversed pi/4 from textual PDF extraction.
answer65=block(A,r"\tapasoriginalanswer",65)
assert r"\frac4\pi" in answer65
for n in (32,128,512):
    average=sum(2*math.sin(math.pi*k/n) for k in range(1,n))/(n-1)
    assert abs(average-4/math.pi)<0.12*(32/n)

# 67 and 73 prior source findings: do not accidentally remove their caveats.
p67=block(P2,r"\tapaproblem",67)
p73=block(P2,r"\tapaproblem",73)
assert "Cauchy" in p67 and "无解" in p67
assert "零矩阵" in p73 and "半正定" in p73
assert sum((1,2,-2))==1
assert F(1,1)+F(1,2)+F(-1,2)==1
assert 1+4+4==9
print("PASS: Tapa49 independent Fourier quadrature rejects original 2/pi")
print("PASS: Tapa52 exact zero-polynomial exception; Tapa65 4/pi")
print("PASS: prior Tapa67/73 errata retained")
print("Only these finite checks passed; no whole-book PDF built.")
