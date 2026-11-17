#!/usr/bin/env python3
"""Exact identities and numeric spot checks, separate from the written proofs."""
import json,sys
from pathlib import Path
import sympy as s
import mpmath as mp
checks=[]
def exact(name,expr):
 residual=s.simplify(expr);assert residual==0,(name,residual)
 checks.append({'check':name,'method':'exact','residual':'0','status':'passed'})
def numeric(name,value,target):
 error=abs(value-target);assert error<mp.mpf('1e-28'),(name,error)
 checks.append({'check':name,'method':'numerical spot check, 45 decimal digits','absolute_error':mp.nstr(error,5),'status':'passed'})
x,y,z,t,lam=s.symbols('x y z t lam',real=True)
a=s.symbols('a',positive=True)
exact('881 equality box volume',(2*a/s.sqrt(3))**2*(a/s.sqrt(3))-4*a**3/(3*s.sqrt(3)))
exact('881 upper vertex on sphere',2*(a/s.sqrt(3))**2+(a/s.sqrt(3))**2-a*a)
G=s.exp(y)+x*s.log(x)-x-x*y
exact('882 x derivative',s.diff(G,x)-s.log(x)+y)
exact('882 equality',G.subs(x,s.exp(y)))
exact('883 optimal point on ellipsoid',s.Rational(1,4)+s.Rational(1,4)+s.Rational(2,4)-1)
exact('883 intercept squares',4+4+16/s.Integer(2)-16)
r=s.Matrix([t,-t*t,t**3]);normal=s.Matrix([1,2,1])
exact('884 tangent polynomial',normal.dot(r.diff(t))-(3*t-1)*(t-1))
for tt,level in [(1,0),(s.Rational(1,3),s.Rational(4,27))]:
 exact(f'884 tangent level {tt}',normal.dot(r.subs(t,tt))-level)
for name,F,H,P,want in [('885',x*x+y*y+z*z-6,x+y+z,{x:1,y:-2,z:1},s.Matrix([-6,0,6])),('886',x*x+y*y+z*s.exp(z)-2,x*x+x*y+y*y-1,{x:1,y:-1,z:0},s.Matrix([1,1,0]))]:
 grad=lambda q:s.Matrix([s.diff(q,c) for c in [x,y,z]]).subs(P)
 exact(name+' base point',F.subs(P)**2+H.subs(P)**2)
 actual=grad(F).cross(grad(H));exact(name+' tangent cross product',sum((actual[i]-want[i])**2 for i in range(3)))
l,m,n,Fu,Fv=s.symbols('l m n Fu Fv')
exact('888 normal orthogonal direction',s.Matrix([n*Fu,n*Fv,-l*Fu-m*Fv]).dot(s.Matrix([l,m,n])))
exact('889 tetrahedron volume',27*a*a/6-9*a*a/2)
F=s.exp(z)-z+x*y-3;P={x:2,y:1,z:0}
exact('891 point and tangent',F.subs(P)**2+(s.diff(F,x).subs(P)-1)**2+(s.diff(F,y).subs(P)-2)**2+s.diff(F,z).subs(P)**2)
v1=s.Matrix([-3,2,3]);v2=s.Matrix([-1,2,3]);exact('892 angle cosine',v1.dot(v2)/s.sqrt(v1.dot(v1)*v2.dot(v2))-8/s.sqrt(77))
for ll in [-1,-19]:
 xx=(10+s.Integer(ll))/3;yy=2+ll
 exact(f'893 contact point {ll}',3*xx**2+yy**2-yy**2-27)
exact('7.1.1 test phi=1 derivative',s.diff(2*s.sqrt(a),a)-1/s.sqrt(a))
exact('7.1.1 test phi=x derivative',s.diff(s.Rational(4,3)*a**s.Rational(3,2),a)-2*s.sqrt(a))
A,B=s.symbols('A B',real=True)
error=s.integrate((A+B*t-t*t)**2,(t,-1,1))
exact('7.1.2 exact quadratic decomposition',error-2*(A-s.Rational(1,3))**2-s.Rational(2,3)*B*B-s.Rational(8,45))
c=s.symbols('c',positive=True)
exact('7.1.3 third partial fractions',1/((1+t*t)*(1+c*c*t*t))-(1/(1+t*t)-c*c/(1+c*c*t*t))/(1-c*c))
exact('7.1.3 fifth integral',s.integrate(s.acos(t),(t,0,1))-1)
th=s.symbols('th',real=True);bb=th-x*s.sin(th)
exact('7.1.4 angle identity',s.cos(th)*s.cos(bb)+s.sin(th)*s.sin(bb)-s.cos(x*s.sin(th)))
exact('7.1.5 amplitude derivative',s.diff(x/(3*x*x-lam),x)+(3*x*x+lam)/(3*x*x-lam)**2)
exact('7.1.6 maximum majorant derivative',s.diff(t*s.exp(-t),t)-(1-t)*s.exp(-t))
exact('7.1.10 majorant derivative',s.diff((1+t)*s.exp(-t),t)+t*s.exp(-t))
exact('7.1.14 pointwise counterexample mass',s.integrate(t*(1-t),(t,0,1))-s.Rational(1,6))
exact('7.1.15 amplitude derivative',s.diff(t/(1+t**3),t)-(1-2*t**3)/(1+t**3)**2)
exact('7.1.15 supremum', (t/(1+t**3)).subs(t,2**(-s.Rational(1,3)))-2**s.Rational(2,3)/3)
mp.mp.dps=45
for alpha in [mp.mpf('-2'),mp.mpf('-0.4'),mp.mpf('0'),mp.mpf('0.7'),mp.mpf('3')]:
 val=mp.quad(lambda q:mp.log(1-2*alpha*mp.cos(q)+alpha**2),[0,mp.pi])
 target=2*mp.pi*mp.log(abs(alpha)) if abs(alpha)>1 else mp.mpf(0)
 numeric(f'7.1.3 second alpha={alpha}',val,target)
for alpha in [-2,-1,0,1,2]:
 val=mp.quad(lambda q:mp.atan(alpha*mp.tan(q))/mp.tan(q),[0,mp.pi/4,mp.pi/2])
 target=mp.pi/2*mp.sign(alpha)*mp.log(1+abs(alpha))
 numeric(f'7.1.3 third alpha={alpha}',val,target)
for aa,bb in [(2,5),(5,2),(1,1)]:
 val=mp.quad(lambda q:mp.sin(q)*(mp.exp(-(aa+1)*q)-mp.exp(-(bb+1)*q))/q,[0,1,mp.inf])
 numeric(f'7.1.3 fourth a={aa},b={bb}',val,mp.atan(bb+1)-mp.atan(aa+1))
numeric('7.1.15 improper integral constant',mp.quad(lambda q:q/(1+q**3),[0,1,mp.inf]),2*mp.pi/(3*mp.sqrt(3)))
report={'scope':'Exact local identities and numeric spot checks; not proof certification','status':'passed','count':len(checks),'exact_count':sum(c['method']=='exact' for c in checks),'numerical_count':sum(c['method']!='exact' for c in checks),'checks':checks}
output=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(output)
print(json.dumps({k:v for k,v in report.items() if k!='checks'}))
