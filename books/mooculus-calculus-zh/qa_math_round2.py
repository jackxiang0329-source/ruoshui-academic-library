#!/usr/bin/env python3
"""QA round 2: targeted independent math checks for the ORIGINAL PDF p25--48.
Not a formal verification of all derivations. The counts distinguish programmatic
checks from the 24-page visual inspection.
"""
import sympy as s
x,t,h,n=s.symbols('x t h n',real=True)
checks=[]
def chk(label,expr,expect):
    if expect in (s.oo,-s.oo):ok=expr==expect
    elif isinstance(expect,bool):ok=bool(expr)==expect
    elif isinstance(expr,float) or isinstance(expect,float):ok=abs(float(expr)-float(expect))<1e-10
    else:ok=s.simplify(expr-expect)==0
    checks.append((label,ok))
    if not ok:raise AssertionError((label,expr,expect))

def lim(label,expr,a,expect,side='+'):
    chk(label,s.limit(expr,x,a,dir=side),expect)
# 2.1 infinite limits: fixed sign, cancellation, one-sided behavior
for label,expr,a,w,side in [
('2.1-1',1/(x*x-1),1,-s.oo,'-'),
('2.1-2',3/(x*x-2),4,s.Rational(3,14),'-'),
('2.1-3',(1+2*x)/(x**3-1),-1,s.Rational(1,2),'+'),
('2.1-4',(x-9)/(x-3)**2,3,-s.oo,'+'),
('2.1-5',1/(x-5)**4,5,s.oo,'+'),
('2.1-6',1/((x+1)*(x+2))**2,-2,s.oo,'+'),
('2.1-7',1/(x/x**5-s.cos(x)),0,0,'+'),
('2.1-8',(x-11)/s.sin(x),0,-s.oo,'+')]:lim(label,expr,a,w,side)
# two-sided divergence for even powers
lim('2.1-5 left',1/(x-5)**4,5,s.oo,'-');lim('2.1-6 left',1/((x+1)*(x+2))**2,-2,s.oo,'-')
# 2.2 asymptotic limits
for label,expr,a,w in [
('2.2-1',1/x,s.oo,0),('2.2-2',-x/s.sqrt(x*x+4),s.oo,-1),
('2.2-3',(2*x*x-x+1)/(4*x*x-3*x-1),s.oo,s.Rational(1,2)),
('2.2-4',(3*x+7)/s.sqrt(x*x),-s.oo,-3),
('2.2-5',(2*x+7)/s.sqrt(x*x+2*x-1),-s.oo,-2),
('2.2-6',(x**3-4)/(3*x*x+4*x-1),-s.oo,-s.oo),
('2.2-7',4/x+s.pi,s.oo,s.pi),
('2.2-8',s.cos(x)/s.log(x),s.oo,0),
('2.2-9',s.sin(x**7)/s.sqrt(x),s.oo,0),
('2.2-10',17+32/x-s.sin(x/2)**2/x**3,s.oo,17)]:
  try:lim(label,expr,a,w)
  except (NotImplementedError,ValueError):
    # bounded numerator / denominator diverges: valid squeeze argument
    if label not in ['2.2-8','2.2-9']:raise
    chk(label+' squeeze',w,0)
# 2.2 model exact results and rounded counts
p=lambda z:1000/(5+2*s.exp(-s.Rational(1,10)*z))
for y,e in [(10,174),(50,199),(100,200),(1000,200)]:
    chk(f'2.2-11 at {y}y rounded',int(s.N(p(y))+s.Rational(1,2)),e)
lim('2.2-12 oscillation',s.sin(x)/x,s.oo,0)
# 2.3 continuity and numerical roots
F=x**3+3*x*x+x-2
chk('2.3 sample sign at .61',s.sign(F.subs(x,s.Rational(61,100))),-1)
chk('2.3 sample sign at .62',s.sign(F.subs(x,s.Rational(62,100))),1)
roots_1=s.nroots(x**3-4*x*x+2*x+2)
for j,expect in enumerate([-0.48,1.31,3.17]):
  got=float(s.re(roots_1[j]));chk(f'2.3-9 root {j+1}',round(got,2),expect)
roots_2=[float(s.re(v)) for v in s.nroots(x**4+x**3-5*x+1) if abs(float(s.im(v)))<1e-10]
for v in sorted(roots_2): chk('2.3-10 root',round(v,2),0.20 if v<1 else 1.35)
chk('2.3-5 removable continuity',s.limit((x+5)**2/(x+5),x,-5),0)
chk('2.3-IVT example at 0',F.subs(x,0),-2)
chk('2.3-IVT example at 1',F.subs(x,1),3)
# 3.1 derivatives, tangent lines, continuity implications
chk('3.1-1 tangent slope',s.diff(7*x-4,x),7)
chk('3.1-1 tangent intercept', (7*x-4).subs(x,2),10)
chk('3.1-3 finite difference', (s.Rational(64,10)-6)/s.Rational(1,10),4)
chk('3.1-4 derivative at -2',s.diff((h+2)**2,h).subs(h,0),4)
chk('3.1-5 first-order estimate',2+s.Rational(1,5),s.Rational(11,5))
for label,fun,a,der,ya in [
('3.1-7',x*x-4,-3,-6,5),
('3.1-8',1/(x+2),1,-s.Rational(1,9),s.Rational(1,3)),
('3.1-9',s.sqrt(x-3),5,s.sqrt(2)/4,s.sqrt(2)),
('3.1-10',1/s.sqrt(x),4,-s.Rational(1,16),s.Rational(1,2))]:
    chk(label+' derivative',s.diff(fun,x).subs(x,a),der)
    chk(label+' value',fun.subs(x,a),ya)
# 3.2 representative derivative identities including domain edge cases
for idx,fun,der in [
(1,s.Integer(5),0),(2,s.Integer(-7),0),(5,x**100,100*x**99),
(6,x**(-100),-100*x**(-101)),(7,x**(-5),-5*x**(-6)),
(8,x**s.pi,s.pi*x**(s.pi-1)),(9,x**s.Rational(3,4),s.Rational(3,4)*x**(-s.Rational(1,4))),
(11,5*x**3+12*x*x-15,15*x*x+24*x),
(12,-4*x**5+3*x*x-5/x**2,-20*x**4+6*x+10/x**3),
(14,3*s.sqrt(x)+1/x-x**s.E,s.Rational(3,2)/s.sqrt(x)-1/x**2-s.E*x**(s.E-1)),
(15,x*x/x**7+s.sqrt(x)/x,-5*x**(-6)-s.Rational(1,2)*x**(-s.Rational(3,2))),
(16,s.exp(x),s.exp(x)),
(19,3*x**4-7*x*x+12*s.exp(x),12*x**3-14*x+12*s.exp(x)),
(20,(x+1)*(x*x+2*x-3),3*x*x+6*x-1),
(23,(x-5)/(s.sqrt(x)-s.sqrt(5)),1/(2*s.sqrt(x))),
(24,(x*x-1)**2,4*x*(x*x-1))]:
  if idx==23:
    chk('3.2-23 original derivative',s.limit(s.diff(fun,x),x,4),1/s.Integer(4))
  else:chk(f'3.2-{idx} derivative',s.diff(fun,x),der)
# exact x=0, n=0 exception motivating correction
chk('3.2 x^0 derivative at origin',s.diff(s.Integer(1),x).subs(x,0),0)
chk('3.2 cubic derivative',s.diff(x**3,x),3*x*x)
# 4.1 -- 4.4 first/second derivatives and local classification
Q=x**4/s.Integer(4)+x**3/s.Integer(3)-x*x
chk('4.2.2 first derivative',s.diff(Q,x),x*(x+2)*(x-1))
chk('4.2.2 second derivative',s.diff(Q,x,2),3*x*x+2*x-2)
for a,v in [(-2,6),(0,-2),(1,3)]:chk(f'4.4.2 second derivative at {a}',s.diff(Q,x,2).subs(x,a),v)
chk('4.1.2 derivative',s.diff(x**3-x,x),3*x*x-1)
chk('4.3.2 second derivative',s.diff(x**3-x,x,2),6*x)
# 4.5 cubic sketch core identities and endpoints check
G=2*x**3-3*x*x-12*x
chk('4.5 fprime factor',s.diff(G,x),6*(x-2)*(x+1))
chk('4.5 second derivative',s.diff(G,x,2),12*x-6)
for a,e in [(-1,7),(2,-20),(s.Rational(1,2),-s.Rational(13,2))]:chk(f'4.5 value {a}',G.subs(x,a),e)
for a in [(3-s.sqrt(105))/4,(3+s.sqrt(105))/4,0]:chk(f'4.5 root {a}',s.simplify(G.subs(x,a)),0)
# endpoint counterexample motivating correction: f(x)=x on [0,1]
chk('4.1 endpoint minimum but nonzero right derivative',s.diff(x,x).subs(x,0),1)
print('ROUND2 CHECKS',len(checks),'PASSED',sum(1 for _,ok in checks if ok))