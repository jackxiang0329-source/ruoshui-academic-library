"""第十六轮关键式核验：只对可计算表达式作独立复核，逻辑证明由正文承担。"""
import sympy as S
x,u,v=S.symbols('x u v', real=True); t=S.symbols('t',positive=True); n=S.symbols('n',integer=True,positive=True); R=S.Rational
checks={}
def eq(key,a,b):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(a-b)); assert d==0,(key,d); checks[key]=True

eq('TK006',S.limit((S.exp(x)-S.exp(-x)-2*x)/x**3,x,0),R(1,3))
L=n*(n+1)/(2*n*n)-n*(n+1)*(2*n+1)/(12*n**4)
eq('TK011-log',S.limit(n*(L-R(1,2)),n,S.oo),R(1,3))
eq('TK013',S.limit((S.log((1+x)/(1-x))/x-2-2*x*x/3)/x**4,x,0),R(2,5))
y=-x+2*x*x-5*x**3/2
eq('TK022-implicit',S.series(x*S.exp(y)+y-x*x,x,0,4).removeO(),0)
m=S.symbols('m',integer=True,positive=True)
f=t**m*S.sin(1/t**2)
eq('TK029-second',S.diff(f,t,2),m*(m-1)*t**(m-2)*S.sin(1/t**2)-(4*m-6)*t**(m-4)*S.cos(1/t**2)-4*t**(m-6)*S.sin(1/t**2))
F=S.log(1+x)-2*x/(2+x); G=x**3/(1+x)**3
eq('TK036-ratio',S.diff(F,x)/S.diff(G,x),(1+x)**3/(3*(2+x)**2))
eq('TK036-sharp',S.limit(F/G,x,0,dir='+'),R(1,12))
F=S.log((x*x-S.sqrt(2)*x+1)/(x*x+S.sqrt(2)*x+1))/(4*S.sqrt(2))+(S.atan(S.sqrt(2)*x-1)+S.atan(S.sqrt(2)*x+1))/(2*S.sqrt(2))
eq('TK052-primitive',S.diff(F,x),x*x/(1+x**4))
z=(1-t)/(1+t)
eq('TK072-measure',S.diff(z,t)/(1+z*z),-1/(1+t*t))
eq('TK072-product',(1+z)*(1+t),2)
eq('TK082-volume',2*S.pi*S.integrate(t*(R(3,4)+t-t*t),(t,0,R(3,2))),45*S.pi/32)
y=(2-x/2)*S.exp(-x)
eq('TK095-ode',S.diff(y,x,2)-y,S.exp(-x));eq('TK095-ic',S.diff(y,x).subs(x,0),-R(5,2))
eq('XZ018',S.limit((S.tan(x)-S.sin(x)-x**3/2)/x**5,x,0),R(1,8))
eq('XZ019',S.series((1+x/4+x*x/24)/(1-x/4)-(S.exp(x)-1)/x,x,0,4).removeO(),0)
for k in [3,4,5,8,10]:
    eq('XZ021-'+str(k),S.diff(x*x*S.log(1+x),x,k).subs(x,0),(-1)**(k-3)*S.factorial(k)/(k-2))
z=x/2+x**3/96+x**5/1920
eq('XZ029-reversion',S.series(z+S.sin(z),x,0,6).removeO(),x)
eq('XZ029-fifth',S.diff(2*z-x,x,5).subs(x,0),R(1,8))
eq('XZ030',S.diff((1-x*x)**4,x,4).subs(x,0),144)
eq('XZ038-bound',S.integrate(x,(x,0,R(1,2)))+S.integrate(1-x,(x,R(1,2),1)),R(1,4))
b=S.symbols('b',real=True); F=t*S.log(t)-b*t
eq('XZ043-critical',S.diff(F,t).subs(t,S.exp(b-1)),0)
eq('XZ043-minimum',F.subs(t,S.exp(b-1)),-S.exp(b-1))
F=(x**4-1)*S.atan(x)/4-x**3/12+x/4
eq('XZ057-primitive',S.diff(F,x),x**3*S.atan(x))
F=S.log(1+t)-t/(1+t)
eq('XZ079-zero',S.limit(F/t**2,t,0,dir='+'),R(1,2))
eq('XZ079-infty',S.limit(F/S.log(t),t,S.oo),1)
a=S.symbols('a',positive=True); z=S.symbols('z',real=True); U=S.exp(x*x)*(1/a-S.Integral(S.exp(-z*z),(z,0,x)))
eq('XZ094-linear',S.diff(U,x)-2*x*U,-1);eq('XZ094-ic',U.subs(x,0).doit(),1/a)
eq('PD010-remainder',S.simplify(n*n*(1/n+n**(-R(3,2))-1/n)),S.sqrt(n))
eq('PD044-second',S.diff(x*x*(1-x)**2,x,2),12*x*x-12*x+2)
eq('PD063-shift',(x+2*S.pi-S.sin(x+2*S.pi))-(x-S.sin(x)),2*S.pi)
eq('PD098-resonance',S.integrate(S.cos(x)**2,(x,0,2*S.pi)),S.pi)
s=S.symbols('s',positive=True)
eq('ZM001-error',(t+s*s/t)/2-s,(t-s)**2/(2*t))
h=S.symbols('h',positive=True); f=x-(1-S.cos(2*S.pi*x/h))/(1-S.cos(2*S.pi/h))
eq('ZM019-step',f.subs(x,x+h)-f,h)
eq('ZM019-end',f.subs(x,1)-f.subs(x,0),0)
eq('ZM038-lower-sharp',S.limit((x-S.sin(x))/x**3,x,0),R(1,6))
eq('ZM038-upper-sharp',S.limit((S.sin(x)-x+x**3/6)/x**5,x,0),R(1,120))
f=S.Function('f')(x); alpha,beta=S.symbols('alpha beta',real=True)
eq('ZM047-weight',S.exp(beta*x)*S.diff(S.exp(-beta*x)*(S.diff(f,x)-alpha*f),x),S.diff(f,x,2)-(alpha+beta)*S.diff(f,x)+alpha*beta*f)
eq('ZM071-constant',S.integrate(x*(1-x)/2,(x,0,1)),R(1,12))
eq('ZM071-sharp',(R(1,2)-S.integrate(x*x,(x,0,1)))/2,R(1,12))
print(f'第十六轮新增非计算题关键式抽检：{len(checks)}/{len(checks)} 通过。')
