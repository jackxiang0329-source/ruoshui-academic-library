#!/usr/bin/env python3
"""第十九轮非计算题关键式验证；构造、量词和全局证明仍须人工审校。"""
import sympy as S
x,t=S.symbols('x t', positive=True)
z=S.symbols('z',real=True)
a,b=S.symbols('a b',positive=True)
n=S.symbols('n',positive=True,integer=True)
R=S.Rational
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(lhs-rhs))
    assert d==0,(key,d)
    checks[key]=True
# 对截断消元中的局部极限及误差进行独立核验。
eq('TK066-origin',S.limit((S.exp(-a*x)-S.exp(-b*x))/x,x,0,dir='+'),b-a)
eq('TK066-log',S.integrate(1/x,(x,a,b)),S.log(b/a))
eq('TK074-bound',S.integrate(1-t**(1/n),(t,0,1)),1/(n+1))
eq('TK074-log',S.integrate(1/(1+t),(t,0,1)),S.log(2))
# 选择题关键式。
F=z**2*(2+S.sin(2*S.pi*S.log(z)/S.log(2)))
eq('XZ020-phase',2*S.pi*S.log(2)/S.log(2),2*S.pi)
eq('XZ020-subseq-a',S.sin(S.pi/2),1)
eq('XZ020-subseq-b',S.sin(3*S.pi/2),-1)
H=4*z**3-4*z+a
for k,sgn in [('left',-1),('right',1)]:
    eq('XZ046-'+k,H.subs(z,sgn/S.sqrt(3)),a-sgn*8/(3*S.sqrt(3)))
eq('XZ046-diff',S.diff((z*z-1)**2+a*(z+1),z),H)
B=S.log(1+z*z)-2*z*z/(1+z*z)
eq('XZ050-derivative',S.diff(B,z),2*z*(z*z-1)/(1+z*z)**2)
eq('XZ050-min',B.subs(z,1),S.log(2)-1)
eq('XZ058-inversion',S.expand_log(S.log(1+x)-S.log(1+1/x),force=True),S.log(x))
f=S.Function('F')(z); E=S.exp(-z*z)
eq('XZ059-primitive',S.diff(3*f/4-(2*z**3+3*z)*E/4,z).subs(S.diff(f,z),E),z**4*E)
eq('XZ060-tangent',S.integrate(1/(z*z+z+1),(z,-S.oo,S.oo)),2*S.pi/S.sqrt(3))
for k in (0,1):eq('XZ080-constant-'+str(k),(k*x)**2,2*S.integrate(t*k,(t,0,x)))
# 判断题反例、积分与方程。
eq('PD005-log-ratio',S.limit(S.log(1+x*x)/S.log(1+x),x,0,dir='+'),0)
eq('PD059-convex',S.diff(-S.log(1+x),x,2),1/(1+x)**2)
eq('PD059-slope',S.limit(-S.log(1+x)/x,x,S.oo),0)
eq('PD075-positive',S.integrate(x*(1-7*x/5),(x,0,1)),R(1,30))
eq('PD075-negative',2*S.integrate(x*x*(1-7*x/5),(x,0,1)),-R(1,30))
eq('PD079-weight',S.diff(1/(1+x)**2,x),-2/(1+x)**3)
eq('PD083-volume-a',S.integrate(1,(x,0,1)),1)
eq('PD083-volume-b',S.integrate(4*x*x,(x,0,1)),R(4,3))
f=1+x*(1-x);g=1-x*(1-x)
eq('PD084-slope-square',S.diff(f,x)**2,S.diff(g,x)**2)
eq('PD084-area-difference',S.integrate(f-g,(x,0,1)),R(1,3))
y=-2*S.log(S.cos(z/S.sqrt(2)))
eq('PD093-ode',S.diff(y,z,2),S.exp(y))
eq('PD093-initial',y.subs(z,0),0)
eq('PD093-slope',S.diff(y,z).subs(z,0),0)
y=-S.cos(2*z)/3
eq('PD094-ode',S.diff(y,z,2)+y,S.cos(2*z))
eq('PD094-norm',S.integrate(y*y,(z,0,2*S.pi)),S.pi/9)
eq('PD094-cross-cos',S.integrate(y*S.cos(z),(z,0,2*S.pi)),0)
eq('PD094-cross-sin',S.integrate(y*S.sin(z),(z,0,2*S.pi)),0)
eq('PD099-factor',S.diff(S.exp(S.sin(z)),z),S.cos(z)*S.exp(S.sin(z)))
# 证明题：仅核对可计算部分。
eq('ZM004-counterexample-ratio',S.limit(n*(S.log(n+2)/S.log(n+1)-1),n,S.oo),0)
A,B=S.symbols('A B',real=True)
eq('ZM080-affine',S.integrate(A+B*t,(t,0,x)),x*(2*A+B*x)/2)
eq('ZM089-tail-antiderivative',S.diff(S.log(S.log(x)),x),1/(x*S.log(x)))
eq('ZM098-right',S.diff(x**3,x),3*(x**3)**R(2,3))
eq('ZM098-left',S.diff((-t)**3,t),-3*((t**3)**R(2,3)))
print(f'第十九轮非计算题关键式抽检：{len(checks)}/{len(checks)} 通过。')
