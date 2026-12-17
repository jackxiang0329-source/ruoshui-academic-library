#!/usr/bin/env python3
"""TK003：局部系数与最大点符号核验，并对增长窗口作高精度有限检查。"""
import sympy as S
import mpmath as M

x=S.symbols("x", real=True)
assert S.series(-S.log(S.cos(x)),x,0,7).removeO()==x**2/2+x**4/12+x**6/45
assert S.simplify(S.diff(x**4*S.exp(-x*x/2)/12,x)-x**3*(4-x*x)*S.exp(-x*x/2)/12)==0
M.mp.dps=45
checks=2
def G(x):
    return M.exp(-x*x/2)
def H(x):
    return x**4*G(x)/12
def err(n,x):
    if abs(x)>=M.pi*n/2:
        return n*n*G(x)
    return n*n*G(x)*(-M.expm1(n*n*M.log(M.cos(x/n))+x*x/2))
C=H(M.mpf(2))
assert M.almosteq(C,4/(3*M.exp(2)))
checks+=1
for n in (8,16,32,64,128,256):
    m=M.findroot(lambda t:M.diff(lambda u:err(n,u),t),(M.mpf("1.85"),M.mpf("2.15")))
    assert abs(m-2)<4/M.mpf(n)**2 and abs(err(n,m)-C)<1/M.mpf(n)**2
    checks+=2
    for j in range(1001):
        t=M.mpf(j)/40
        v=err(n,t)
        assert 0<=v<=err(n,m)+M.mpf("1e-39")
        assert abs(v-H(t))<2/M.mpf(n)**2
        checks+=2
    for t in (M.pi*n/2,M.pi*n/2+1,2*n):
        assert abs(err(n,t)-H(t))<2/M.mpf(n)**2
        checks+=1
print(f"TK003：{checks} 项符号与高精度有限检查通过")
