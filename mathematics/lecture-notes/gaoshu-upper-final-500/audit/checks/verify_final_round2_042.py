#!/usr/bin/env python3
"""XZ025：精确分段核对积分与单侧差商。"""
from fractions import Fraction as Q
import sympy as S

x,t=S.symbols('x t', positive=True)
f=(x-t)*(x-t*t)
B=S.integrate(f,(t,0,1))
D=x*x/2-4*x**S.Rational(5,2)/3+x**3-x**4/6
assert S.expand(B-x*x+5*x/6-Q(1,4))==0
assert S.simplify(-2*S.integrate(f,(t,x,S.sqrt(x)))-D)==0
assert S.limit(S.diff(D,x)/x,x,0)==1
assert S.limit((D-x*x/2)/x**S.Rational(5,2),x,0)==-S.Rational(4,3)
checks=4
def quad(k,a,b):
    # 3/8 is exact for cubics; absolute signs are fixed on each interval.
    h=(b-a)/3
    def f(t):
        return abs((k-t)*(k-t*t))
    return (b-a)*(f(a)+3*f(a+h)+3*f(a+2*h)+f(b))/8
for j in range(1,701):
    r=Q(j,701)
    k=r*r
    pts=[0,k,r,1]
    exact=sum(quad(k,a,b) for a,b in zip(pts,pts[1:]))
    P=k*k-5*k/6+Q(1,4)
    assert exact==P+k*k/2-Q(4,3)*r**5+r**6-r**8/6
    assert quad(-k,0,Q(1))==k*k+5*k/6+Q(1,4)
    checks+=2
print(f"XZ025：{checks} 项独立符号与有理数有限检查通过")
