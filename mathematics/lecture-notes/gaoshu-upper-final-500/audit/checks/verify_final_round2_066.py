
#!/usr/bin/env python3
"""第66批：关键等式、端点、保量和解释链的独立复核。"""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import mpmath as m
import sympy as s
root=Path(__file__).resolve().parents[2]
x,p,t,a,z=s.symbols("x p t a z",positive=True)
# TK002 finite telescoping bound, TK004 finite polynomial, TK026 coefficient cancellation.
assert s.diff(x**(-s.Rational(7,2)),x)==-s.Rational(7,2)*x**(-s.Rational(9,2))
J=20;r=s.symbols("r")
finite=(1-r**(J+1))/(1-r)
assert s.cancel(r*s.diff(r*s.diff(finite,r),r)-sum(k*k*r**k for k in range(J+1)))==0
for mm in range(2,14):
    for d in range(1,30):
        assert comb(mm*d-1,d)==(mm-1)*comb(mm*d-1,d-1)
# XZ045 tangent-area log derivative and exact finite max.
A=(1+(p+1)*t)**2/(2*p*(1+t)**(p+1))
assert s.simplify(s.diff(s.log(A),t)-(p+1)*(1+(1-p)*t)/((1+(p+1)*t)*(1+t)))==0
for p0 in (2,3,4,5):
    assert s.simplify(A.subs({p:p0,t:s.Rational(1,p0-1)})-2*s.Rational(p0)**(-p0)*(p0-1)**(p0-1))==0
# JS037 reciprocal inflections and gap.
F=s.log(1+x)-a*s.atan(x)
u=x+1/x
assert s.cancel(s.diff(F,x,2)-2*x/(1+x*x)**2*(a-u*u/(2*(u+2))))==0
U=a+s.sqrt(a*a+4*a)
assert s.diff(U*U-4,a).subs(a,s.Rational(1,2))==s.Rational(32,3)
for xx in [Q(k,128) for k in range(128,137)]:
    bb=max(Q(1,8)-4*abs(xx-Q(33,32)),0)
    assert 0<=bb<=Q(1,8)
assert (2+Q(33,32)+Q(1,8))>(2+Q(17,16))
# JS063 original derivative and both endpoint constants.
G=2*s.atan(s.sqrt(x))-a*s.atan(s.sqrt(x)/2)-s.pi/2+a*s.atan(s.Rational(1,2))
assert s.simplify(s.diff(G,x)-(1/((x+1)*s.sqrt(x))-a/((x+4)*s.sqrt(x))))==0
assert s.expand(s.limit((-2*s.atan(z)+a*s.atan(2*z))/z,z,0)-(2*a-2))==0
assert s.expand(s.limit((2*s.atan(z)-a*s.atan(z/2))/z,z,0)-(2-a/2))==0
# JS080 area high-cut coefficients, JS084 four shifted triangle sections.
K=s.sqrt(2)/2
H=2*(s.sqrt(1-x*x)-K-x*(s.pi/4-s.asin(x)))
assert all(s.simplify(s.diff(H,x,i).subs(x,K)-v)==0 for i,v in enumerate([0,0,2*s.sqrt(2),4]))
assert s.simplify(s.integrate((1-a*x)**2,(x,0,1/a))-s.Rational(1,3)/a)==0
for aa in [Q(1,8),Q(1,2),Q(1),Q(3)]:
    for bb in [Q(1,9),Q(1,2),Q(3,2),Q(4)]:
        V=lambda aa,bb:(1-1/(1+aa)-1/(1+bb)+1/(1+aa+bb))/6
        ss=(aa+bb)/2
        assert (V(ss,ss)>=V(aa,bb)) and ((V(ss,ss)==V(aa,bb))==(aa==bb))
# JS093 phase transition formula and JS099 overshoot.
d=s.symbols("d")
assert s.limit((1-s.exp(-d))/d,d,0)==1
m.mp.dps=35
for ell in [m.mpf(-1),m.mpf(0),m.mpf(1)]:
    X=m.exp(120); lam=1+ell/120
    ans=X**(1-lam)/120*m.quad(lambda t:m.exp(lam*t)/(1+m.exp(t)),[-120,0,120])
    goal=(1-m.exp(-ell))/ell if ell else 1
    assert abs(ans-goal)<m.mpf('.02')
v=s.symbols("v",real=True)
yy=1+((v-1)*x-1)*s.exp(-x)
assert s.simplify(s.diff(yy,x,2)+2*s.diff(yy,x)+yy)==1
assert s.integrate(yy-1,(x,0,s.oo))==v-2
assert s.integrate(x*s.exp(-x),(x,0,s.oo))==1
# ZM010 first two difference coefficients; ZM012 exact finite doubling sum and witness.
L,M=s.symbols("L M",real=True)
b=lambda x:L/x+(L+M)/(2*x*x)
assert s.limit(x**3*(b(x)-b(x+1)-L/x**2),x,s.oo)==M
for i in range(-5,6):
    for j in range(-5,6):
        sgn=lambda t:(t>0)-(t<0)
        assert abs(sgn(i+j)-sgn(i)-sgn(j))<=1
for n in range(1,18):
    assert sum(Q(1,2**j) for j in range(1,n+1))==1-Q(1,2**n)
doc=(root/'audit'/'README.md').read_text()
assert '## 维护命令' in doc and '#维护命令' in (root/'README.md').read_text()
assert 'latex_seconds' in (root/'build_book.py').read_text()
print('第66批：13题关键式、临界值、有限系数和反例复核通过；维护入口与构建计时字段存在。')

