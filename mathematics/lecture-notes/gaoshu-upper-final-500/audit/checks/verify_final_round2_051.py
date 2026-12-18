#!/usr/bin/env python3
"""第51批：格点换边的有理数精确检查及反常积分端层交叉积分。"""
from fractions import Fraction as F
import mpmath as mp
import sympy as sp

lam=sp.symbols('lam')
for n in (17,37,59,101,200):
    for a in (F(-7), F(-1), -F(1,16), -F(1,32), F(0), F(1,3), F(8)):
        def v(k):
            x=F(k,n)-F(1,2)
            return x**4*(F(3,2)+x)+a*x/n**4
        vals=[v(k) for k in range(n+1)]
        L=min(vals)
        pos=[k for k,x in enumerate(vals) if x==L]
        if n%2==0:
            assert pos==[n//2] and L==0
        else:
            w=1+16*a
            assert n**5*(L-F(3,32*n**4))==-abs(w)/32
            assert pos==([n//2] if w>0 else [n//2+1] if w<0 else [n//2,n//2+1])

mp.mp.dps=58
def bose(k):
    return mp.quad(lambda u: u**k/mp.expm1(u),[0,1,4,16,mp.inf])
J1,J2 = bose(1), bose(2)
for j,z in enumerate((J1,J2),1):
    fermi=mp.quad(lambda u: u**j/(mp.exp(u)+1),[0,1,4,16,mp.inf])
    assert abs(fermi-(1-mp.mpf(2)**(-j))*z)<mp.mpf("1e-53")
old_scaled=None
for n in (1,2,3,5,10,25,100,500,2000):
    res=mp.quad(lambda t:t**(mp.mpf(1)/n)/(1+t),[0,.125,.5,1])
    err=res-mp.log(2)+J1/(2*n)-3*J2/(8*n*n)
    assert -mp.mpf(1)/n**3<err<0
    scaled=n**3*err
    if old_scaled is not None: assert old_scaled>scaled
    old_scaled=scaled
print('第51批通过：35个格点全枚举含平局、两项互补积分和9个严格余项交叉积分。')

