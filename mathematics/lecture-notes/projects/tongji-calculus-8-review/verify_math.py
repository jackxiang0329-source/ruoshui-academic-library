#!/usr/bin/env python3
"""Targeted independent algebra checks of V7.0 examples (SymPy >= 1.12)."""
import sympy as s
x,y,t,h,k,a,b,R,L = s.symbols('x y t h k a b R L', real=True)
r, u, v, n = s.symbols('r u v n', positive=True)
checks=[]
def eq(name, actual, expected):
    d=s.simplify(actual-expected)
    assert d==0, (name, d)
    checks.append(name)
# Chapter 1
f=s.exp(x)+x**3-2*x**2
eq('1.1 even component',(f+f.subs(x,-x))/2,s.cosh(x)-2*x**2)
eq('1.1 odd component',(f-f.subs(x,-x))/2,s.sinh(x)+x**3)
eq('1.2 fixed point',1/(2+s.sqrt(2)-1),s.sqrt(2)-1)
eq('1.6 exponential log limit',s.limit(n*s.log(1+2/n+3/n**2),n,s.oo),2)
eq('1.6 cosine power log limit',s.limit(s.log(s.cos(x))/x**2,x,0),-s.Rational(1,2))
f=x**3+x-1
for z,val in [(s.Rational(1,2),-s.Rational(3,8)),(s.Rational(3,4),s.Rational(11,64)),(s.Rational(5,8),-s.Rational(67,512))]: eq(f'1.10 bisection {z}',f.subs(x,z),val)
# Chapter 2 & 3
expr=s.sqrt(x)+x
eq('2.1 right difference quotient',expr/x,1+1/s.sqrt(x))
eq('2.4 parameter derivative',s.simplify(s.diff(t**3,t)/s.diff(t**2,t)),3*t/2)
eq('3.3 exp third-order remainder',s.limit((s.exp(x)-1-x-x**2/2)/x**3,x,0),s.Rational(1,6))
eq('3.3 tan fifth-order remainder',s.limit((s.tan(x)-x-x**3/3)/x**5,x,0),s.Rational(2,15))
x1=a*s.cos(t);y1=b*s.sin(t)
eq('3.7 ellipse curvature numerator',s.diff(x1,t)*s.diff(y1,t,2)-s.diff(y1,t)*s.diff(x1,t,2),a*b)
# Chapter 4
A=s.symbols('A',positive=True)
eq('4.2 root antiderivative',s.diff((x*s.sqrt(A**2-x**2)+A**2*s.asin(x/A))/2,x),s.sqrt(A**2-x**2))
eq('4.2 reciprocal root antiderivative',s.diff(s.sqrt(x**2-1)/x,x),1/(x**2*s.sqrt(x**2-1)))
eq('4.4 logarithm and arctan',s.diff(3*s.log(x**2+2*x+5)/2+s.atan((x+1)/2),x),(3*x+5)/(x**2+2*x+5))
eq('4.4 squared quadratic denominator',s.diff(x/(2*(1+x**2))+s.atan(x)/2,x),1/(1+x**2)**2)
# Chapters 5–6
eq('5.4 transformed beta integral',s.integrate(2,(t,0,s.pi/2)),s.pi)
eq('6.2 polar circle area',2*s.integrate(s.cos(t)**2,(t,-s.pi/2,s.pi/2)),s.pi)
eq('6.3 rod centroid',s.integrate(k*x**2,(x,0,L))/s.integrate(k*x,(x,0,L)),2*L/3)
eq('6.3 central moment',s.integrate((x-2*L/3)**2*k*x,(x,0,L)),k*L**4/36)
# Chapters 7–8
Y=a/(1-a*x)
eq('7.2 differential equation',s.diff(Y,x),Y**2)
eq('7.2 initial value',Y.subs(x,0),a)
f1=s.exp(x);f2=x*s.exp(x)
eq('7.6 Wronskian',f1*s.diff(f2,x)-s.diff(f1,x)*f2,s.exp(2*x))
eq('7.6 initial derivative',s.diff(s.exp(x)*(2+x),x).subs(x,0),3)
P= s.Matrix([2-3*t/2,t/2-1,t]);direction=s.Matrix([-3,1,2]);foot=P.subs(t,1)
eq('8.3 squared distance',P.dot(P),7*t**2/2-7*t+5)
eq('8.3 projection orthogonality',foot.dot(direction),0)
eq('8.3 plane pencil at foot',2*foot[0]+4*foot[1]+foot[2],0)
# Chapters 9–12
f=x*y**3/(x*x+y*y)
eq('9.2 x partial',s.diff(f,x),y**3*(y*y-x*x)/(x*x+y*y)**2)
eq('9.2 y partial',s.diff(f,y),x*y*y*(3*x*x+y*y)/(x*x+y*y)**2)
eq('9.2 mixed partial along y axis',s.diff(f,x).subs(x,0),y)
eq('9.2 mixed partial along x axis',s.diff(f,y).subs(y,0),0)
eq('9.8 boundary maximum form',(x*y+x+y).subs(y,1-x),s.Rational(5,4)-(x-s.Rational(1,2))**2)
eq('10.2 original area',s.integrate(2*x-x*x,(x,0,2)),s.Rational(4,3))
eq('10.2 reversed area',s.integrate(s.sqrt(y)-y/2,(y,0,4)),s.Rational(4,3))
eq('10.2 piecewise area moment',s.integrate(y*y,(y,0,1))+s.integrate(y*(2-y),(y,1,2)),1)
eq('10.3 cone-sector volume factor',s.integrate(s.sin(t),(t,0,s.pi/4)),1-1/s.sqrt(2))
P=-y/(x*x+y*y);Q=x/(x*x+y*y)
eq('11.3 curl outside origin',s.diff(Q,x)-s.diff(P,y),0)
eq('11.3 circle angular differential',(P.subs({x:r*s.cos(t),y:r*s.sin(t)})*(-r*s.sin(t))+Q.subs({x:r*s.cos(t),y:r*s.sin(t)})*r*s.cos(t)),1)
eq('11.5 flux sine integral',s.integrate(s.sin(t)**3,(t,0,s.pi/2)),s.Rational(2,3))
eq('12.2 nested-log comparison primitive',s.diff(-1/s.log(s.log(x)),x),1/(x*s.log(x)*s.log(s.log(x))**2))
for name in checks: print('PASS',name)
print(f'{len(checks)} symbolic checks passed. Domain assumptions and theorem conditions require separate mathematical review.')
