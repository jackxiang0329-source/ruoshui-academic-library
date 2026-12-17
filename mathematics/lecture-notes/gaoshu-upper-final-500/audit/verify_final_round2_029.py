#!/usr/bin/env python3
"""JS068：直接积分、双曲变量独立推导、临界尺度与跨临界一致近似。"""
import itertools
import mpmath as mp
import sympy as S
mp.mp.dps=90
checks=0
y,e=S.symbols("y e", positive=True)
def eq(a,b):
    global checks
    assert S.simplify((a-b).rewrite(S.exp))==0,(a,b)
    checks+=1
# An independent derivation uses x=eps sinh(y) and eps exp(-y).
eq((e*S.sinh(y)+e*S.exp(-y))**2,e**2*(1+S.sinh(y)**2))
eq(S.diff(e*S.sinh(y),y), e*S.cosh(y))
def H(u,d):
    return d if u==0 else -mp.expm1(-u*d)/u
def exact(eps,p):
    tau=eps/(1+mp.sqrt(1+eps**2))
    d=-mp.log(tau)
    return eps**(p+1)*(H(p-1,d)+H(p+1,d))/2
for e0,p0 in itertools.product(("0.8","0.12","0.01","0.00001"),("0.12","0.45","0.99","1","1.00001","1.5","3","7")):
    eps,p=map(mp.mpf,(e0,p0))
    quadrature=mp.quad(lambda x:(eps**2/(mp.sqrt(x*x+eps**2)+x))**p,[0,eps,1])
    assert abs(quadrature/exact(eps,p)-1)<mp.mpf("1e-70"), (e0,p0)
    checks+=1
eps=mp.exp(-240)
for p0 in ("0.2","0.45","0.8","1","1.2","1.6","4"):
    p=mp.mpf(p0)
    if p<1: ref=eps**(2*p)/(mp.power(2,p)*(1-p))
    elif p>1: ref=p*eps**(p+1)/(p*p-1)
    else: ref=eps**2*(240+mp.log(2)+mp.mpf("0.5"))/2
    assert abs(exact(eps,p)/ref-1)<mp.mpf("1e-18"),p0
    checks+=1
for L0,lam0 in itertools.product((30,75,140,260),("-2","-1.3","-0.01","-1e-16","0","1e-16","0.01","0.85","2")):
    L,lam=mp.mpf(L0),mp.mpf(lam0); eps=mp.exp(-L);p=1+lam/L
    # Integrate in y with the two exponential terms rather than using exact().
    u=mp.asinh(1/eps)
    val=mp.exp(-lam)*mp.quad(lambda y:mp.exp((1-p)*y)+mp.exp(-(1+p)*y),[0,u/4,u/2,u])
    a=mp.exp(-lam)*H(lam,mp.mpf(1))
    b=mp.exp(-2*lam)*mp.log(2)+mp.exp(-lam)/2
    assert abs(val-L*a-b)<mp.mpf(95)/L,(L0,lam0,val-L*a-b)
    checks+=1
print(f"JS068：{checks} 项符号及高精度有限检查通过")
