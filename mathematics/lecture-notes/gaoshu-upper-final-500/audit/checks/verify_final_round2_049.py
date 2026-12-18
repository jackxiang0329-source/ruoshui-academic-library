#!/usr/bin/env python3
"""第49批：独立符号运算和有限抽检；不以抽样代替全称证明。"""
from fractions import Fraction as F
from math import sqrt
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
x,u,d,s=sp.symbols("x u d s", real=True)
primitive=sp.exp(-x)*((x+1-s)**2+1)
assert sp.simplify(sp.diff(primitive,x)+sp.exp(-x)*(x-s)**2)==0
Q=((u-d)**2+1)/(u*u+1)
assert sp.factor(sp.diff(Q,u)-2*d*(u*(u-d)-1)/(1+u*u)**2)==0
for dd in map(mp.mpf,(".004",".2","1","4","15")):
    up=(dd+mp.sqrt(dd**2+4))/2
    um=-1/up
    def q(v):
        return ((v-dd)**2+1)/(v**2+1)
    for a in (um-1,um,(um+dd/2)/2,dd/2,(dd/2+up)/2,up,up+1):
        lo=1/up**2 if a<=up else q(a)
        hi=up**2 if a<=um else q(a) if a<=dd/2 else 1
        assert lo<=q(a)+mp.mpf("1e-57") and q(a)<=hi+mp.mpf("1e-57")
        for j in range(1,64):
            y=a+mp.mpf(j)/(64-j)
            assert lo-mp.mpf("1e-57")<q(y)<hi+mp.mpf("1e-57")

for pp in map(mp.mpf,("1.03","1.35","1.97","2","2.17","2.85","3","3.1","3.83","3.99")):
    D=4*(1-2**(1-pp))
    prev=D
    for j in range(1,60):
        v=mp.mpf(j)/60
        cur=2**(2-pp)*(2**pp-(1+v)**pp-(1-v)**pp)/(1-v*v)
        assert min(D,pp)-mp.mpf("1e-56")<=cur<=max(D,pp)+mp.mpf("1e-56")
        if pp in (2,3): assert abs(cur-D)<mp.mpf("1e-56")
        else: assert (cur-prev)*(pp-2)*(pp-3)>0
        prev=cur
    h=mp.mpf("1e-8")
    ratio=2**(2-pp)*(2**pp-(1+h)**pp-(1-h)**pp)/(1-h*h)
    assert abs((ratio-D)/h**2-(D-2**(2-pp)*pp*(pp-1)))<mp.mpf("1e-14")

for j in range(2,19):
    n=2**(j+1)-1
    step=lambda k:F(1,4**(k.bit_length()-1))
    assert step(n)-step(n+1)==F(3,4**(j+1))
    assert n*n*(step(n)-step(n+1))==3*(1-F(1,2**(j+1)))**2
    assert n*step(n)<F(2,2**j)
print("第49批通过：指数原函数及导数恒等式、2205组参数边界/采样、590组齐次锐界比较和17个精确台阶验证。")

