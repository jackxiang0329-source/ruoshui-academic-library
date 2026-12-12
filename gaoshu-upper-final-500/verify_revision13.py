"""第十三轮新题的关键式抽检；逻辑证明及条件由正文论证负责。"""
import sympy as S
x=S.symbols('x',real=True); t=S.symbols('t',positive=True); a,b,c=S.symbols('a b c',real=True); n=S.symbols('n',positive=True,integer=True)
checks=[]
def eq(k,l,r):
    assert S.simplify(l-r)==0,(k,l,r)
    checks.append(k)
eq('TK002',S.limit((S.log(1+t)-(t+t/(1+t))/2)/t**3,t,0),-S.Rational(1,6))
eq('TK008-left',S.limit(((S.exp(2*x)-1)/x-2)/x,x,0),2)
eq('TK008-right',S.limit((S.log(1+2*x)/x+4*x-2)/x,x,0),2)
y=1+x/2+S.Rational(9,16)*x*x
eq('TK025',S.series(y+S.log(y)-x*x-x-1,x,0,3).removeO(),0)
f=x**3-3*t*x+2
eq('TK041-max',f.subs(x,-S.sqrt(t)),2+2*t**S.Rational(3,2))
eq('TK041-min',f.subs(x,S.sqrt(t)),2-2*t**S.Rational(3,2))
for sign in [-1,1]:
    u=1+sign*t;F=S.log(t)/2-S.log(1+u*u)/4-S.atan(u)/2
    eq('TK055-'+str(sign),S.diff(F,t),sign/((u-1)*(u*u+1)))
eq('TK068',S.integrate(t*t,(t,1,2)),S.Rational(7,3))
eq('TK083',S.pi*S.integrate((1-x*x)**2-(1-x)**2,(x,0,1)),S.pi/5)
y=S.log(t)/2-S.Rational(1,4)+1/(4*t*t)
eq('TK092-ode',S.diff(y,t)+2*y/t,S.log(t)/t);eq('TK092-ic',y.subs(t,1),0)
eq('XZ004-series',S.limit((t-S.log(1+t))/t**2,t,0),S.Rational(1,2))
eq('XZ004-telescope',S.limit(n*(1/(n+1)-1/(2*n+1)),n,S.oo),S.Rational(1,2))
eq('XZ016',S.limit((S.exp(S.log(S.cos(x))/x**2)-S.exp(-S.Rational(1,2)))/x**2,x,0),-S.exp(-S.Rational(1,2))/12)
m=S.symbols('m',positive=True,integer=True)
f=t**m*S.sin(1/t)
eq('XZ025-second',S.diff(f,t,2),m*(m-1)*t**(m-2)*S.sin(1/t)-(2*m-2)*t**(m-3)*S.cos(1/t)-t**(m-4)*S.sin(1/t))
eq('XZ040',S.diff(x**4-4*a*x**3+6*x*x,x,2),12*(x*x-2*a*x+1))
eq('XZ059',S.diff(S.log(t)-S.log(1+t*t)/2+1/(2*(1+t*t)),t),1/(t*(1+t*t)**2))
F=S.exp(x)*(x-1)**2-1
eq('XZ076-derivative',S.diff(F,x),S.exp(x)*(x*x-1));eq('XZ076-zero',F.subs(x,0),0)
eq('XZ085',2*S.pi*S.integrate((1-x)*(x-x*x),(x,0,1)),S.pi/6)
y=t/(1-S.log(t));eq('XZ095-ode',S.diff(y,t),y/t+(y/t)**2);eq('XZ095-ic',y.subs(t,1),1)
f=x*x*(1-x)**2
eq('PD043-endpoints',f.subs(x,0)+f.subs(x,1),0);eq('PD043-first',S.diff(f,x).subs(x,0)+S.diff(f,x).subs(x,1),0);eq('PD043-second',S.diff(f,x,2),2-12*x+12*x*x)
eq('PD065',((x+2*S.pi)+S.sin(x+2*S.pi))-(x+S.sin(x)),2*S.pi)
eq('PD085',2*S.pi*(S.integrate(-x,(x,-1,0))+S.integrate(x,(x,0,1))),2*S.pi)
y=x*S.sin(x)/2;eq('PD095-ode',S.diff(y,x,2)+y,S.cos(x));eq('PD095-shift',y.subs(x,x+2*S.pi)-y,S.pi*S.sin(x))
eq('ZM003-counterexample',(-1)**(n+1)-(-1)**n,-2*(-1)**n)
eq('ZM037-auxiliary',S.diff(a*x*(b-x)/2,x,2),-a)
eq('ZM067-converse',S.integrate(c*x*x,(x,0,t)),c*t**3/3)
eq('ZM079-inner',S.integrate((x-t)**2,(t,0,1)),x*x-x+S.Rational(1,3))
eq('ZM079-sharp',S.integrate((x-S.Rational(1,2))**2,(x,0,1)),S.Rational(1,12))
print(f'第十三轮新增关键式抽检：{len(checks)}/{len(checks)} 通过。')
