"""第68批专项：有限公式、锐例及教材范围改写的交叉核验。"""
from fractions import Fraction as F
from pathlib import Path
from math import log1p, exp, sin, cos, pi, isclose
import re
import sympy as s

x,u,t,d,m,p,j=s.symbols("x u t d m p j", positive=True)
# PD009: two adjacent finite differences and telescoping sharp squeeze.
assert s.factor(1/x-2/(x+1)+1/(x+2))==2/(x*(x+1)*(x+2))
for n in (2,3,11,100):
 a=sum((F(2,(n+2*k)*(n+2*k+1)*(n+2*k+2)) for k in range(500)),F(0))
 missing=F(1,2*(n+1000)*(n+999))
 assert F(1,2*n*(n+1)) <= a+missing and a<=F(1,2*n*(n-1))
# JS001: exact maxima reduction and boundary profiles (representative windows).
for n in (2,8,24):
 for q in (F(1,2),F(3,4),F(1),F(3,2),F(2)):
  a=(2*q)**(-n//2); b=(q/2)**(n//2)
  assert a*b==F(1,2**n) and 1+a+b<=2+F(1,2**n)
  assert (a+b==1+a*b)==(q in (F(1,2),F(2)))
for h in (-3,-0.25,0,0.5,3):
 l=log1p(exp(-abs(h)/2))
 for r in (1/2,2):
  n=400
  xx=r*exp(h/n); M=max(1,xx,(2*xx)**.5)
  alpha=sum((b/M)**n for b in (1,xx,(2*xx)**.5))
  assert abs(n*(alpha**(1/n)-1)-l)<.001
# JS023: parametric derivative, reciprocal symmetry and three sharp tails.
fp=s.diff(t**p/(1+t**p),t)/s.diff(t-1/t,t)
closed=p/((t+1/t)*(t**(p/2)+t**(-p/2))**2)
assert s.simplify(fp-closed)==0 and s.simplify(closed.subs(t,1/t)-closed)==0
for k,ans in ((1,-2),(2,-6),(3,-5),(4,-6)):
 z=s.symbols('z',positive=True)
 e=(1-z**2)**(k+1)/((1+z**2)*(1+z**k)**2)
 assert s.limit((e-1)/z**min(k,2),z,0)==ans
# PD045: sharp symmetric quadratic-kink counterexample.
q=lambda zz:m*zz**2/2-p*zz/2
assert s.simplify(q(d/2)-d*(d*m-2*p)/8)==0
# PD066, PD068
assert s.factor(1/(1+d*u)-(1-d*u))==d**2*u**2/(d*u+1)
assert s.integrate(u**2,(u,0,1))==F(1,3)
log=s.log
a=log(x)-log(1+x**p)/p
gp=-log(1+x**p)/p-x**p/(1+x**p)
assert s.simplify(s.diff(a,x)-1/(x*(1+x**p)))==0
assert s.simplify(s.diff(x*(a-log(x)),x)-gp)==0
assert s.limit((gp/x).subs(p,1),x,0)==-2
# PD077: both monotonic and turning cases including exact endpoint equality.
r=-(x-u)**2
h=s.expand(x*r-s.integrate(r.subs(x,t),(t,0,x)))
assert h==u*x**2-2*x**3/3
assert h.subs({u:F(2,3),x:1})==0 and h.subs({u:F(1,2),x:F(3,4)})==0
# ZM075/ZM080
c=s.symbols('c',real=True)
e=s.integrate(2*x*(c-x),(x,0,c))+s.integrate(2*x*(x-c),(x,c,c+F(1,2)))+s.integrate(2*x*(1-x+c),(x,c+F(1,2),1))
assert s.expand(e)==F(1,4)+c/2-c**2 and s.simplify((F(1,2)-e).subs(c,F(1,4)))==F(3,16)
f=-(2+4/p)*x**(1+p)
assert s.simplify(s.integrate(f.subs(x,t),(t,0,x))-x*f/2)==x**(p+2)
assert s.simplify(s.integrate(4*t*log(t),(t,0,x))-2*x**2*log(x))==-x**2
# XZ085 arc/sector; ZM091 one-variable oriented slices, including boundaries.
sector=s.integrate((1-s.cos(t))**2/2,(t,0,x)).expand(trig=True)
assert s.trigsimp(sector-3*x/4+s.sin(x)-s.sin(2*x)/8)==0
assert s.simplify(sector.subs(x,2*s.pi/3)/sector.subs(x,s.pi)-(F(2,3)-3*s.sqrt(3)/(4*s.pi)))==0
for a in (F(-1),F(-2,3),F(0),F(1,4),F(1)):
 outer=s.integrate((2+x)**2,(x,a-1,0))+s.integrate((2-x)**2,(x,0,2))
 inner=s.integrate((2*a-x)**2,(x,a-1,2*a))
 assert outer-inner==F(2,3)*(8-(1+a)**3)
 assert s.simplify(F(32,3)-F(2,3)*((1+a)**3+(1-a)**3)-F(16,3))==4*(1-a*a)
# TK041 area endpoint terms and symmetric area; TK055 exact real recurrence.
assert s.integrate(x**3-3*x,(x,-s.sqrt(3),0))==F(9,4)
coeff=[s.simplify((-1)**k*2**(-s.Rational(k+1,2))*s.sin((k+1)*s.pi/4)) for k in range(32)]
assert coeff[:2]==[F(1,2),F(-1,2)]
assert all(s.simplify(2*coeff[k]+2*coeff[k-1]+coeff[k-2])==0 for k in range(2,len(coeff)))
# TK062 finite weighted moments; TK007 the finite elementary lower bound.
for n in (1,2,5,9):
 for k in (1,2,3):
  assert s.integrate(n*t**(n-1)*(1-t)**k,(t,0,1))==F(s.factorial(k),s.prod(n+i for i in range(1,k+1)))
 assert (1-F(1,2*n))**n>=F(1,2)
# XZ022 direct one-variable integral/derivative identities, plus end coefficients.
g=log(1+x)/x
for k in (1,2):
 kernel=s.integrate(u**k/(1+u*x)**(k+1),(u,0,1))
 assert s.simplify(kernel-(-1)**k*s.diff(g,x,k)/s.factorial(k))==0
 assert s.integrate((k+1)*u**k*(1-u),(u,0,1))==F(1,k+2)
# XZ059 completed-square kernel; TK089, TK090, TK099 elementary identities.
assert s.expand((u+x)**2/2-x**2/2)==u**2/2+u*x
assert s.simplify(s.diff(s.exp(m/x**2),x)*x**3+2*m*s.exp(m/x**2))==0
assert s.simplify(x**3*s.diff(s.exp(-m/x**2),x)-2*m*s.exp(-m/x**2))==0
aa=s.symbols('A',real=True)
speed=-s.sqrt(2*(s.cos(x)-s.cos(aa)))
assert s.simplify(speed*s.diff(speed,x))==-s.sin(x)
sym=sum((s.integrate(x*x,(x,-h/2,h/2))/h for h in (F(1,2),F(3,4),F(4,3))),s.S(0))
assert sym==sum(h*h/12 for h in (F(1,2),F(3,4),F(4,3)))
# Scope and answer status tests use the actual edited sources and register.
root=Path(__file__).resolve().parents[2]
registered={r[0]:r for r in (line.split('\t') for line in (root/'audit/final-review.tsv').read_text().splitlines()[1:])}
keys={'PD009':'正确','PD045':'错误','PD066':'正确','PD068':'错误','PD077':'正确','XZ085':'D'}
for id,key in keys.items():
 pth='02-choice.tex' if id.startswith('XZ') else '03-judgment.tex'
 assert r'\textbf{'+id+'：'+key+'}' in (root/pth).read_text()
for id in ('PD009','PD045','PD066','PD068','PD077','JS001','JS023','ZM075','ZM080','ZM091','XZ085'):
 assert registered[id][4]=='初步复核符合' and registered[id][5]=='待全书比对'
print('第68批：有限差分、周期求积、弧长/斜轴体积、锐稳定性与一元范围复核通过。')

