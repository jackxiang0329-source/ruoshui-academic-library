"""第十七轮新增非计算题关键式抽检；不替代正文的充分必要性和证明。"""
import sympy as S
x,t=S.symbols('x t',real=True); u=S.symbols('u',positive=True); R=S.Rational
checks={}
def eq(key,a,b):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(a-b)); assert d==0,(key,d); checks[key]=True
Q=x*x+5*x-4
F=(x*x-1)*Q
eq('TK007-expansion',F,x**4+5*x**3-5*x*x-5*x+4)
eq('TK007-value',Q.subs(x,1),2)
eq('TK007-derivative',S.diff(Q,x).subs(x,-1),3)
y=x*x-x**3+x**4/2
eq('TK035-implicit',S.series(S.exp(y)+x*y-1-x*x,x,0,5).removeO(),0)
eq('TK035-fourth',S.diff(y,x,4).subs(x,0),12)
eq('TK043-positive',S.limit(x*(S.sqrt(x*x+4*x+7)-x-2),x,S.oo),R(3,2))
eq('TK043-negative',S.limit(x*(S.sqrt(x*x+4*x+7)+x+2),x,-S.oo),-R(3,2))
F=-(S.log(1+x)**2+2*S.log(1+x)+2)/(1+x)
eq('TK054',S.diff(F,x),S.log(1+x)**2/(1+x)**2)
eq('TK080-base',S.integrate(S.cos(x)**4,(x,0,S.pi/2)),3*S.pi/16)
eq('TK080-third',S.integrate(S.sin(x)**6*S.cos(x)**4,(x,0,S.pi/2)),3*S.pi/512)
y=S.cos(2*x)+x*S.sin(2*x)
eq('TK096-ode',S.diff(y,x,2)+4*y,4*S.cos(2*x));eq('TK096-ic',y.subs(x,0),1);eq('TK096-ic2',S.diff(y,x).subs(x,0),0)
eq('XZ006-log',S.limit((R(1,2)+S.log(1-t)/(2*t))/t,t,0),-R(1,4))
f=S.exp(2*t); d1=S.diff(f,t)/(1+2*t);d2=S.diff(d1,t)/(1+2*t)
eq('XZ024-third',(S.diff(d2,t)/(1+2*t)).subs(t,0),8)
eq('XZ049-sharp',(4*x*(x-1)).subs(x,R(1,2)),-1)
eq('XZ063',S.diff(-u/S.sqrt(u*u-1)-S.sqrt(u*u-1)/u,u),1/(u*u*(u*u-1)**R(3,2)))
g=4-6*x
eq('XZ072-mean',S.integrate(g,(x,0,1)),1);eq('XZ072-moment',S.integrate(x*g,(x,0,1)),0);eq('XZ072-norm',S.integrate(g*g,(x,0,1)),4)
y=x+2*S.exp(2*x)/(3-S.exp(2*x))
eq('XZ099-ode',S.diff(y,x),1+(y-x)**2+2*(y-x));eq('XZ099-ic',y.subs(x,0),1)
f=x*x+x**R(7,3)
eq('PD028-second',S.diff(f,x,2),2+R(28,9)*x**R(1,3))
f=20*x**3-30*x*x+12*x-1
for k in range(3):eq('PD081-moment'+str(k),S.integrate(x**k*f,(x,0,1)),0)
eq('PD081-factor',f,(2*x-1)*(10*x*x-10*x+1))
y=x*S.sin(2*x)/4
eq('PD092-resonance',S.diff(y,x,2)+4*y,S.cos(2*x))
eq('ZM007-increment',1/(u*(1-u))-1/u,1/(1-u))
for m in range(5):eq('ZM030-even'+str(m),S.diff(S.exp(-x*x),x,2*m).subs(x,0),(-1)**m*S.factorial(2*m)/S.factorial(m))
eq('ZM041-derivative',S.diff(x/(1+x*x)**R(1,3)-S.atan(x),x),(1+x*x/3-(1+x*x)**R(1,3))/(1+x*x)**R(4,3))
eq('ZM043-derivative',S.diff((1-x*x/3)*S.sin(x)-x*S.cos(x),x),x*(S.sin(x)-x*S.cos(x))/3)
eq('ZM045-sharp',S.limit((S.sqrt(1+x)-1-x/2+x*x/8)/x**3,x,0,dir='+'),R(1,16))
eq('ZM093-critical',S.diff(x*(1-x)**2,x),(1-x)*(1-3*x));eq('ZM093-ratio',3*(x*(1-x)**2).subs(x,R(1,3)),R(4,9))
print(f'第十七轮新增非计算题关键式：{len(checks)}/{len(checks)} 通过')
