#!/usr/bin/env python3
"""PD074: check exact weighted primitives and the two-scale expansion."""
import sympy as S
import mpmath as M
M.mp.dps=85
n=S.symbols('n', positive=True, integer=True)
c,u,e,A,B=S.symbols('c u e A B', real=True)
checks=0
def check(v):
    global checks
    assert v
    checks+=1
for k in range(2,17):
    L=S.integrate(u**(k-1)*(1+c-u),(u,0,c))
    R=S.integrate(u**(k-1)*(1+c+u),(u,0,1-c))
    check(S.factor(L-c**k*(1+c/S.Integer(k+1))/k)==0)
    check(S.factor(R-(1-c)**k*(2-(1-c)/S.Integer(k+1))/k)==0)
C=S.Rational(1,2)+A*e+B*e**2
rhs=S.log(2)+S.log(1-(1-C)*e/(2*(1+e)))-S.log(1+C*e/(1+e))
lhs=(S.log(1+2*(C-S.Rational(1,2)))-S.log(1-2*(C-S.Rational(1,2))))/e
delta=S.series(lhs-rhs,e,0,2).removeO().expand()
check(delta.coeff(e,0)==4*A-S.log(2))
check(delta.coeff(e,1)==4*B+S.Rational(3,4))
for k in (2,3,4,7,11,20,35,50,100,300,1000,3000,10000):
    def res(x):
        return k*M.log(x/(1-x))-M.log((2-(1-x)/(k+1))/(1+x/(k+1)))
    lo,hi=M.mpf("0.5"),M.mpf("0.75")
    check(res(lo)<0<res(hi))
    for _ in range(240):
        mid=(lo+hi)/2
        if res(mid)>0: hi=mid
        else: lo=mid
    root=(lo+hi)/2
    check(abs(res(root))<M.mpf("1e-65"))
    if k>=20:
        error=root-M.mpf("0.5")-M.log(2)/(4*k)+M.mpf(3)/(16*k*k)
        check(abs(error)*k**3<1)
print(f'第二十二批：{checks} 项符号和高精度有限检查通过。')

