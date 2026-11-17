#!/usr/bin/env python3
"""Exact calculation checks for the next multivariable review batch."""
from pathlib import Path
import json
import sys
import sympy as s

checks = []


def verify(name, residual):
    residual = s.simplify(residual)
    assert residual == 0, (name, residual)
    checks.append({'check': name, 'residual': str(residual), 'status': 'passed'})


x,y,z,h,k,eps=s.symbols('x y z h k eps',real=True)
t=s.symbols('t',positive=True)
r=s.sqrt(x*x+y*y)
H=s.Function('H')(z)
A=H*s.diff(H,z)
verify('799 implicit mixed derivative', (s.diff(-x/A,y)+s.diff(-x/A,z)*(-y/A))+x*y*s.diff(A,z)/A**3)

u,v,rr,theta=s.symbols('u v rr theta',real=True)
Z=s.Function('Z')(u,v)
Dr=lambda f:s.diff(f,rr)+s.cos(theta)*s.diff(f,u)+s.sin(theta)*s.diff(f,v)
Dt=lambda f:s.diff(f,theta)-rr*s.sin(theta)*s.diff(f,u)+rr*s.cos(theta)*s.diff(f,v)
verify('800 polar Laplacian',s.trigsimp(Dr(Dr(Z))+Dr(Z)/rr+Dt(Dt(Z))/rr**2-s.diff(Z,u,2)-s.diff(Z,v,2)))
verify('801 normalized diagonal limit',s.limit(s.sin(t*t)/(s.sqrt(2)*t*t),t,0)-1/s.sqrt(2))
verify('802 normalized diagonal remainder',((x*x*y*y/r**3)/r).subs({x:t,y:t})-s.Rational(1,4))
q=s.symbols('q',real=True)
step=3*q*q-2*q**3
for point,value in ((0,0),(1,1)):
    verify(f'803 cutoff value {point}',step.subs(q,point)-value)
    verify(f'803 cutoff derivative {point}',s.diff(step,q).subs(q,point))

f=x*x*y/(x*x+y*y)
verify('808 x derivative',s.diff(f,x)-2*x*y**3/(x*x+y*y)**2)
verify('808 y derivative',s.diff(f,y)-x*x*(x*x-y*y)/(x*x+y*y)**2)
f=r*r*s.cos(1/r)
verify('809 x derivative',s.diff(f,x)-2*x*s.cos(1/r)-x/r*s.sin(1/r))
verify('809 y derivative',s.diff(f,y)-2*y*s.cos(1/r)-y/r*s.sin(1/r))
f=x**3/(x*x+y*y)
verify('812 x derivative',s.diff(f,x)-(x**4+3*x*x*y*y)/(x*x+y*y)**2)
verify('812 y derivative',s.diff(f,y)+2*x**3*y/(x*x+y*y)**2)
f=x*y/r
verify('814 x derivative',s.diff(f,x)-y**3/r**3)
verify('814 y derivative',s.diff(f,y)-x**3/r**3)
f=x*y*(x*x-y*y)/(x*x+y*y)
verify('815 first x derivative on y axis',s.limit(s.diff(f,x),x,0)+y)
verify('815 first y derivative on x axis',s.limit(s.diff(f,y),y,0)-x)


def jet(expr,degree):
    return s.series(expr,eps,0,degree+1).removeO().expand()


verify('6.3.1 quadratic Taylor jet',jet(s.exp(2**(1+eps*h)*s.log(1+eps*k)),2)-(1+2*eps*k+eps**2*(2*h*k*s.log(2)+k*k)))
verify('6.3.2 fourth-degree Taylor jet',jet(s.exp(eps*x)*s.cos(eps*y),4)-(1+eps*x+eps**2*(x*x-y*y)/2+eps**3*(x**3-3*x*y*y)/6+eps**4*(x**4-6*x*x*y*y+y**4)/24))
verify('6.3.3 exact polynomial', (2*x*x-x*y+y*y).subs({x:1+h,y:-2+k})-(8+6*h-5*k+2*h*h-h*k+k*k))
verify('6.3.4 local arctangent jet',jet(s.atan((1+eps*x+eps*y)/(1-eps*x+eps*y)),2)-(s.pi/4+eps*x-eps**2*x*y))
b=s.symbols('b',real=True)
integrand=jet(s.exp(b*b*eps*y*s.log(1+eps*x)),3)
verify('6.3.5 uniform-integrand coefficients',s.integrate(integrand,(b,0,1))-(1+eps**2*x*y/3-eps**3*x*x*y/6))
correct=1+2*h-k-8*h*h+10*h*k-3*k*k
old=1+2*h-k+8*h*h-10*h*k+3*k*k
equation=lambda w:w**3-2*(1+h)*w+1+k
verify('6.3.6 corrected residual through degree two',jet(equation(correct).subs({h:eps*h,k:eps*k}),2))
verify('6.3.6 printed-sign error residual',jet(equation(old).subs({h:eps*h,k:eps*k}),2)-eps**2*(16*h*h-20*h*k+6*k*k))

for index,point in enumerate(((3,1,1),(-3,-17,-17)),1):
    px,py,pz=point
    verify(f'6.3.8 tangency point {index}',3*px*px+py*py-pz*pz-27)
for index,tt in enumerate((s.Integer(1),s.Rational(1,3)),1):
    verify(f'6.3.12 tangent orthogonality {index}',1-4*tt+3*tt*tt)
M=s.Matrix([[1,1,1],[1,2,2],[1,2,3]])
Minv=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,1]])
verify('6.3.15 inverse matrix',sum((M*Minv-s.eye(3)).applyfunc(lambda a:a*a)))
for index,p in enumerate((s.Matrix([4,-2,0]),s.Matrix([-2,4,-2]),s.Matrix([0,-2*s.sqrt(2),2*s.sqrt(2)])),1):
    verify(f'6.3.15 representative point {index}',(p.T*M*p)[0]-8)
verify('6.3.21 global sum of squares',x*x+y*y+(x*y-1)**2-(1+(x-y)**2+x*x*y*y))
verify('6.3.22 nearest point constraints',(-s.Rational(1,3))+2*s.Rational(2,3)-1)
verify('6.3.22 nearest point ellipsoid',s.Rational(1,9)+2*s.Rational(4,9)-1)
for sign in (-1,1):
    zz=2+sign*s.sqrt(3)
    verify(f'6.3.24 endpoint squared distance {sign}',zz+zz*zz-(9+sign*5*s.sqrt(3)))
verify('6.3.28 ellipse support value',45*(s.Rational(16,18)+s.Rational(9,5))-121)
verify('6.3.31 optimal point on ellipsoid',s.Rational(1,4)+s.Rational(1,4)+s.Integer(2)/4-1)
verify('6.3.31 intercept square sum',4+4+16/s.Integer(2)-16)
xp=s.symbols('xp',positive=True)
verify('6.3.36 equality at y=log(x)',(s.exp(y)+xp*s.log(xp)-xp-xp*y).subs(y,s.log(xp)))

report={'scope':'Exact local derivatives, Taylor coefficients, counterexample joins and geometry; not proof certification',
        'status':'passed','count':len(checks),'checks':checks}
text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(text,encoding='utf-8')
print(text,end='')
