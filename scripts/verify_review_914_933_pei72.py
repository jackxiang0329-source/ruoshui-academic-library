#!/usr/bin/env python3
"""Local exact computations and numerical checks; source ambiguity remains explicit."""
from pathlib import Path
import json,sys
import sympy as s
import mpmath as mp
checks=[]
def exact(name,value):
 # The two positive 3-4-5 triangle angles are complementary.
 value=s.simplify(value).subs(s.asin(s.Rational(4,5)),s.pi/2-s.asin(s.Rational(3,5)))
 value=s.simplify(value);assert value==0,(name,value)
 checks.append({'check':name,'method':'exact','residual':'0','status':'passed'})
def numeric(name,value,target):
 error=abs(value-target);assert error<mp.mpf('1e-27'),(name,error)
 checks.append({'check':name,'method':'numerical, 45 decimal digits','absolute_error':mp.nstr(error,6),'status':'passed'})
x,y,z,t,r,th=s.symbols('x y z t r th',real=True)
a,A=s.symbols('a A',positive=True)
exact('914 product f=t',s.integrate(s.integrate(x*(1-y),(y,0,1-x)),(x,0,1))-s.Rational(1,8))
exact('915 elementary integral',s.integrate(x*(s.exp(x)-1)+(s.exp(2*x)-1)/2,(x,0,1))-(s.E**2-1)/4)
exact('916 triangular density total',2*s.integrate((A-t),(t,0,A))-A*A)
exact('916 quadratic test',2*s.integrate((A-t)*t*t,(t,0,A))-s.integrate(s.integrate((x-y)**2,(y,-A/2,A/2)),(x,-A/2,A/2)))
exact('917 signed annular integral',2*s.pi*s.integrate(r*s.sin(r),(r,s.pi,2*s.pi))+6*s.pi**2)
u=x*y;v=y*y/x
exact('918 forward Jacobian',s.det(s.Matrix([u,v]).jacobian([x,y]))-3*y*y/x)
exact('918 transformed integral',s.log(2)*s.integrate(t**(-2),(t,1,3))-2*s.log(2)/3)
exact('919 split polar integral',s.Rational(1,2)*(3*s.pi/4+s.integrate(16*s.cos(th)**4-1,(th,s.pi/4,s.pi/3)))-(7*s.pi/12+7*s.sqrt(3)/8-2))
# Compare moments in both orders, which catches branch and boundary errors.
for i,j in [(0,0),(1,0),(0,1)]:
 before=s.integrate(s.integrate(x**i*y**j,(y,x*x+x,x+1)),(x,-1,1))
 pminus=-s.Rational(1,2)-s.sqrt(y+s.Rational(1,4));pplus=-s.Rational(1,2)+s.sqrt(y+s.Rational(1,4))
 after=s.integrate(s.integrate(x**i*y**j,(x,pminus,pplus)),(y,-s.Rational(1,4),0))+s.integrate(s.integrate(x**i*y**j,(x,y-1,pplus)),(y,0,2))
 exact(f'920 reordered moment {i},{j}',before-after)
exact('921 area two orders',s.integrate(3*x/4,(x,0,4))+s.integrate(s.sqrt(25-x*x),(x,4,5))-s.integrate(s.sqrt(25-y*y)-4*y/3,(y,0,3)))
exact('923 n=2 kernel',s.integrate(s.integrate(y,(y,0,x)),(x,0,1))-s.integrate((1-y)*y,(y,0,1)))
exact('924 polar area',s.integrate(2*s.cos(th)**2,(th,-s.pi/4,s.pi/2))-(3*s.pi/4+s.Rational(1,2)))
areaY=s.integrate(1+s.sqrt(1-y*y)+y,(y,-1,0))+s.integrate(2*s.sqrt(1-y*y),(y,0,1))
areaX=s.integrate(s.sqrt(2*x-x*x)+x,(x,0,1))+s.integrate(2*s.sqrt(2*x-x*x),(x,1,2))
exact('924 Cartesian area dy first',areaX-(3*s.pi/4+s.Rational(1,2)))
exact('924 Cartesian area dx first',areaY-(3*s.pi/4+s.Rational(1,2)))
exact('925 reordered area',s.integrate(x*x/2,(x,0,2))+s.integrate(s.sqrt(8-x*x),(x,2,2*s.sqrt(2)))-s.integrate(s.sqrt(8-y*y)-s.sqrt(2*y),(y,0,2)))
areaBefore=s.integrate(s.sqrt(2*x)-s.sqrt(2*x-x*x),(x,0,2))
areaAfter=s.integrate(2-2*s.sqrt(1-y*y)-y*y/2,(y,0,1))+s.integrate(2-y*y/2,(y,1,2))
exact('926 three-part reordered area',areaBefore-areaAfter)
exact('927 quarter disk integral',s.integrate(s.sin(th)*s.cos(th),(th,0,s.pi/2))*s.integrate(r**3*s.exp(-r*r),(r,0,1))-(1-2/s.E)/4)
exact('928 radial integral',s.integrate((1-t)/s.sqrt(1-t*t),(t,0,1))-(s.pi/2-1))
exact('929 triangular exponential',s.integrate(t*(s.E-1/s.E)/2,(t,0,1))-(s.E-1/s.E)/4)
exact('930 strip integral',s.diff(-(t+1)*s.exp(-t),t)-t*s.exp(-t))
f=x+1
exact('932 square difference identity',s.integrate(s.integrate((f-(y+1))**2,(x,0,1)),(y,0,1))-2*s.integrate(f*f,(x,0,1))+2*s.integrate(f,(x,0,1))**2)
f=x+2;g=y+2
lhs=s.integrate(x*f**3,(x,0,1))*s.integrate(f*f,(x,0,1))-s.integrate(f**3,(x,0,1))*s.integrate(x*f*f,(x,0,1))
rhs=s.integrate(s.integrate((x-y)*(f-g)*f*f*g*g/2,(x,0,1)),(y,0,1))
exact('933 symmetric numerator',lhs-rhs)
# Three orders over the same solid, testing a constant and a nonconstant function.
for fun in [s.Integer(1),x+y+z]:
 old=s.integrate(s.integrate(s.integrate(fun,(z,0,x*y)),(y,0,x)),(x,0,1))
 one=s.integrate(s.integrate(s.integrate(fun,(y,z/x,x)),(z,0,x*x)),(x,0,1))
 two=s.integrate(s.integrate(s.integrate(fun,(x,y,1)),(z,0,y*y))+s.integrate(s.integrate(fun,(x,z/y,1)),(z,y*y,y)),(y,0,1))
 exact(f'7.2.11 first reorder {fun}',old-one);exact(f'7.2.11 second reorder {fun}',old-two)
exact('7.2.12 sine of cubic limit',s.limit(4*s.pi*(1-s.cos(t**3))/(3*t**6),t,0)-2*s.pi/3)
exact('7.2.13 floor error after normalization',s.limit(4*s.pi/(3*t),t,s.oo))
exact('7.2.14 linear function normalization',4*s.integrate(r**3,(r,0,a))/a**4-1)
for exponent in [s.Rational(1,2),s.Integer(1),s.Rational(3,2)]:
 exact(f'7.2.15 real moment m={exponent}',2*s.pi*s.integrate(t**(2*exponent)*(a*a-t*t),(t,0,a))-4*s.pi*a**(2*exponent+3)/((2*exponent+1)*(2*exponent+3)))
mp.mp.dps=45
numeric('7.2.8 bounded cone volume',mp.quad(lambda q:1/(6*(1+mp.cos(q))**2),[-mp.pi/2,mp.pi/2]),mp.mpf(2)/9)
c=mp.mpf(1)/4
numeric('7.2.9 absolute product integral',mp.quad(lambda q:abs(q-c)*(-mp.log(q)),[0,c,1]),mp.mpf(3)/32+mp.log(2)/8)
m=mp.findroot(lambda q:q*(1-mp.log(q))-mp.mpf('0.5'),(mp.mpf('0.1'),mp.mpf('0.3')))
B=mp.mpf('0.25')-m+m*m*(mp.mpf('1.5')-mp.log(m))
numeric('7.2.9 median expression',mp.quad(lambda q:abs(q-m)*(-mp.log(q)),[0,m,1]),B)
last=None
for j in [10,50,200]:
 cuts=[mp.mpf(0),m-1/j,m+1/j,mp.mpf(1)]
 clip=lambda q:max(mp.mpf(-1),min(mp.mpf(1),j*(q-m)))
 mean=mp.quad(lambda q:clip(q)*(-mp.log(q)),cuts)
 moment=mp.quad(lambda q:q*(clip(q)-mean)*(-mp.log(q)),cuts)
 sup=(1+abs(mean))/moment
 assert sup>1/B and (last is None or sup<last)
 last=sup;checks.append({'check':f'7.2.9 admissible approximation j={j}','method':'numerical, 45 decimal digits','sup_norm':mp.nstr(sup,20),'sharp_lower_bound':mp.nstr(1/B,20),'status':'passed'})
for tt in [mp.mpf('0.2'),mp.mpf('0.4')]:
 val=4*mp.pi/tt**6*mp.quad(lambda q:q*q*mp.sin(q*q)**mp.mpf('1.5'),[0,tt])
 h=(mp.sin(tt*tt)/(tt*tt))**mp.mpf('1.5');bound=2*mp.pi/3*(1-h)
 assert 0<2*mp.pi/3-val<bound
 other=4*mp.pi*(1-mp.cos(tt**3))/(3*tt**6)
 assert abs(val-other)>mp.mpf('1e-10')
 checks.append({'check':f'7.2.12 distinct readings t={tt}','method':'numerical, 45 decimal digits','first_value':mp.nstr(val,20),'second_value':mp.nstr(other,20),'first_limit_error_bound':mp.nstr(bound,20),'status':'passed'})
report={'scope':'Exact identities and numeric spot checks; not proof certification or unique source disambiguation','status':'passed','count':len(checks),'exact_count':sum(c['method']=='exact' for c in checks),'numerical_count':sum(c['method']!='exact' for c in checks),'checks':checks}
output=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(output)
print(json.dumps({k:v for k,v in report.items() if k!='checks'}))
