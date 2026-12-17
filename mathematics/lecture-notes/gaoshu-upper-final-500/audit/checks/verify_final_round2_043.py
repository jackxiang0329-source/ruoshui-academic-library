#!/usr/bin/env python3
"""XZ054：用与根距参数无关的单调分支二分法作高精度回归。"""
import sympy as S
import mpmath as M

u=S.symbols('u',positive=True)
q=(u/S.sinh(u))**2
logh=1+S.log(u/S.sinh(u))-u*S.coth(u)
assert S.series(q,u,0,5).removeO()==1-u*u/3+u**4/15
assert S.series(logh,u,0,5).removeO()==-u*u/2+u**4/36
M.mp.dps=52
f=lambda x:x*M.exp(-x)
mx=f(1)
def root(h,lo,hi,inc):
    assert (f(lo)<h<f(hi)) if inc else (f(hi)<h<f(lo))
    for _ in range(166):
        m=(lo+hi)/2
        if (f(m)<h)==inc:lo=m
        else:hi=m
    return (lo+hi)/2
def pair(h):
    hi=M.mpf(2)
    while f(hi)>=h:hi*=2
    return root(h,M.mpf(0),M.mpf(1),True),root(h,M.mpf(1),hi,False)
last=M.mpf(0)
checks=2
for j in range(1,101):
    h=mx*j/101
    a,b=pair(h)
    u=(b-a)/2
    assert a<1<b and abs(f(a)-h)<M.mpf("1e-47") and abs(f(b)-h)<M.mpf("1e-47")
    assert abs(a*b-(u/M.sinh(u))**2)<M.mpf("1e-46")
    assert last<a*b<1
    last=a*b
    checks+=3
for j in range(6,19):
    d=M.mpf(10)**(-j)
    a,b=pair(mx-d)
    assert abs((1-a*b)/d-2*M.e/3)<8*d
    if j<=14:
        v=(1-a*b-(2*M.e/3)*d)/(d*d)
        assert abs(v-19*M.e**2/135)<50*d
        checks+=1
    checks+=1
print(f"XZ054：{checks} 项独立二分与符号有限检查通过")
