#!/usr/bin/env python3
"""第二十四轮关键式核验：符号计算与有限实例不代替一般证明。"""
import sympy as S
x,t,u,v,p,a,b,r,c,e,m,M = S.symbols('x t u v p a b r c e m M', real=True)
R=S.Rational
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    d=S.simplify(lhs-rhs)
    assert d==0,(key,d)
    checks[key]=True
eq('TK021-completing-square',2*x*t-t*t,x*x-(t-x)**2)
eq('TK021-lower-test',(2*x*t-t*t).subs(t,x),x*x)
eq('TK027-second',S.diff(S.log(1+S.exp(x)+S.exp(2*x)),x,2),(S.exp(x)+4*S.exp(2*x)+S.exp(3*x))/(1+S.exp(x)+S.exp(2*x))**2)
eq('TK027-reduction',(u+4*u*u+u**3)/(1+u+u*u)**2,(u+1/u+4)/(u+1/u+1)**2)
eq('TK027-max',((v+4)/(v+1)**2).subs(v,2),R(2,3))
eq('TK027-monotonicity',S.diff((v+4)/(v+1)**2,v),-(v+7)/(v+1)**3)
eq('TK050-limit-small-example',S.limit(((1+x)**R(1,2)-1)/S.sqrt(x),x,0,dir='+'),0)
eq('TK050-limit-large-example',S.limit(((1+x)**3-1)/x**3,x,S.oo),1)
for n in range(2,6):
    left=x**(n-1)/S.factorial(n-1);right=x**n/S.factorial(n)
    eq('XZ007-continuity-'+str(n),left.subs(x,n),right.subs(x,n))
    eq('XZ007-derivative-jump-'+str(n),(S.diff(right,x)-S.diff(left,x)).subs(x,n),S.Integer(n)**(n-1)/S.factorial(n))
eq('XZ062-primitive',S.diff(-(2*S.log(1+S.exp(x))+1)/(4*(1+S.exp(x))**2),x),S.exp(x)*S.log(1+S.exp(x))/(1+S.exp(x))**3)
eq('XZ069-zero-moment',S.integrate((3*t-2)*t,(t,0,1)),0)
eq('XZ069-constant-moment',S.integrate(3*t-2,(t,0,1)),-R(1,2))
y=S.sinh(x)
eq('XZ092-ode',S.diff(y,x,2)-y*S.diff(y,x)**2/(1+y*y),0)
eq('XZ092-ic',y.subs(x,0),0)
eq('XZ092-ic-derivative',S.diff(y,x).subs(x,0),1)
Y=S.Function('Y')(x)
eq('XZ092-first-integral',S.diff(S.diff(Y,x)/S.sqrt(1+Y**2),x),((1+Y**2)*S.diff(Y,x,2)-Y*S.diff(Y,x)**2)/(1+Y**2)**R(3,2))
eq('PD023-derivative',S.diff(S.log(u)/u,u),(1-S.log(u))/u**2)
k=S.symbols('k',integer=True,nonnegative=True)
eq('PD091-peak',S.sin(S.pi*(2*k+R(1,2))),1)
eq('PD091-gap-sign',S.sin(S.pi*(2*k+1+t)),-S.sin(S.pi*t))
f=x+2*x*x*S.sin(1/x)
eq('ZM021-zero-derivative',S.limit(f/x,x,0),1)
eq('ZM021-derivative',S.diff(f,x),1+4*x*S.sin(1/x)-2*S.cos(1/x))
Q=(x-u)*(x-v)
eq('ZM055-quadratic-mean',S.integrate(Q.subs(x,c+t),(t,-r,r))/(2*r),Q.subs(x,c)+r*r/3)
q=x*x-x+R(1,6)
eq('ZM076-zero-moment-0',S.integrate(q,(x,0,1)),0)
eq('ZM076-zero-moment-1',S.integrate(x*q,(x,0,1)),0)
eq('ZM076-norm',S.integrate(q*q,(x,0,1)),R(1,180))
eq('ZM076-extremizer-norm',S.integrate((6*S.sqrt(5)*q)**2,(x,0,1)),1)
eq('ZM076-extremizer-target',S.integrate(x*x*6*S.sqrt(5)*q,(x,0,1)),1/(6*S.sqrt(5)))
print(f'第二十四轮关键式检查：{len(checks)}/{len(checks)} 通过')
