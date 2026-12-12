#!/usr/bin/env python3
"""第二十一轮关键恒等式及有限实例核验，不替代全称命题的证明。"""
import sympy as S
x,t,u,v,b,c,k,n,p,h,R,m,M,a = S.symbols('x t u v b c k n p h R m M a', positive=True)
z,y,w = S.symbols('z y w',real=True)
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    r=S.simplify(S.trigsimp(lhs-rhs))
    assert r==0,(key,r)
    checks[key]=True
# 填空题：有理化、极限、原函数。
eq('TK009-rationalization',(S.sqrt(k+1)-S.sqrt(k))**2,1/(S.sqrt(k+1)+S.sqrt(k))**2)
eq('TK009-scale',S.limit(k/(S.sqrt(k+1)+S.sqrt(k))**2,k,S.oo),S.Rational(1,4))
eq('TK015-phase',S.cos((2*n+1)*S.pi).subs(n,S.Symbol('j',integer=True)),-1)
eq('TK061-substitution',S.diff(z/S.sqrt(z*z+2),z),2/(z*z+2)**S.Rational(3,2))
eq('TK061-primitive',S.diff(S.atan(z/S.sqrt(z*z+2)),z),1/((1+z*z)*S.sqrt(z*z+2)))
# 选择题：对称约束、折叠、截距不变量与公切线消元。
f=2*z+z*(1-z)*(z-S.Rational(1,2))
eq('XZ031-reflection',f+f.subs(z,1-z),2)
eq('XZ031-midvalue',(f*f.subs(z,1-z)).subs(z,S.Rational(1,2)),1)
eq('XZ031-midderivative',S.diff(f*f.subs(z,1-z),z).subs(z,S.Rational(1,2)),0)
eq('XZ032-fold-right',S.limit(3*S.Abs(z)/z,z,0,dir='+'),3)
eq('XZ032-fold-left',S.limit(3*S.Abs(z)/z,z,0,dir='-'),-3)
eq('XZ045-tangent',(2/t-z/t**2).subs(z,t),1/t)
eq('XZ045-area',S.Rational(1,2)*2*t*2/t,2)
eq('XZ045-perimeter-variable',t**2+1/t**2,(t+1/t)**2-2)
eq('XZ052-elimination',4*a**6+3*a**4-7,(a*a-1)*(4*a**4+7*a*a+7))
for aa in (-1,1):
    bb=-2*aa**3
    eq('XZ052-slope-'+str(aa),4*aa**3,-2*bb)
    eq('XZ052-intercept-'+str(aa),-3*aa**4,bb**2-7)
# 判断题：积分分部与振荡反例的精确表达式。
eq('PD004-parts',S.diff(-S.cos(u)/u**2,u),S.sin(u)/u**2+2*S.cos(u)/u**3)
eq('PD004-tail-bound',2*S.integrate(u**(-3),(u,1/x,S.oo)),x*x)
eq('PD017-logscale',S.limit(S.log(2*n+2)/S.log(n+2),n,S.oo),1)
# 证明题：最优性、反例与变分支持式的有限/符号检查。
eq('ZM003-power-example',S.limit(n**3*(1/n**2-1/(n+1)**2),n,S.oo),2)
for j in (1,2,3,4):
    eq('ZM026-iteration-'+str(j),sum(S.binomial(j,i)/2**i/3**(j-i) for i in range(j+1)),S.Rational(5,6)**j)
eq('ZM031-orbit',z+(n+1)*c+z+(n-1)*c,2*(z+n*c))
eq('ZM046-derivative',S.diff((1+x)**p-1-p*x,x),p*((1+x)**(p-1)-1))
eq('ZM046-boundary',(1+x)**2-1-2*x,x*x)
eq('ZM064-second',S.diff(x*S.log(x)-x+1,x,2),1/x)
eq('ZM064-sharp',S.limit((x*S.log(x)-x+1)/(x-1)**2,x,1),S.Rational(1,2))
eq('ZM082-pointwise', (M+m-x-m*M/x)*x,(M-x)*(x-m))
eq('ZM082-sharp',(M+m)/2*(1/M+1/m)/2,(M+m)**2/(4*M*m))
eq('ZM088-spike-area',S.integrate(1-u/t,(u,0,t))*2,t)
eq('ZM090-left',S.limit((1-(1-h)**p)/h,h,0,dir='+'),p)
eq('ZM090-right',S.limit(((1+h)**p-1)/h,h,0,dir='+'),p)
eq('ZM094-derivative',S.diff(S.sqrt(R*R-z*z),z),-z/S.sqrt(R*R-z*z))
eq('ZM094-support-squared',(z*z+y*y)*(1+w*w)-(-z*w+y)**2,(y*w+z)**2)
# 用约束 y^2=R^2-z^2 检查达到等号时的表达式。
eq('ZM094-support-equality',-z*(-z/S.sqrt(R**2-z*z))+S.sqrt(R**2-z*z),R**2/S.sqrt(R**2-z*z))
eq('ZM095-step-moment',M*S.integrate(x,(x,0,a)),M*a*a/2)
eq('ZM095-transition-area',S.integrate(M*(a+h-x)/(2*h),(x,a-h,a+h)),M*h)
u1,v1=S.Function('u')(z),S.Function('v')(z)
eq('ZM096-ratio',S.diff(v1/u1,z),(u1*S.diff(v1,z)-S.diff(u1,z)*v1)/u1**2)
# 第二批重复考点替换：幂对数拼接、固定跨度最大值、带矩约束反例。
q=S.Symbol('q',real=True)
f=x**p*(-S.log(x))**q
# 在 0<x<e^{-1} 令 T=-log(x)>1，按链式法则独立构造导数。
T=S.Symbol('T',positive=True)
P=p*T**q-q*T**(q-1)
eq('TK029-first-example',S.diff((x**3)*(-S.log(x))**2,x),x**2*(3*S.log(x)**2+2*S.log(x)))
eq('TK029-second-polynomial',(p-1)*P-S.diff(P,T),p*(p-1)*T**q-q*(2*p-1)*T**(q-1)+q*(q-1)*T**(q-2))
eq('XZ036-derivative',S.diff(S.atan(z+h)-S.atan(z),z),-h*(2*z+h)/((1+(z+h)**2)*(1+z*z)))
eq('XZ036-midpoint',(S.atan(z+h)-S.atan(z)).subs(z,-h/2),2*S.atan(h/2))
F=x*(1-x)**2; g=x*(1-x)
eq('PD074-parts',S.integrate(g*S.diff(F,x),(x,0,1)),-S.Rational(1,60))
eq('PD074-weight',S.integrate(S.diff(g,x)*F,(x,0,1)),S.Rational(1,60))
for N in (1,3,8):
    P=x**N-S.Rational(1,N+1); Q=S.sqrt(2*N+1)*S.Rational(N+1,N)*P
    eq('PD081-mean-'+str(N),S.integrate(Q,(x,0,1)),0)
    eq('PD081-square-'+str(N),S.integrate(Q**2,(x,0,1)),1)
    eq('PD081-value-'+str(N),Q.subs(x,1),S.sqrt(2*N+1))
print(f'第二十一轮关键式抽检：{sum(checks.values())}/{len(checks)} 通过')
