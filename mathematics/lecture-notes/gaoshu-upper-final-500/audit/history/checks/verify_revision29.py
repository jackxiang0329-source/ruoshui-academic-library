"""第二十九轮关键式核验。符号恒等式及有限实例不代替一般证明。"""
import sympy as S
from math import log, isfinite
checks=[]
def eq(label,a,b):
    assert S.simplify(a-b)==0,(label,a,b)
    checks.append(label)
def ok(label,value):
    assert value,label
    checks.append(label)
x,t,b,m,a,r=S.symbols('x t b m a r',real=True)
u=S.symbols('u',positive=True)
R=S.Rational
s=1/(2*S.sqrt(3));p=(R(1,4)-t*t)*t
eq('TK040驻点',S.diff(p,t).subs(t,s),0)
eq('TK040锐值',p.subs(t,s),1/(12*S.sqrt(3)))
eq('TK040对称下界',((R(1,4)-t*t)*(t+b)).subs(t,s)-(p.subs(t,s)+b/6),0)
eq('XZ013包络余量',R(1,2)-u/(1+u*u),(u-1)**2/(2*(1+u*u)))
eq('XZ013最优点',S.diff(t/(1+t*t),t).subs(t,1),0)
eq('XZ037立方系数',S.limit((t-S.sin(t))/t**3,t,0),R(1,6))
eq('XZ068反演导数',S.expand_log(S.log(1+u)-S.log(1+1/u),force=True).simplify(),S.log(u))
eq('XZ071两次求导',S.diff(S.pi/S.sqrt(a*a-b*b),a,2)/2,S.pi*(2*a*a+b*b)/(2*(a*a-b*b)**R(5,2)))
eq('XZ086三次支撑',t**3-3*m*m*t+2*m**3,(t-m)**2*(t+2*m))
eq('XZ086线性升段面积',S.integrate(a*x/u,(x,0,u)),a*u/2)
eq('XZ086线性升段功',S.integrate((a*x/u)**3,(x,0,u)),a**3*u/4)
eq('XZ087左右切线相交',(2*a*x-a*a-2*b*x+b*b).subs(x,(a+b)/2),0)
eq('XZ087面积',S.integrate((x-a)**2,(x,a,(a+b)/2))+S.integrate((x-b)**2,(x,(a+b)/2,b)),(b-a)**3/12)
y=(1-S.cos(u*x))/u**2+b*S.sin(u*x)
eq('XZ093正参数方程',S.diff(y,x,2)+u*u*y,1)
eq('XZ093正参数左端',y.subs(x,0),0)
y=(-1+S.cosh(u*x))/u**2+b*S.sinh(u*x)
eq('XZ093负参数方程',S.diff(y,x,2)-u*u*y,1)
eq('XZ093负参数左端',y.subs(x,0),0)
y=x*(x-S.pi)/2
eq('XZ093零参数方程',S.diff(y,x,2),1)
eq('XZ093零参数端点',y.subs(x,S.pi),0)
eq('PD045中点差',((u*u-u)+((-u)**2-u))/2,u*u-u)
eq('PD047割线斜率导数',S.diff(1-S.exp(-x),x),S.exp(-x))
eq('PD047二阶导数',S.diff(x*(1-S.exp(-x)),x,2),(2-x)*S.exp(-x))
eq('ZM007递推增量',1/(u*(1-u))-1/u,1/(1-u))
eq('ZM007倒数形式',1/(1-1/u),1+1/(u-1))
for a0 in (0.1,0.5,0.9):
    B=1/a0; prev=None
    for n in range(1,20001):
        if n==10000: prev=B-n-log(n)
        B+=1+1/(B-1)
    C=B-20001-log(20001)
    ok('ZM007有限数值实例'+str(a0),isfinite(C) and abs(C-prev)<0.01)
# ZM015 一种非线性递减对合的双向拼接例证，不替代单射和刚性证明。
phi=1-x/2
inv=2*(1-x)
eq('ZM015对合左段',inv.subs(x,phi),x)
eq('ZM015对合右段',phi.subs(x,inv),x)
print(f'第二十九轮关键式及有限实例：{len(checks)}/{len(checks)} 通过。')
