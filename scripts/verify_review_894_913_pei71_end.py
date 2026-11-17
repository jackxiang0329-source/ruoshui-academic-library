#!/usr/bin/env python3
"""Exact identities and selected numerical checks, distinct from proof review."""
from pathlib import Path
import json,sys
import sympy as s
import mpmath as mp
checks=[]
def exact(name,value):
 value=s.simplify(value);assert value==0,(name,value)
 checks.append({'check':name,'method':'exact','residual':'0','status':'passed'})
def numeric(name,value,target):
 error=abs(value-target);assert error<mp.mpf('1e-27'),(name,error)
 checks.append({'check':name,'method':'numerical spot check, 45 decimal digits','absolute_error':mp.nstr(error,6),'status':'passed'})
x,y,u,v,t,r,th=s.symbols('x y u v t r th',real=True)
a=s.symbols('a',positive=True)
u,v=s.symbols('u v',positive=True)
exact('894 split integral',s.Rational(4,3)*(s.Rational(1,4)+s.integrate((2-x*x)**s.Rational(3,2),(x,0,1)))-s.pi/2-s.Rational(5,3))
exact('895 polynomial f check',s.integrate(s.integrate(y**2,(y,0,x)),(x,0,1))-s.integrate((1-x)*x*x,(x,0,1)))
exact('896 triangular integral',s.integrate(v*(s.E-1),(v,0,1))-(s.E-1)/2)
exact('897 both lobes',2*s.integrate((y-y**3)*s.exp(-y*y),(y,0,1))-s.exp(-1))
A,B,px,py=s.symbols('A B px py',real=True);J=s.Matrix([[A,B],[-B,A]]);grad=s.Matrix([px,py]);g=J.T*grad
exact('898 conformal energy identity',g.dot(g)-(A*A+B*B)*grad.dot(grad))
# A two-sheet cover is locally regular but has twice the target energy.
exact('898 multiplicity counterexample',s.integrate(s.exp(2*u),(u,0,1))*4*s.pi-2*s.pi*(s.E**2-1))
X=u*u/(1+s.sqrt(v))**2;Y=v*X
exact('899 inverse Jacobian',s.det(s.Matrix([X,Y]).jacobian([u,v]))-2*X*X/u)
exact('899 transformed integral',s.integrate(2*u**3,(u,1,2))-s.Rational(15,2))
exact('900 test f=q squared radial identity',s.integrate(2*r*r*r,(r,0,a))*s.pi/2-s.pi*a**4/4)
exact('901 polar integral',s.integrate(s.cos(th)**2-s.sec(th)**2/4,(th,0,s.pi/4))-s.pi/8)
P=s.exp(x)*(x*(s.sin(x)-s.cos(x))+s.cos(x))/2
exact('902 primitive',s.diff(P,x)-x*s.exp(x)*s.sin(x))
exact('902 oriented integral',-s.integrate(x*s.exp(-x*x),(x,0,1))-(P.subs(x,1)-P.subs(x,0))-(s.exp(-1)-s.E*s.sin(1))/2)
X=s.sqrt(u/v);Y=s.sqrt(u*v)
exact('904 inverse Jacobian',s.det(s.Matrix([X,Y]).jacobian([u,v]))-1/(2*v))
exact('904 triple kernel f=t',s.integrate(s.integrate(s.integrate(t,(t,0,v)),(v,0,u)),(u,0,x))-s.integrate(t*(x-t)**2/2,(t,0,x)))
exact('905 corrected sign',-2/s.pi*s.integrate(y*s.cos(s.pi*y/2),(y,1,2))-4/s.pi**2-8/s.pi**3)
H=(x*x-y*y)/(x*x+y*y)**2
exact('906 y primitive',s.diff(y/(x*x+y*y),y)-H)
exact('906 x primitive',s.diff(-x/(x*x+y*y),x)-H)
exact('907 absolute integral',2*s.integrate(x/2-s.Rational(1,4)+1/(32*x),(x,s.Rational(1,4),1))-s.Rational(3,32)-s.log(2)/8)
exact('908 switching point',s.sqrt(s.Rational(3,16)-s.Rational(1,8))-s.Rational(1,4))
exact('908 minimum integral',s.pi*(s.integrate(2*t,(t,0,s.Rational(1,8)))+s.integrate(s.sqrt(s.Rational(3,16)-t),(t,s.Rational(1,8),s.Rational(3,16))))-5*s.pi/192)
exact('909 shifted disk moment',a/2*s.integrate(r**3,(r,0,a/2))*s.pi-s.pi*a**5/128)
exact('911 rotation determinant',s.det(s.Matrix([[A,B],[-B,A]]))-(A*A+B*B))
exact('912 centered disk area',s.pi*(1/s.sqrt(2))**2-s.pi/2)
exact('913 absolute sine integral',s.integrate((2*s.pi-t)*s.sin(t),(t,0,s.pi))-s.integrate((2*s.pi-t)*s.sin(t),(t,s.pi,2*s.pi))-4*s.pi)
# Constant positive h on [0,1]: determinant orthogonality at n=1,2.
for n in [1,2]:
 rows=[[s.Rational(1,i+j+1) for j in range(n+1)] for i in range(n)]+[[x**j for j in range(n+1)]]
 Q=s.det(s.Matrix(rows))
 for k in range(n):exact(f'7.1.22 orthogonality n={n},k={k}',s.integrate(x**k*Q,(x,0,1)))
exact('7.1.25 Abel mean f=C+exp(-x)',s.limit(t/(1+t),t,0,dir='+'))
exact('7.1.26 differentiated integrand',s.exp(-x*t*t)/(1+t*t)-s.diff(s.exp(-x*t*t)/(1+t*t),x)-s.exp(-x*t*t))
exact('7.1.27 second derivative kernel',s.diff(s.sin(t)/(t+x),x,2)-2*s.sin(t)/(t+x)**3)
exact('7.1.28 Gaussian parts',s.diff(s.exp(-t*t)*s.sin(2*t*y),t)+2*t*s.exp(-t*t)*s.sin(2*t*y)-2*y*s.exp(-t*t)*s.cos(2*t*y))
exact('7.1.32 lower endpoint counterexample norm',s.integrate(u**(-2),(u,1,s.oo))-1)
d=s.symbols('d',positive=True)
divergence=s.limit(s.integrate((1-x)/x,(x,d,1)),d,0,dir='+')
assert divergence is s.oo
checks.append({'check':'7.1.32 upper endpoint divergence','method':'exact','limit':'+oo','status':'passed'})
mp.mp.dps=45
for alpha in [mp.mpf('-0.5'),mp.mpf('0'),mp.mpf('2')]:
 val=mp.quad(lambda z:(mp.exp(-z)-mp.exp(-(1+alpha)*z))/z,[0,1,mp.inf])
 numeric(f'7.1.17 alpha={alpha}',val,mp.log1p(alpha))
for alpha in [mp.mpf('0.5'),mp.mpf('1'),mp.mpf('2')]:
 numeric(f'7.1.20 alpha={alpha}',mp.quad(lambda z:mp.exp(-(z-alpha/z)**2),[0,1,mp.inf]),mp.sqrt(mp.pi)/2)
 numeric(f'7.1.21 alpha={alpha}',mp.quad(lambda z:(mp.exp(-z*z)-mp.exp(-alpha*z*z))/z,[0,1,mp.inf]),mp.log(alpha)/2)
numeric('7.1.23 f at x=4',mp.quad(lambda z:z*z/(1+z**4),[0,1,mp.inf]),mp.pi/(2*mp.sqrt(2)))
numeric('7.1.24 Fermi integral',mp.quad(lambda z:z/(1+mp.exp(z)),[0,1,mp.inf]),mp.pi**2/12)
for xx in [mp.mpf('0'),mp.mpf('0.3'),mp.mpf('2')]:
 P=mp.quad(lambda z:mp.exp(-xx*z)/(1+z*z),[0,1,mp.inf])
 Q=mp.quad(lambda z:mp.sin(z)/(z+xx) if z+xx else 1,[0,mp.pi])+mp.quadosc(lambda z:mp.sin(z)/(z+xx),[mp.pi,mp.inf],omega=1)
 numeric(f'7.1.27 P=Q x={xx}',P,Q)
for yy in [mp.mpf('-1'),mp.mpf('0.7')]:
 numeric(f'7.1.28 Gaussian y={yy}',mp.quad(lambda z:mp.exp(-z*z)*mp.cos(2*z*yy),[0,1,mp.inf]),mp.sqrt(mp.pi)/2*mp.exp(-yy*yy))
for k in [mp.mpf('-0.8'),mp.mpf('0.4')]:
 numeric(f'7.1.28 arcsine k={k}',mp.quad(lambda q:mp.log((1+k*mp.sin(q))/(1-k*mp.sin(q)))/mp.sin(q),[0,mp.pi/2]),mp.pi*mp.asin(k))
numeric('7.1.31 exponent s=3',mp.quad(lambda z:z*z/(1+mp.exp(z)),[0,1,mp.inf]),mp.mpf('1.5')*mp.zeta(3))
report={'scope':'Exact identities and numeric spot checks; not proof certification','status':'passed','count':len(checks),'exact_count':sum(c['method']=='exact' for c in checks),'numerical_count':sum(c['method']!='exact' for c in checks),'checks':checks}
output=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(output)
print(json.dumps({k:v for k,v in report.items() if k!='checks'}))
