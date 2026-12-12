"""第十五轮关键式抽检；参数充分性、极限论证及反例仍以解析为准。"""
import sympy as S
x,t=S.symbols('x t',real=True);a,b=S.symbols('a b',positive=True);n=S.symbols('n',positive=True,integer=True);R=S.Rational; checks={}
def eq(key,l,r):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(l-r));assert d==0,(key,d)
    checks[key]=True
eq('TK005-lower',n*(n+1)/(2*(n*n+n)),R(1,2))
eq('TK005-upper-limit',S.limit((n+1)/(2*n),n,S.oo),R(1,2))
eq('TK010-domain-bound',S.sqrt(4),2)
eq('TK024-gprime',S.limit((S.log(1+x)/x-1)/x,x,0),-R(1,2))
eq('TK024-gsecond',S.limit(((x/(1+x)-S.log(1+x))/x**2+R(1,2))/x,x,0),R(2,3))
eq('TK024-fsecond',S.E*(R(1,4)+R(2,3)),11*S.E/12)
eq('TK039',S.limit((S.log(1+x)-S.sin(x)+x*x/2-x**3/2)/x**4,x,0),-R(1,4))
eq('TK071',S.integrate(S.log(1+x)**2,(x,0,1)),2*S.log(2)**2-4*S.log(2)+2)
y=(x*x+x)*S.exp(x)/2
eq('TK100-ode',S.diff(y,x,2)-2*S.diff(y,x)+y,S.exp(x))
eq('TK100-left',y.subs(x,0),0);eq('TK100-right',y.subs(x,1),S.E)
eq('XZ014-error',S.limit((x+S.log(1-x))/x**2,x,0),-R(1,2))
eq('XZ014-Riemann',S.integrate((1+t)**-2,(t,0,1)),R(1,2))
u=x-x*x+x**3
eq('XZ026-inverse',S.series(u+u*u+u**3,x,0,4).removeO(),x)
eq('XZ044-critical',S.diff(S.exp(x)/x,x).subs(x,1),0)
eq('XZ044-value',S.exp(1),S.E)
eq('XZ053',S.diff(x**4-2*a*x*x,x,2),12*x*x-4*a)
eq('XZ070',S.integrate(x*S.atan(x),(x,0,1)),S.pi/4-R(1,2))
y=1/(1-S.exp(-x)/2)
eq('XZ097-ode',S.diff(y,x),y-y*y);eq('XZ097-initial',y.subs(x,0),2)
eq('XZ097-singular',(1-S.exp(-x)/2).subs(x,-S.log(2)),0)
eq('PD006-left',S.diff(x+(R(1,2)-x)/2,x),R(1,2));eq('PD006-right',S.diff(x+(x-R(1,2))/2,x),R(3,2))
f=(x-R(1,2))**3-R(3,20)*(x-R(1,2))
eq('PD074-first',S.integrate(f,(x,0,1)),0);eq('PD074-second',S.integrate(x*f,(x,0,1)),0)
eq('PD074-root',f.subs(x,R(1,2)+S.sqrt(R(3,20))),0)
eq('ZM034',S.diff((x-a)*(x-b),x,2),2)
eq('ZM040-sharp',S.limit((S.exp(x)-1-x)/x**2,x,0,dir='+'),R(1,2))
eq('ZM072-kernel',S.integrate(S.integrate((x-t)**2,(t,0,1)),(x,0,1)),R(1,6))
eq('ZM072-sharp',S.integrate(x*x,(x,0,1))-S.integrate(x,(x,0,1))**2,R(1,12))
print(f'第十五轮新增非计算题关键式抽检：{len(checks)}/{len(checks)} 通过。')
