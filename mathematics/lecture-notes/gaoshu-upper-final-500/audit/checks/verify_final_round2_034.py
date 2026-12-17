#!/usr/bin/env python3
"""PD021：峰值方程、全部取等点和误差齐次尺度。"""
import sympy as S
import mpmath as mp
t,w,alpha,x,e=S.symbols("t w alpha x e",positive=True)
checks=0
def eq(a,b):
    global checks
    assert S.simplify(a-b)==0,(a,b)
    checks+=1
W=t/S.sqrt(1+t*t)
P=t**alpha*(1-W)
eq(S.diff(P,t), t**(alpha-1)*(1-W)*(alpha-W*(1+W)))
eq(S.diff(W,t),(1+t*t)**S.Rational(-3,2))
eq(S.diff(S.sqrt(x**6+e*e),x),3*x**5/S.sqrt(x**6+e*e))
mp.mp.dps=55
for m in (2,3,4,5,8,13):
    a=1-mp.mpf(1)/m
    z=(mp.sqrt(1+4*a)-1)/2
    tmax=z/mp.sqrt(1-z*z)
    C=m*tmax**a*(1-z)
    for eps in map(mp.mpf,("0.12","0.0005","1e-11")):
        y=(eps*tmax)**(mp.mpf(1)/m)
        assert 0<y<1
        F=lambda x:mp.sqrt(x**(2*m)+eps*eps)
        error=lambda x:abs(mp.diff(F,x)-mp.diff(lambda t:abs(t)**m,x))
        for sgn in (-1,1):
            assert abs(error(sgn*y)/eps**a-C)<mp.mpf("1e-38")
            checks+=1
        for ratio in ("0","0.2","0.7","0.98","1.02","1.2","1.5"):
            p=y*mp.mpf(ratio)
            if p<=1:
                assert error(p)<C*eps**a
                checks+=1
    assert (a==mp.mpf("0.5"))==(m==2)
    checks+=1
print(f"PD021：{checks} 项符号及高精度有限检查通过")
