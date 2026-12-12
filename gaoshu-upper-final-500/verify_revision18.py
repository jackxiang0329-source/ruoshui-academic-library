#!/usr/bin/env python3
"""第十八轮符号检查；不代替正文的量词、构造、充分必要性和等号证明。"""
import sympy as S
x,t,u,v=S.symbols('x t u v',real=True); z=S.symbols('z',positive=True); n=S.symbols('n',integer=True,positive=True); R=S.Rational
checks={}
def eq(key,a,b):
    assert key not in checks,key
    d=S.simplify(S.trigsimp(a-b))
    assert d==0,(key,d)
    checks[key]=True
# Fill-in problems: independent derivative / exact algebra checks.
f=t
for k in range(4):f=S.diff(f,t)*t/(1+t)
eq('TK033-fourth',f.subs(t,1),-R(1,128))
eq('TK038-bound-derivative',S.diff(S.log(1+x)-2*x/(2+x),x),x*x/((1+x)*(2+x)**2))
eq('TK038-limit',S.limit((S.log(1+x)-x/(1+x/2))/x**2,x,0),0)
eq('TK044-tangent',S.diff((1-x)*S.exp(x),x),-x*S.exp(x))
for sign in (-1,1):
    q=sign*z; w=q+1/q; F=S.log((w-S.sqrt(2))/(w+S.sqrt(2)))/(2*S.sqrt(2))
    eq('TK060-primitive-'+str(sign),S.diff(F,z),(q*q-1)/(q**4+1)*sign)
    eq('TK060-origin-'+str(sign),S.limit(F/q,z,0,dir='+'),-1)
eq('TK060-endpoints-ratio',(2-S.sqrt(2))/(2+S.sqrt(2)),(1+S.sqrt(2))**(-2))
eq('TK063-primitive',S.diff(x+2*x**3/3-2*(1+x*x)**R(3,2)/3,x),(S.sqrt(1+x*x)+x)**(-2))
eq('TK065-primitive',S.diff(S.atan(S.sin(x)/x),x),(x*S.cos(x)-S.sin(x))/(x*x+S.sin(x)**2))
eq('TK048-integral',S.integrate((1-t)*S.exp(z*t),(t,0,1)),(S.exp(z)-1-z)/z**2)
eq('TK048-left',S.limit((S.exp(x)-1-x)/x**2,x,0),R(1,2))
eq('TK028-fraction',2/(1-2*x)-1/(1-x),1/((1-x)*(1-2*x)))
for k in range(4):eq('TK028-order'+str(k),S.diff(1/((1-x)*(1-2*x)),x,k).subs(x,0),S.factorial(k)*(2**(k+1)-1))
eq('TK053-primitive',S.diff(x*x/2+3*x**4/4,x)/(1+3*x*x),x)
eq('TK059-primitive',S.diff(3*z**R(1,3)-3*S.log(1+z**R(1,3)),z),1/(z**R(1,3)+z**R(2,3)))
eq('TK074-tail',S.limit(z*S.log(z)/(1+z),z,0,dir='+'),0)
eq('TK074-value',S.integrate(1/(1+x),(x,0,1)),S.log(2))
f=S.tanh(S.atan(x));eq('TK099-ode',S.diff(f,x),(1-f*f)/(1+x*x));eq('TK099-ic',f.subs(x,0),0)
eq('TK019-log-primitive',S.diff(z*S.log(z)-z,z),S.log(z))
# Objective questions.
eq('XZ055-fourth',S.limit((S.exp(x)-1-x-x*x/2-x**3/6)/x**4,x,0),R(1,24))
eq('XZ023-second',S.diff(z**z,z,2),z**z*((1+S.log(z))**2+1/z))
eq('XZ023-limit',S.limit(z*S.diff(z**z,z,2),z,0,dir='+'),1)
eq('XZ039-critical-derivative',S.diff(2-2/z-S.log(z),z),(2-z)/z**2)
F=S.sec(x)**3*S.tan(x)/4+3*S.sec(x)*S.tan(x)/8+3*S.log(S.sec(x)+S.tan(x))/8
eq('XZ061-primitive',S.diff(F,x),S.sec(x)**5)
eq('XZ038-derivative',S.diff(x**5-5*x**3+R(25,4)*x,x),5*x**4-15*x*x+R(25,4))
eq('XZ038-factor',x**5-5*x**3+R(25,4)*x,x*(x*x-R(5,2))**2)
eq('XZ005-increment',(z+1/z)**2-z*z,2+1/z**2)
eq('XZ004-expansion',S.limit((S.log(1+x)-S.log(1+2*x)+x)/x**2,x,0),R(3,2))
eq('XZ012-cancellation',S.limit((S.sin(x)-x*S.cos(x))/x**3,x,0),R(1,3))
eq('XZ056-primitive',S.diff(x*x/(2*(1+x)**2),x),x/(1+x)**3)
q=S.sqrt(x*x+4);eq('XZ057-primitive',S.diff(S.log(x+q)-x/(q+2),x),1/(q+2))
eq('XZ070-moment1',S.integrate(x**n*(1-x),(x,0,1)),1/((n+1)*(n+2)))
eq('XZ070-moment2',S.integrate(x**n*(1-x)**2,(x,0,1)),2/((n+1)*(n+2)*(n+3)))
eq('XZ070-main-limit',S.limit(-n*n/(2*(n+1)*(n+2)),n,S.oo),-R(1,2))
eq('XZ070-error-limit',S.limit(n*n/((n+1)*(n+2)*(n+3)),n,S.oo),0)
f=x**6*(2+S.sin(1/x));eq('PD044-first',S.diff(f,x),6*x**5*(2+S.sin(1/x))-x**4*S.cos(1/x))
eq('PD044-second-zero',S.limit(S.diff(f,x,2),x,0),0)
# Proofs: check only algebra / derivatives / exact extremizers.
f=S.Function('f')(x); k=S.pi/2; p=k*S.cot(k*x)
eq('ZM079-Riccati',S.diff(p,x)+p*p,-k*k)
eq('ZM079-extremizer',S.diff(S.sin(k*x),x)-p*S.sin(k*x),0)
eq('ZM079-sharp',S.integrate((S.diff(S.sin(k*x),x))**2,(x,0,1)),k*k*S.integrate(S.sin(k*x)**2,(x,0,1)))
eq('ZM075-sharp-limit-integral',S.integrate(R(1,2)-x,(x,0,R(1,2)))+S.integrate(x-R(1,2),(x,R(1,2),1)),R(1,4))
eq('ZM033-weight',S.diff(x*x*(1-x)**2,x,4),24)
eq('ZM039-second',S.diff(x/(S.exp(x)-1),x,2),S.exp(x)*((x-2)*S.exp(x)+x+2)/(S.exp(x)-1)**3)
eq('ZM039-auxiliary',S.diff((x-2)*S.exp(x)+x+2,x,2),x*S.exp(x))
A,B=S.symbols('A B',positive=True); h=S.sqrt(2*A/B)
eq('ZM053-optimal-step',A/h+B*h/2,S.sqrt(2*A*B))
M=S.symbols('M',positive=True); f0,d=S.symbols('f0 d',real=True)
eq('ZM056-completed-square',(f0+x*d+M*x*x/2).subs(x,-d/M),f0-d*d/(2*M))
eq('ZM056-equality',S.diff(M*x*x/2,x)**2,2*M*(M*x*x/2))
eq('ZM002-AGM',(A+B)/2-S.sqrt(A*B),(B-A)**2/(2*(S.sqrt(A)+S.sqrt(B))**2))
f=S.Function('f')(x);eq('ZM048-factor1',S.diff(S.exp(x)*(S.diff(f,x)-f),x),S.exp(x)*(S.diff(f,x,2)-f));eq('ZM048-factor2',S.diff(S.exp(-x)*f,x),S.exp(-x)*(S.diff(f,x)-f))
eq('ZM042-derivative',S.diff(S.log(S.cos(x))+x*x/2,x),x-S.tan(x))
eq('ZM059-error',S.diff(x-S.log(1+x),x),x/(1+x))
for k in range(1,5):
    c=S.symbols('c',nonzero=True); P=x**k+x+1; Q=sum((-1)**j*S.diff(P,x,j)/c**(j+1) for j in range(k+1));eq('ZM068-polynomial'+str(k),S.diff(Q,x)+c*Q,P)
print(f'第十八轮关键式抽检：{len(checks)}/{len(checks)} 通过；覆盖 {len({s.split("-")[0] for s in checks})} 个题号')
