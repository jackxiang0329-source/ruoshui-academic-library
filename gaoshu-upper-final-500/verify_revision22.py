#!/usr/bin/env python3
"""第二十二轮关键恒等式、端点及有限实例核验，不代替全称证明。"""
import sympy as S
x,t,u,v,a,b,m,R,M=S.symbols('x t u v a b m R M', real=True)
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    r=S.simplify(S.trigsimp(lhs-rhs));assert r==0,(key,r)
    checks[key]=True
# 二阶接触圆、面积约束
r=S.sqrt(10)*5/3
for key,expr in [('point',(1+4)**2+(1-S.Rational(8,3))**2-r*r),('slope',5+(1-S.Rational(8,3))*3),('second',1+9+(1-S.Rational(8,3))*6)]:eq('TK030-'+key,expr,0)
s=(S.sqrt(7)-1)/2
eq('TK045-constraint',2*s+2*s*s,3);eq('TK045-area',s*s,2-S.sqrt(7)/2)
# 非单射代换的原函数：分别核对代换关系与外层导数。
w=x/(1+x*x)
eq('TK051-substitution',S.diff(w,x),(1-x*x)/(1+x*x)**2)
eq('TK051-square',(1+x*x)**2*(1-2*w*w),1+x**4)
F=S.log(x+S.sqrt(1+x*x));eq('TK058-logderivative',S.diff(F,x),1/S.sqrt(1+x*x))
eq('TK058-primitive',S.diff(x*F/S.sqrt(1+x*x)-S.log(1+x*x)/2,x),F/(1+x*x)**S.Rational(3,2))
for n in (1,2,3,4,5):
    eq('TK069-finite-'+str(n),S.integrate(S.expand((1-x)**n)*S.log(x),(x,0,1)),-S.harmonic(n+1)/(n+1))
c=4*S.log(4)/3
eq('TK081-intersection',c-1,S.log(4)+(c-4)/4)
eq('TK081-area',S.integrate(x-1-S.log(x),(x,1,c))+S.integrate(S.log(4)+(x-4)/4-S.log(x),(x,c,4)),S.Rational(3,2)-8*S.log(2)**2/3)
p=S.exp(x)/S.sqrt(2-S.exp(2*x));eq('TK089-ode',S.diff(p,x),p*(1+p*p));eq('TK089-ic',p.subs(x,0),1)
eq('TK089-primitive',S.diff(S.asin(S.exp(x)/S.sqrt(2))-S.pi/4,x),p)
eq('TK091-factor',x**4/4-x**3/2+x*x/4,x*x*(1-x)**2/4)
eq('TK091-ode',S.diff(x*x*(1-x)**2/4,x),x**3-3*x*x/2+x/2)
# 判断题中的精确反例、代数约束
for k in range(2,8):eq('PD018-jump-'+str(k),S.Integer(2)**k/S.Integer(2)**(k-1),2)
f,g,fp,gp=S.symbols('f g fp gp');w=f*gp-g*fp
eq('PD027-first',fp*(f*f+g*g)+g*w,f*(f*fp+g*gp));eq('PD027-second',gp*(f*f+g*g)-f*w,g*(f*fp+g*gp))
eq('PD070-factor',(x-1)**2*(x+2),x**3-3*x+2)
A=S.Function('A')(x); y=1/(a+A);eq('PD096-reciprocal',S.diff(y,x),-S.diff(A,x)*y*y)
# 证明题关键代数；有限实例不是全称命题证明。
for n in (2,3,5):
    seq=S.symbols('s:'+str(n+1));eq('ZM005-parts-'+str(n),sum(k*(seq[k]-seq[k-1]) for k in range(1,n+1)),n*seq[n]-sum(seq[:n]))
eq('ZM016-midpoint',(u*u+v*v)/2-((u+v)/2)**2,(u-v)**2/4)
eq('ZM016-chord',(1-t)*a*a+t*b*b-((1-t)*a+t*b)**2,t*(1-t)*(b-a)**2)
f=S.Function('f'); G=(f(x)-f(a))/(x-a);eq('ZM049-derivative',S.diff(G,x),(S.diff(f(x),x)-G)/(x-a))
A=S.exp(x*x)/(2*x);B=S.exp(x*x)/(4*x**3);C=3*S.exp(x*x)/(8*x**5)
eq('ZM069-first',S.diff(A,x),S.exp(x*x)*(1-1/(2*x*x)))
eq('ZM069-second',S.diff(B,x),S.exp(x*x)*(1/(2*x*x)-3/(4*x**4)))
eq('ZM069-third',S.diff(C,x),S.exp(x*x)*(3/(4*x**4)-15/(8*x**6)))
g=4-6*m+(12*m-6)*x
for key,expr,rhs in [('mass',g,1),('moment',x*g,m),('square',g*g,1+12*(m-S.Rational(1,2))**2)]:eq('ZM086-mid-'+key,S.integrate(expr,(x,0,1)),rhs)
g=2/(3*m)*(1-x/(3*m))
for key,expr,rhs in [('mass',g,1),('moment',x*g,m),('square',g*g,4/(9*m))]:eq('ZM086-left-'+key,S.integrate(expr,(x,0,3*m)),rhs)
eq('ZM086-interface', (1+12*(m-S.Rational(1,2))**2).subs(m,S.Rational(1,3)),(4/(9*m)).subs(m,S.Rational(1,3)))
eq('ZM092-volume',S.integrate(4*(R*R-x*x),(x,-R,R)),16*R**3/3)
print(f'第二十二轮关键式检查：{len(checks)}/{len(checks)} 通过')
