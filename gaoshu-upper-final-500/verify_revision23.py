#!/usr/bin/env python3
"""第二十三轮关键式与构造实例抽检；有限实例不能代替一般证明。"""
import sympy as S
x,t,h,a,b,c,M,k,L,u,v,e=S.symbols('x t h a b c M k L u v e', real=True)
checks={}
def eq(key,lhs,rhs):
    assert key not in checks,key
    d=S.simplify(lhs-rhs);assert d==0,(key,d)
    checks[key]=True
for n in range(1,9):
    eq('TK020-binomial-'+str(n),sum(S.binomial(n,j) for j in range(n+1)),2**n)
q=S.series((S.log(1+2*x)-S.log(1+x))/x,x,0,3).removeO()
eq('TK037-logquotient',q,1-S.Rational(3,2)*x+S.Rational(7,3)*x*x)
eq('TK037-inverse',S.series(1/q,x,0,3).removeO(),1+S.Rational(3,2)*x-x*x/12)
eq('XZ034-normal',-t+2*t*(b-t*t),t*(2*b-1-2*t*t))
w=M*(c+e-x)/(2*e)
eq('XZ078-ramp-area',S.integrate(w,(x,c-e,c+e)),M*e)
eq('XZ078-constant-area',M*(c-e)+M*e,M*c)
eq('XZ078-moment',S.integrate(M*x,(x,0,1/M)),1/(2*M))
r=(3-S.sqrt(5))/2;s=(3+S.sqrt(5))/2
eq('XZ081-rootsum',r+s,3);eq('XZ081-rootproduct',r*s,1);eq('XZ081-polynomialpart',3*(s-r)-(s*s-r*r)/2,3*S.sqrt(5)/2)
z=a/(1-a*x)
eq('XZ089-ode',S.diff(z,x),z*z);eq('XZ089-initial',z.subs(x,0),a)
eq('PD015-elimination',(a+b)-(b+c),a-c)
f=S.sin(x*x)/x**2
eq('PD055-first',S.diff(f,x),2*S.cos(x*x)/x-2*S.sin(x*x)/x**3)
eq('PD055-second',S.diff(f,x,2),-4*S.sin(x*x)-6*S.cos(x*x)/x**2+6*S.sin(x*x)/x**4)
w=S.sin(S.pi*x/L)
eq('ZM057-weight',S.diff(w,x,2)+w,(1-S.pi**2/L**2)*w)
for n in range(4):
    k=(S.Integer(n)+S.Rational(1,2))*S.pi
    f=S.sin(k*x)
    eq('ZM067-equation-'+str(n),S.diff(f,x,2)+k*k*f,0)
    eq('ZM067-endpoint-'+str(n),S.diff(f,x).subs(x,1),0)
    eq('ZM067-kernel-'+str(n),k*k*(S.integrate(t*S.sin(k*t),(t,0,x))+x*S.integrate(S.sin(k*t),(t,x,1))),f)
eq('ZM087-bump',S.integrate(2*(1-x/e)/e,(x,0,e)),1)
eq('ZM093-cube',(u+2)**2/u,u+4+4/u)
eq('ZM093-sharp',(u+4+4/u)-8,(u-2)**2/u)
print(f'第二十三轮关键式检查：{len(checks)}/{len(checks)} 通过')
