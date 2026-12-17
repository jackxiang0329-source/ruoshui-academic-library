#!/usr/bin/env python3
"""XZ053：反正切差的主值、全局峰值、倒数取等和双端常数。"""
import mpmath as mp
import sympy as S
from itertools import product
x,k,t=S.symbols("x k t",positive=True)
checks=0
def eq(a,b):
    global checks
    assert S.simplify(a-b)==0,(a,b)
    checks+=1
u=1/x-x
K=k+1/k
eq((K-2)*x*(1-x*x)/((1-x*x)**2+2*K*x*x),(K-2)*u/(u*u+2*K))
eq(u.subs(x,1/x),-u)
eq(S.diff((K-2)*t/(t*t+2*K),t),(K-2)*(2*K-t*t)/(t*t+2*K)**2)
eq((K-2)/(k-1)**2,1/k)
mp.mp.dps=80
for a0 in ("1.00001","1.01","1.32","2","5","50","500"):
    a=mp.mpf(a0); K=a+1/a
    root=2/(mp.sqrt(2*K+4)+mp.sqrt(2*K))
    fun=lambda x:mp.atan(a*x)+mp.atan(x/a)-2*mp.atan(x)
    target=mp.atan((K-2)/(2*mp.sqrt(2*K)))
    for sign,z in ((1,root),(-1,1/root)):
        assert abs(fun(z)-sign*target)<mp.mpf("1e-70")
        assert abs(mp.diff(fun,z))<mp.mpf("1e-70")
        checks+=2
    for z in map(mp.mpf,("1e-5","0.02","0.2","0.7","1","1.9","4","15","1000")):
        D=fun(z)
        assert abs(D)<mp.pi/2 and abs(D)<=target
        assert abs(D+fun(1/z))<mp.mpf("1e-70")
        checks+=2
for e0 in ("1e-8","1e-12","1e-15"):
    e=mp.mpf(e0); a=1+e;K=a+1/a
    assert abs(mp.atan((K-2)/(2*mp.sqrt(2*K)))/e**2-mp.mpf(".25"))<e
    checks+=1
for a0 in ("1e8","1e12","1e16"):
    a=mp.mpf(a0);K=a+1/a
    Y=mp.atan((K-2)/(2*mp.sqrt(2*K)))
    assert abs(mp.sqrt(a)*(mp.pi/2-Y)-2*mp.sqrt(2))<20/a
    checks+=1
print(f"XZ053：{checks} 项符号及高精度有限检查通过")
