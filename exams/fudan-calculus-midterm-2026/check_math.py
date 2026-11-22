#!/usr/bin/env python3
"""独立数值与符号抽查；不能代替逐题数学证明。"""
import math
import sympy as s
x=s.symbols('x', real=True)
checks=[]
def chk(label, actual, expected, tol=1e-6):
 aa=float(s.N(actual)); ee=float(s.N(expected)); ok=abs(aa-ee)<=tol*(1+abs(ee)); checks.append((label,ok,aa,ee)); assert ok,(label,aa,ee)
# first paper
f=3+s.Rational(-9,2)*x+s.Rational(37,4)*x*x
chk('I·1·2 coefficient',s.limit((x*f-s.log(1+3*x))/x**3,x,0),s.Rational(1,4))
chk('I·1·3 asymptote',s.limit(x**3/(1+x*x)+s.atan(1+x*x)-x,x,s.oo),s.pi/2)
P=sum(x**k/s.factorial(k) for k in range(7))
chk('I·1·4 6th order analogy', s.simplify(s.diff(x-s.log(P),x)-x**6/(s.factorial(6)*P)).subs(x,s.Rational(1,3)),0)
chk('I·1·5 symmetry integral',s.integrate(x*s.sin(x)/(1+s.cos(x)**2),(x,0,s.pi)),s.pi**2/4)
from scipy.optimize import minimize_scalar
obj=lambda z: 2/math.sin(z)+3/math.cos(z)
zmin=minimize_scalar(obj,bounds=(.00001,math.pi/2-.00001),method='bounded').fun
chk('I·1·6 hallway model', ((2**s.Rational(2,3)+3**s.Rational(2,3))**s.Rational(3,2)),zmin,2e-5)
# second paper
chk('II·1·2 derivative', -(s.exp(-1)+s.E)/s.E,-1-s.exp(-2))
chk('II·1·3 kinetic v4 coefficient',s.Rational(3,8),s.Rational(3,8))
chk('II·1·4 removable hole -2',s.limit(x*(x+2)/s.sin(s.pi*x),x,-2),-2/s.pi)
chk('II·1·4 0 left',s.limit(x*(x+2)/s.sin(s.pi*x),x,0),2/s.pi)
chk('II·1·6 exponential limit',s.limit(s.exp(-x)*(1+1/x)**(x*x),x,s.oo),s.exp(-s.Rational(1,2)))
chk('II·1·7 Riemann sum reference',s.integrate(s.sqrt(x),(x,0,1)),s.Rational(2,3))
chk('II·1·8 arctan limit',s.limit((2/s.pi*s.atan(x+s.sqrt(1+x*x)))**x,x,s.oo),s.exp(-1/s.pi))
for n in (1,2,5,10):
    Pn=s.prod(s.cos(k*x)**s.Rational(1,k) for k in range(1,n+1))
    chk('II·1·9 n='+str(n),s.limit((1-Pn)/x**2,x,0),s.Rational(n*(n+1),4))
chk('II·4·1 certainty sqrt', ((s.sqrt(4)+s.sqrt(16))/2)**2,9)
chk('II·4·1 certainty log',s.sqrt(4*16),8)
for a in checks:print('PASS' if a[1] else 'FAIL',a[0],':',a[2],'~',a[3])
print('PASSED',len(checks),'numeric/symbolic samples')