#!/usr/bin/env python3
"""第50批：双逆支、有限乘积、整段反常积分比较的独立回归。"""
import mpmath as mp
import sympy as sp

p,t=sp.symbols('p t', positive=True)
x=p*p-2/p-3
assert sp.factor((p*p-8/p)-x*(1+3/(p+1)**2))==0
G=sp.Rational(2,3)*(t**3-1)-2*sp.log(t)
assert sp.simplify(sp.diff(G,t)-t*sp.diff(t*t+2/t-3,t))==0
assert sp.expand((1+t)**2*(1-2*t))==1-3*t*t-2*t**3
res=sp.series(sp.log((1+t)**2*(1-2*t))+3*t*t+2*t**3,t,0,6).removeO()
assert sp.expand(res).coeff(t,4)==-sp.Rational(9,2)

mp.mp.dps=65
def P(v):
    return 2*(v**3-1)/3-2*mp.log(v)

last=4/(3*mp.sqrt(3))
for eps in map(mp.mpf,('1e-12','1e-8','1e-5','.001','.01','.1','1','12','100','10000','1e7')):
    p=2+eps
    X=p*p-2/p-3
    d=mp.sqrt(p*p-8/p)
    a,b=(4/p)/(p+d),(p+d)/2
    for u in (a,b):
        assert abs(u*u+2/u-3-X)<mp.mpf('1e-48')
    ans=P(b)-P(a)
    assert 0<a<1<b and mp.mpf(2)/3<ans/X**mp.mpf("1.5")<last
    last=ans/X**mp.mpf("1.5")
    if eps==mp.mpf("1e7"):
        assert abs((ans-2*X**mp.mpf("1.5")/3)/mp.sqrt(X)-3)<mp.mpf("1e-5")

for c in map(mp.mpf,('.02','.25','.48')):
    for N in (40,200,1000):
        M=4*N
        def loss(k):
            a=c*mp.mpf(k)**(-mp.mpf(1)/3)
            z=3*a*a+2*a**3
            return -mp.log1p(-z)-z
        tail=mp.fsum(loss(k) for k in range(N+1,M+1))
        lead=mp.mpf(27)/2*c**4*(mp.mpf(N)**(-mp.mpf(1)/3)-mp.mpf(M)**(-mp.mpf(1)/3))
        assert tail>0 and abs(tail/lead-1)<mp.mpf('.26')
for r in (.75,1,2):
    for b in (-1.5,-1,-.75):
        r=mp.mpf(r);b=mp.mpf(b)
        w=lambda v: v**b*(1+v**(-1/r))**(-mp.mpf(".5"))/r
        for k in (3,10,50):
            l,h=k*mp.pi,(k+1)*mp.pi
            v=mp.quad(lambda u:w(u)*abs(mp.sin(u)),[l,h])
            cmp=mp.quad(lambda u:u**b,[l,h])
            assert 2**(-abs(b))*cmp*mp.sqrt(2)/(mp.pi*r)<v<2**abs(b)*cmp*2/(mp.pi*r)
print("第50批通过：4项精确恒等式、11组双逆支极限与全局锐界、9组有限乘积尾段、27组完整周期比较。")

