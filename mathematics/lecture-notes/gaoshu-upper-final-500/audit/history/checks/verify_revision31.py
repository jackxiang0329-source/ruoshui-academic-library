#!/usr/bin/env python3
"""第31轮关键恒等式和有限实例；不替代一般证明。"""
import sympy as S

def check_cases():
    x,t,u,a,b = S.symbols('x t u a b', real=True)
    R=S.Rational
    checks={}
    def eq(key,lhs,rhs):
        checks[key]=bool(S.simplify(lhs-rhs)==0)
    H=S.Integer(1)
    for n in range(1,9):
        H=S.expand(x*H-S.diff(H,x)/2)
        eq('ZM030-leading-'+str(n),H.coeff(x,n),1)
        eq('ZM030-parity-'+str(n),H.subs(x,-x),(-1)**n*H)
        if n>=2:
            eq('ZM030-coeff-'+str(n),H.coeff(x,n-2),-R(n*(n-1),4))
    for d in [R(1,8),R(1,4),R(1,3)]:
        M=2*(1-d)
        eq('ZM034-tent-'+str(d),M-(0+M*(1-2*d)/(1-d))/2,1)
    P=(x-a)*(x-b)*(x-u)
    eq('ZM035-difference',2*S.diff(P,x)**2-3*P*S.diff(P,x,2),sum((i-j)**2*(x-k)**2 for i,j,k in [(a,b,u),(a,u,b),(b,u,a)]))
    P=(x*x-1)**2*(x*x+1)
    eq('ZM035-converse',5*S.diff(P,x)**2-6*P*S.diff(P,x,2),4*(x*x-1)**2*(3*x**4+26*x*x+3))
    for n in range(2,7):
        eq('ZM035-sharp-'+str(n),(n-1)*S.diff(x**n,x)**2-n*x**n*S.diff(x**n,x,2),0)
    D=1-R(2,5)*x*x
    Q=x*(1-x*x/15)/D
    eq('ZM043-residual',S.cancel((1+Q*Q-S.diff(Q,x))*D**2),x**6/225)
    eq('ZM043-series',S.series(Q,x,0,6).removeO(),x+x**3/3+2*x**5/15)
    Qb=x*(1-(b-R(1,3))*x*x)/(1-b*x*x)
    eq('ZM043-family',S.series(Qb,x,0,6).removeO(),x+x**3/3+b*x**5/3)
    for n in range(1,7):
        eq('PD073-weight-'+str(n),S.integrate(n*x**(n-1),(x,0,1)),1)
    d=S.symbols('d',positive=True)
    eq('ZM070-ramp-mass',S.integrate((a+d-x)/(2*d),(x,a-d,a+d))+a-d,a)
    eq('ZM070-ramp-square',S.integrate(((a+d-x)/(2*d))**2,(x,a-d,a+d))+a-d,a-d/3)
    q=x*x-x+R(3,16)
    eq('JS064-roots-left',q.subs(x,R(1,4)),0)
    eq('JS064-roots-right',q.subs(x,R(3,4)),0)
    for n in (0,1):
        eq('JS064-dual-'+str(n),S.integrate(x**n,(x,0,1))-2*S.integrate(x**n,(x,R(1,4),R(3,4))),0)
    eq('JS064-min',S.integrate(q,(x,0,1))-2*S.integrate(q,(x,R(1,4),R(3,4))),R(1,16))
    return checks

if __name__=='__main__':
    result=check_cases()
    bad=[k for k,v in result.items() if not v]
    print(f'第三十一轮关键式：{sum(result.values())}/{len(result)} 通过')
    if bad: raise SystemExit(str(bad))
