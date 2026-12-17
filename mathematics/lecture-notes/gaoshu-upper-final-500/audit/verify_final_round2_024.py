#!/usr/bin/env python3
"""JS014: symbolic expansion and independent finite high-precision maximum checks."""
import sympy as S
import mpmath as M
M.mp.dps=85
x,h,a,b=S.symbols('x h a b',real=True)
K=0
def check(v):
    global K
    assert v
    K+=1
u=2+a*h+b*h*h
phi=(1+1/h)*S.log(1+x*h)-x
coeff=S.series(phi/h,h,0,3).removeO()
check(S.expand(coeff-(x-x*x/2+h*(-x*x/2+x**3/3)+h*h*(x**3/3-x**4/4)))==0)
local=S.expand(S.series(coeff.subs(x,u),h,0,3).removeO())
check(S.expand(local.coeff(h,1))==S.Rational(2,3)-a)
check(S.expand(local.coeff(h,2))==-a*a/2+2*a-b-S.Rational(4,3))
chosen={a:S.Rational(2,3),b:-S.Rational(2,9)}
check(S.simplify(local.subs(chosen))==0)
value=S.series(h*u*S.exp(-u),h,0,4).removeO().subs(chosen)
check(S.simplify(value-S.exp(-2)*(2*h-S.Rational(2,3)*h*h+S.Rational(2,9)*h**3))==0)
for n in (1,2,3,5,8,13,25,50,100,500,1000,10000):
    def phi_num(t):
        return (n+1)*M.log1p(t/n)-t
    def err(t):
        return M.exp(-n*M.log1p(t/n))-M.exp(-t)
    lo,hi=M.mpf(1),M.mpf(5)
    check(phi_num(lo)>0>phi_num(hi))
    for _ in range(245):
        mid=(lo+hi)/2
        if phi_num(mid)>0:lo=mid
        else:hi=mid
    t=(lo+hi)/2
    check(abs(phi_num(t))<M.mpf("1e-70"))
    check(abs(n*err(t)-t*M.exp(-t))<M.mpf("1e-66"))
    for k in range(1,15):
        check(err(t)>err(t*k/15))
        check(err(t)>err(t*(1+M.mpf(k)/15)))
    if n>=25:
        z=1/M.mpf(n)
        check(abs(t-2-2*z/3+2*z*z/9)*n**3<1)
        check(abs(err(t)-M.exp(-2)*(2*z-2*z*z/3+2*z**3/9))*n**4<1)
print(f"第二十四批：{K} 项符号与高精度有限检查通过。")

