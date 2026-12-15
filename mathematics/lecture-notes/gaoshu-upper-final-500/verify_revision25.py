#!/usr/bin/env python3
"""第二十五轮关键式检查；有限实例和符号恒等式不代替一般证明。"""
import sympy as S
x,t,c,a,b,h,u,v,w,p,d,e,r,R,T=S.symbols('x t c a b h u v w p d e r R T',real=True)
A,B=S.symbols('A B',positive=True)
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    diff=S.simplify(lhs-rhs)
    assert diff==0,(key,diff)
    checks[key]=True
# TK023 logarithmic coordinate test family.
q=S.symbols('q',real=True)
eq('TK023-power',S.diff(x**q,x,2).subs(x,1),q*q-q)
# XZ003 uniform expansion coefficients, exact limit integral and finite tail formula.
# Substitution s=1/n in the exponential representation.
s=S.symbols('s',positive=True)
logH=S.log((1+S.exp(S.log(1-t*s*s)/s))/2)/s
eq('XZ003-local-exponent',S.limit(logH,s,0,dir='+'),-t/2)
eq('XZ003-limit-integral',S.integrate(S.exp(-t/2),(t,0,S.oo)),2)
eq('XZ003-tail-majorant',S.integrate(S.exp(-t/4),(t,A,S.oo)),4*S.exp(-A/4))
# XZ042 trigonometric normalization and monotone numerator.
eq('XZ042-transform',S.tan(t)/(1+S.tan(t)**2),S.sin(2*t)/2)
eq('XZ042-numerator',S.diff(u*S.cos(u)-S.sin(u),u),-u*S.sin(u))
# XZ054 tent area, smooth approximants and derivative bound squared.
eq('XZ054-tent-area',S.integrate(x,(x,0,S.Rational(1,2)))+S.integrate(1-x,(x,S.Rational(1,2),1)),S.Rational(1,4))
G=S.sqrt(S.Rational(1,4)+A*A)-S.sqrt((x-S.Rational(1,2))**2+A*A)
eq('XZ054-left',G.subs(x,0),0)
eq('XZ054-right',G.subs(x,1),0)
eq('XZ054-derivative-gap',1-S.diff(G,x)**2,A*A/((x-S.Rational(1,2))**2+A*A))
# XZ082 infinite volume and truncation.
eq('XZ082-volume',2*S.pi*S.integrate(x*(S.exp(-x)-S.exp(-2*x)),(x,0,S.oo)),3*S.pi/2)
eq('XZ082-finite-primitive',S.diff(-(1+A*x)*S.exp(-A*x)/A**2,x),x*S.exp(-A*x))
# XZ084 piecewise volume and stationary point.
V1=S.integrate(2*c*x-x*x,(x,0,c))+S.integrate(c*c,(x,c,2*c))+S.integrate((x-c)**2,(x,2*c,1))
V2=S.integrate(2*c*x-x*x,(x,0,c))+S.integrate(c*c,(x,c,1))
eq('XZ084-inner-first',V1,(4*c**3+(1-c)**3)/3)
eq('XZ084-inner-second',V2,c*c-c**3/3)
eq('XZ084-derivative',S.diff(V1,c),(3*c-1)*(c+1))
eq('XZ084-min',V1.subs(c,S.Rational(1,3)),S.Rational(4,27))
eq('XZ084-join',(V1-V2).subs(c,S.Rational(1,2)),0)
eq('XZ084-left-outer',S.integrate(x*x-2*c*x,(x,0,1)),S.Rational(1,3)-c)
eq('XZ084-right-outer',S.integrate(2*c*x-x*x,(x,0,1)),c-S.Rational(1,3))
# XZ096 positive and negative parameter branches.
for label,y,k in [('positive',A*S.tan(A*x),A*A),('negative',-A*S.tanh(A*x),-A*A)]:
    eq('XZ096-first-'+label,S.diff(y,x)-y*y,k)
    eq('XZ096-zero-'+label,y.subs(x,0),0)
    eq('XZ096-slope-'+label,S.diff(y,x).subs(x,0),k)
# PD011, PD031, PD064, PD088.
eq('PD011-discriminant',(u+v)**2-4*u*v,(u-v)**2)
X=S.symbols('X',positive=True)
eq('PD031-derivative',S.diff(X**2*S.sin(1/S.sqrt(X)),X),2*X*S.sin(1/S.sqrt(X))-S.sqrt(X)*S.cos(1/S.sqrt(X))/2)
n=S.symbols('n',integer=True,positive=True)
eq('PD031-divergent-sequence',(S.diff(X**2*S.sin(1/S.sqrt(X)),X)/X).subs(X,1/(2*S.pi*n)**2),-S.pi*n)
F=x/(1+x*x)
eq('PD064-even-derivative',S.diff(F,x),(1-x*x)/(1+x*x)**2)
eq('PD064-second-primitive',S.diff(S.log(1+x*x)/2,x),F)
eq('PD064-endpoint',S.limit(F,x,S.oo),0)
f=S.sin(2*S.pi*x)**2
eq('PD088-midpoint',f.subs(x,S.Rational(1,2)),0)
eq('PD088-midpoint-derivative',S.diff(f,x).subs(x,S.Rational(1,2)),0)
eq('PD088-square-invariance',S.diff(f,x)**2,S.diff(-f,x)**2)
# PD097 Euler examples, PD098 continuous forcing and negative mean.
for y in [(1+x)**2,1/(1+x)]: eq('PD097-ode-'+str(y),S.diff(y,x,2),2*y/(1+x)**2)
eq('PD097-q-integrable',S.integrate(2/(1+x)**2,(x,0,S.oo)),2)
eq('PD098-mean',S.integrate(1,(x,0,4))+S.integrate(1-11*(x-4),(x,4,5))+S.integrate(-10,(x,5,7))+S.integrate(-10+11*(x-7),(x,7,8)),-25)
eq('PD098-tangent-transform',S.diff(S.atan(x),x)*(1+x*x),1)
# ZM051 convex inverse root and geometric mean expansion.
P=S.Function('P',positive=True)(x)
eq('ZM051-convexity',S.diff(P**(-S.Rational(1,2)),x,2),(3*S.diff(P,x)**2-2*P*S.diff(P,x,2))/(4*P**S.Rational(5,2)))
eq('ZM051-affine-integral',S.integrate(1/((1-t)*A+t*B)**2,(t,0,1)),1/(A*B))
# ZM060 kernel and sharp examples.
eq('ZM060-kernel-integral',S.integrate(x*(1-x),(x,0,1)),S.Rational(1,6))
f=A*(x**3-x*x)/6
for name,expr in [('value-left',f.subs(x,0)),('value-right',f.subs(x,1)),('slope-left',S.diff(f,x).subs(x,0))]: eq('ZM060-'+name,expr,0)
eq('ZM060-sharp-third',S.diff(f,x,3),A)
eq('ZM060-sharp-slope',S.diff(f,x).subs(x,1),A/6)
# ZM081 smooth hinge convexity and example with equal total integrals.
phi=(x-t+S.sqrt((x-t)**2+A*A))/2
eq('ZM081-hinge-convexity',S.diff(phi,x,2),A*A/(2*((x-t)**2+A*A)**S.Rational(3,2)))
eq('ZM081-equal-total-example',S.integrate(x,(x,0,1)),S.integrate(2*x-S.Rational(1,2),(x,0,1)))
eq('ZM081-cumulative-example',S.integrate(x-(2*x-S.Rational(1,2)),(x,0,t)),t*(1-t)/2)
eq('ZM081-convex-square-example',S.integrate((2*x-S.Rational(1,2))**2-x*x,(x,0,1)),S.Rational(1,4))
print(f'第二十五轮关键式检查 {len(checks)}/{len(checks)} 通过。')
