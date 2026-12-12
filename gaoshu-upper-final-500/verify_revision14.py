"""第十四轮关键式抽检。数学论证、参数范围及严格性仍以逐题解析为准。"""
import sympy as S
x=S.symbols('x',real=True);t=S.symbols('t',positive=True);a=S.symbols('a',real=True);n,k=S.symbols('n k',positive=True,integer=True);checks={}
def eq(key,l,r):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(l-r)); assert d==0,(key,d)
    checks[key]=True
R=S.Rational
eq('TK003',S.limit((S.exp(x)-1-x-x*x/2)/x**3,x,0),R(1,6))
eq('TK026',S.diff(x*(S.sqrt(1+4*x)-1)/2,x,3).subs(x,0),-6)
a0=S.E**2/(S.E**2-1);f=t*t*(S.log(t)-a0);x0=S.exp(a0-R(1,2))
eq('TK046-endpoints',f.subs(t,1),f.subs(t,S.E))
eq('TK046-critical',S.diff(f,t).subs(t,x0),0)
eq('TK046-value',f.subs(t,x0),-S.exp(2*a0-1)/2)
for sign in [-1,1]:
    u=sign*t; F=S.log(t)-S.log(1+u*u)/2+(1-u)/(2*(1+u*u))+S.atan(u)/2
    eq('TK062-'+str(sign),S.diff(F,t),sign*(u**3+1)/(u*(1+u*u)**2))
eq('TK067',S.diff(7*x**3/3-x,x),7*x*x-1)
eq('TK076-near',S.limit(1/S.sqrt(1+t),t,0),1)
eq('TK076-infty',S.limit((1-1/t)**(-a),t,S.oo),1)
eq('TK084',2*S.pi*S.integrate((2-x)*(x-x*x),(x,0,1)),S.pi/2)
y=1/(t*(2-t));eq('TK093-ode',S.diff(y,t)+y/t,t*y*y);eq('TK093-ic',y.subs(t,1),1)
eq('XZ009',S.limit((S.log(1+x)-x+x*x/2-x**3/3)/x**4,x,0),-R(1,4))
eq('XZ012',S.limit(t*t*(S.sqrt(t*t+2*t+2)-t-1-1/(2*t)),t,S.oo),-R(1,2))
eq('XZ028',S.diff((S.sqrt(4+12*x)-2)/6,x,2).subs(x,0),-R(3,4))
eq('XZ036-critical',S.diff(x*S.exp(-x),x).subs(x,1),0)
eq('XZ036-value',(x*S.exp(-x)).subs(x,1),1/S.E)
eq('XZ066',((x+2)**2-2*(x+1)**2+x*x),2)
eq('XZ088',S.pi*(S.integrate(x-x*x,(x,0,R(1,2)))+R(1,8)),5*S.pi/24)
y=t**3/5+4/(5*t*t);eq('XZ090-ode',S.diff(y,t)+2*y/t,t*t);eq('XZ090-ic',y.subs(t,1),1);eq('XZ090-value',y.subs(t,2),R(9,5))
eq('PD034-derivative',S.diff(x+x**3*S.sin(x**-2),x),1+3*x*x*S.sin(x**-2)-2*S.cos(x**-2))
eq('PD034-sequence',S.cos(2*n*S.pi)-S.cos((2*n+1)*S.pi),2)
eq('PD049-weight',S.integrate(1-x,(x,0,1)),R(1,2))
eq('PD050-derivative',S.diff(S.sin(t)/t,t,2),-S.sin(t)/t-2*S.cos(t)/t**2+2*S.sin(t)/t**3)
eq('PD062-example',((x+1)**2/2+S.sin(2*S.pi*(x+1)))-(x*x/2+S.sin(2*S.pi*x)),x+R(1,2))
p=S.symbols('p',positive=True);eq('PD078-antiderivative',S.diff(S.log(t)**(1-p)/(1-p),t),1/(t*S.log(t)**p))
eq('PD089-factor',S.expand(x*x-(2-x)**2),2*(x-(2-x)))
eq('PD097-counterexample',S.diff(x+a,x),1)
eq('ZM002-error',(t+2/t)/2-S.sqrt(2),(t-S.sqrt(2))**2/(2*t))
eq('ZM009-correction',2**(-n)-2**(1-n),-2**(-n))
eq('ZM036-sharp',S.integrate(x,(x,0,R(1,2)))+S.integrate(1-x,(x,R(1,2),1)),R(1,4))
eq('ZM070-example',S.integrate(x*x,(x,0,1))-S.integrate(x,(x,0,1))**2,R(1,12))
eq('ZM085-weight',S.integrate((R(1,2)-x)**2,(x,0,1)),R(1,12))
f=x*(1-x);eq('ZM085-equality',S.integrate(S.diff(f,x)**2,(x,0,1)),12*S.integrate(f,(x,0,1))**2)
L,A,d=S.symbols('L A d',positive=True);h=A/(L-d);eq('ZM091-area',h*(L-d),A);eq('ZM091-limit',S.limit(S.pi*h*h*(L-4*d/3),d,0),S.pi*A*A/L)
print(f'第十四轮新增非计算题关键式抽检：{len(checks)}/{len(checks)} 通过。')
