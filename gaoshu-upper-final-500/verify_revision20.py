#!/usr/bin/env python3
"""第二十轮关键式检查；并非对构造及全称命题的形式化证明。"""
import sympy as S
x,z,h,t=S.symbols('x z h t',real=True)
u,v,e,L=S.symbols('u v e L',positive=True)
R=S.Rational
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    res=S.simplify(S.trigsimp(lhs-rhs))
    assert res==0,(key,res)
    checks[key]=True
# 填空题的精确式、临界值及原方程回代。
eq('TK032-ratio',(1+u/2-S.sqrt(1+u))/u**2,1/(2*(S.sqrt(1+u)+1)**2))
eq('TK032-sharp',S.limit(1/(2*(S.sqrt(1+u)+1)**2),u,0),R(1,8))
a=S.symbols('a',real=True)
eq('TK042-discriminant',S.discriminant(S.diff(x**4+a*x**3+x*x,x,2),x),36*a*a-96)
for n in (2,3,4):
    # 多角余弦改用切比雪夫多项式，独立检查有限频谱。
    eq('TK056-n'+str(n),S.prod(S.chebyshevt(2**k,z) for k in range(n)),S.Integer(2)**(1-n)*sum(S.chebyshevt(2*j-1,z) for j in range(1,2**(n-1)+1)))
eq('TK070-split',1/((1+u)*(1+u*u)),1/(2*(1+u))+(1-u)/(2*(1+u*u)))
eq('TK070-log-cancellation',S.limit((1+u)**2/(1+u*u),u,S.oo),1)
eq('TK070-value',S.limit(S.atan(u)/2,u,S.oo),S.pi/4)
W=(u+1)*S.exp(-u)-(u+L+1)*S.exp(-u-L)
eq('TK086-derivative',S.diff(W,u),S.exp(-u-L)*(L-u*(S.exp(L)-1)))
eq('TK086-critical',(L-u*(S.exp(L)-1)).subs(u,L/(S.exp(L)-1)),0)
y=x**3+2*x*x
eq('TK090-ode',x*S.diff(y,x)-2*y,x**3)
eq('TK090-initial',y.subs(x,1),3)
# 选择、判断题的代数或反例检查。
b=S.symbols('b',real=True)
f=x+a*x*x+b*x**3
eq('XZ027-composition',S.series(f.subs(x,f),x,0,4).removeO(),x+2*a*x*x+(2*b+2*a*a)*x**3)
eq('XZ027-coeff',6*b.subs(b,6),36)
eq('XZ048-critical',S.diff(u+v/u,u).subs(u,S.sqrt(v)),0)
eq('XZ048-minimum',(u+v/u).subs(u,S.sqrt(v)),2*S.sqrt(v))
f=S.sqrt(R(1,4)+e*e)-S.sqrt((x-R(1,2))**2+e*e)
eq('XZ051-left',f.subs(x,0),0)
eq('XZ051-right',f.subs(x,1),0)
eq('XZ051-limit',S.limit(f.subs(x,R(1,2)),e,0),R(1,2))
eq('PD072-total',S.integrate(1-2*x,(x,0,1)),0)
eq('PD072-partial',S.integrate(1-2*x,(x,0,t)),t*(1-t))
eq('PD073-weighted-example',S.integrate(x*S.sin(2*S.pi*(x+t)),(x,0,1)),-S.cos(2*S.pi*t)/(2*S.pi))
eq('PD076-transform',S.diff(S.sqrt(u),u)/(1+S.sqrt(u)),1/(2*S.sqrt(u)*(1+S.sqrt(u))))
# 证明题中可独立核验的关键恒等式与锐界。
f=S.Function('f')
eq('ZM013-affine',(a+b*x*x)+(a+b*(2*x-x*x)),2*(a+b*x))
eq('ZM023-cosh',S.cosh(x+z)+S.cosh(x-z),2*S.cosh(x)*S.cosh(z))
eq('ZM025-reciprocal',S.diff(1/f(x),x,2),(2*S.diff(f(x),x)**2-f(x)*S.diff(f(x),x,2))/f(x)**3)
y=u/(1-v*x)
eq('ZM025-sharp',y*S.diff(y,x,2),2*S.diff(y,x)**2)
eq('ZM044-derivative',S.diff(x*(2+S.cos(x))-3*S.sin(x),x),2-2*S.cos(x)-x*S.sin(x))
eq('ZM044-sharp',S.limit((1-S.sin(x)/x)/(1-S.cos(x)),x,0),R(1,3))
k=x**3*(2-3*x)/72
for j in range(3):eq('ZM058-midpoint-'+str(j),S.diff(k,x,j).subs(x,R(1,2)),S.diff(k.subs(x,1-x),x,j).subs(x,R(1,2)))
eq('ZM058-jump',S.diff(k.subs(x,1-x),x,3).subs(x,R(1,2))-S.diff(k,x,3).subs(x,R(1,2)),R(2,3))
eq('ZM058-fourth',S.diff(k,x,4),-1)
eq('ZM058-mass',2*S.integrate(k,(x,0,R(1,2))),R(1,2880))
eq('ZM058-sharp',R(1,6)*(4*R(1,2)**4+1)-S.integrate(x**4,(x,0,1)),R(1,120))
f=u/S.sqrt(u+e)
eq('ZM084-energy',4*S.diff(f,u)**2,1/(u+e)+2*e/(u+e)**2+e**2/(u+e)**3)
eq('ZM084-left-integral',S.integrate(1/(u+e),(u,0,1)),S.log(1+e)-S.log(e))
eq('ZM099-test',S.diff(S.sin(x-a),x,2),-S.sin(x-a))
print(f'第二十轮非计算题关键式抽检：{len(checks)}/{len(checks)} 通过。')
