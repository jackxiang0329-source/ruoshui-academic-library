#!/usr/bin/env python3
"""Volume-I Tapas 260--296: original-source guards and independent math checks.

Tests actual focused mathematical identities, not all 37 book proofs.
All math uses Python standard library; run from the GitHub Actions build.
"""
from fractions import Fraction as F
from pathlib import Path
import math

ROOT=Path(__file__).resolve().parents[1]
P=(ROOT/"chapters/volume1-problems-260-278.tex").read_text("utf8")
A=(ROOT/"chapters/volume1-original-answers-258-276.tex").read_text("utf8")
A277=(ROOT/"chapters/volume1-original-answers-277-294.tex").read_text("utf8")
H=(ROOT/"chapters/volume1-original-hints-261-306.tex").read_text("utf8")

# Source guards distinguish printing errors from old OCR false positives.
assert "本轮新确认的原印积分归一化错误" in A  # 262 omitted a
assert "原书确实是" in P and r"f(x)=\frac x2" in P  # 275, not x^2
assert "中文OCR" in P and "质检误判" in P
assert "原书第(2)问的明确原印错误与修正" in P
assert r"f(1)=e^{-1}\ne1" in P
assert "原印第(2)问的严格反例" in A277
assert "原印 $k\pi x$ 并非数学错误" in H
assert "零" in H and "Fej" in H  # zero-average Fejer construction

def simpson(fn,a,b,n=2400):
    assert n%2==0
    step=(b-a)/n
    return step/3*(fn(a)+fn(b)+
       4*sum(fn(a+(2*i-1)*step) for i in range(1,n//2+1))+
       2*sum(fn(a+2*i*step) for i in range(1,n//2)))

# 262: exactly a=2,b=2 circle; check the general independent
# parameterizations for three ellipses by finite quadrature.
assert 4*(math.pi/2)==2*math.pi != 4*math.pi
for a,b in ((2.,2.),(3.,2.),(5.,1.)):
    e2=1-(b/a)**2
    perimeter=simpson(
        lambda t:math.hypot(a*math.sin(t),b*math.cos(t)),
        0,2*math.pi,n=4800)
    reduced=4*a*simpson(
        lambda t:math.sqrt(1-e2*math.sin(t)**2),
        0,math.pi/2,n=2400)
    assert abs(perimeter-reduced)<4e-9,(a,b,perimeter,reduced)

# 275: the original author's example f(x)=x/2 is strictly contractive
# relative to S={0}; the earlier translation incorrectly read it as x².
for x in (F(-7,3),F(-1),F(1,16),F(2),F(17)):
    assert abs(x/2)<abs(x)
    for k in range(10):
        assert (x/F(2**k))==x*F(1,2**k)

# 277: e^{-x^2} satisfies the functional equation but f(1)!=1.
for x in (-2.,-1.,-.25,0.,.5,1.,1.6):
    for y in (-1.5,-.1,0.,1.3):
        lhs=math.exp(-x*x)*math.exp(-y*y)
        rhs=math.exp(-(x*x+y*y))
        assert abs(lhs-rhs)<2e-14
assert math.exp(-1)!=1.

# 268: the enormous near-equality is not equality.
S,T,U=3987**12,4365**12,4472**12
assert S+T==63976656349698612616236230953154487896987106
assert U==63976656348486725806862358322168575784124416
assert S+T-U==1211886809373872630985912112862690

# 273: exact Bell-number binomial recurrence, n=0,..,7.
B=[1]
for n in range(8):
    B.append(sum(math.comb(n,k)*B[k] for k in range(n+1)))
assert B[:8]==[1,1,2,5,15,52,203,877]

# 285: zero-mean 2-periodic extension of g=1 on [0,1],
# proving that lack of a displayed constant term is not an obstacle
# for approximation on the original INTEGRATION interval.
ext=lambda t:1. if t<=1 else 1.-4*math.sin(math.pi*(t-1))**2
assert ext(0)==ext(1)==ext(2)==1.
assert abs(simpson(ext,0,1)+simpson(ext,1,2))<1e-10

# 292 and 293: independent classic inequality and secant witnesses.
f=lambda x:math.sin(math.pi*x)
fp=lambda x:math.pi*math.cos(math.pi*x)
assert simpson(lambda x:f(x)**2,0,1)<simpson(
    lambda x:fp(x)**2,0,1)
for t,s in ((0.,2*math.pi),(.1,1.),(.1,5.),(2.,5.)):
    dx=(math.cos(s)-math.cos(t))/(s-t)
    dy=(math.sin(s)-math.sin(t))/(s-t)
    assert dx*dx+dy*dy<1.

print("PASS 262 missing factor a; 275 OCR false accusation; 277 false f(1)=1")
print("PASS 268 integer values, 273 exact Bell recurrence, 285 Fourier extension")
print("PASS 292/293 finite math checks; CI source guards OK")
print("Scope: focused exact/finite checks, NOT full book proofs or XeLaTeX QA.")
