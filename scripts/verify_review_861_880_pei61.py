#!/usr/bin/env python3
"""Exact calculations supporting the review; not certification of the full proofs."""
from pathlib import Path
import itertools,json,sys
import sympy as s
checks=[]
def check(name,expr):
 value=s.simplify(expr)
 assert value==0,(name,value)
 checks.append({'check':name,'residual':'0','status':'passed'})
x,y,z,t=s.symbols('x y z t',real=True)
a,b,c,p=s.symbols('a b c p',positive=True)
F=2*x*x+y*y-8*x-2*y+9
for xx,yy,target in [(s.Rational(2,3),s.Rational(1,3),4),(-s.Rational(2,3),-s.Rational(1,3),16)]:
 check(f'861 equality point value {target}',F.subs({x:xx,y:yy})-target)
 check(f'861 equality point constraint {target}',2*xx*xx+yy*yy-1)
r=s.symbols('r',positive=True);V=s.pi*r*r*(p-r)
check('862 critical derivative',s.diff(V,r).subs(r,2*p/3))
check('862 maximal volume',V.subs(r,2*p/3)-4*s.pi*p**3/27)
check('863 trigonometric reduction',s.expand_trig(s.cos(x)*s.cos(s.pi/2-x)-s.sin(2*x)/2))
xx=s.Rational(10,11);yy=s.Rational(27,11)
check('864 closest point on ellipse',18*xx*xx+5*yy*yy-45)
check('864 closest distance',(16-4*xx-3*yy)/5-1)
check('865 tetrahedron volume',a*a*b*b*c*c/(6*(a/s.sqrt(3))*(b/s.sqrt(3))*(c/s.sqrt(3)))-s.sqrt(3)*a*b*c/2)
check('866 reduced quadratic constraint',(1-2*y)**2+2*y*y+(4*y-6*y*y)-1)
check('866 reduced squared distance',(1-2*y)**2+y*y+(4*y-6*y*y)-(1-y*y))
check('867 tetrahedron factor',1/(6*(1/s.sqrt(3))**3)-s.sqrt(3)/2)
Q=s.diag(a**(-2),b**(-2),c**(-2));m=s.Matrix(s.symbols('m0:3'));vs=[s.Matrix([s.Symbol(f'v{i}{j}') for j in range(3)]) for i in range(3)]
avg=0
for signs in itertools.product([-1,1],repeat=3):
 point=m+sum((sign*vec for sign,vec in zip(signs,vs)),s.zeros(3,1));avg+=(point.T*Q*point)[0]/8
check('868 average of eight vertex quadratics',avg-(m.T*Q*m)[0]-sum((vv.T*Q*vv)[0] for vv in vs))
check('868 axis aligned volume',8*(a/s.sqrt(3))*(b/s.sqrt(3))*(c/s.sqrt(3))-8*a*b*c/(3*s.sqrt(3)))
for sign in [-1,1]:
 zz=2+sign*s.sqrt(3);xx=(1-zz)/2
 check(f'869 endpoint constraint {sign}',2*xx*xx-zz)
 check(f'869 endpoint squared distance {sign}',zz+zz*zz-(9+sign*5*s.sqrt(3)))
check('870 equilateral area squared',p*(p/3)**3-(p*p/(3*s.sqrt(3)))**2)
for n in [1,2,5]:
 H=(x**n+(a-x)**n)/2
 check(f'871 middle value n={n}',H.subs(x,a/2)-(a/2)**n)
 check(f'871 endpoint supremum n={n}',s.limit(H,x,0,dir='+')-a**n/2)
check('873 polar identity',(s.cos(t)**2-s.sin(t)**2+2*s.cos(t)*s.sin(t))-s.sqrt(2)*s.cos(2*t-s.pi/4))
yp=s.symbols('yp',positive=True);f=yp**(2**x)
for i,j,target in [(0,0,1),(1,0,0),(0,1,2),(2,0,0),(1,1,2*s.log(2)),(0,2,2)]:
 check(f'874 derivative ({i},{j})',s.diff(f,x,i,yp,j).subs({x:1,yp:1})-target)
poly=1+x+(x*x-y*y)/2+(x**3-3*x*y*y)/6+(x**4-6*x*x*y*y+y**4)/24
jet=sum(s.diff(s.exp(x)*s.cos(y),x,i,y,j).subs({x:0,y:0})*x**i*y**j/(s.factorial(i)*s.factorial(j)) for i in range(5) for j in range(5-i))
check('875 entire degree four jet',jet-poly)
ff=(1+s.exp(y))*s.cos(x)-y*s.exp(y)
for xx,yy in [(0,0),(s.pi,-2)]:
 sub={x:xx,y:yy};check(f'877 stationary x at {xx}',s.diff(ff,x).subs(sub));check(f'877 stationary y at {xx}',s.diff(ff,y).subs(sub))
 check(f'877 Hessian yy at {xx}',s.diff(ff,y,2).subs(sub)+s.exp(yy))
G=s.Matrix([s.Rational(10,3),s.Rational(1,3)]);AA=s.Matrix([0,0]);BB=s.Matrix([10,0]);CC=s.Matrix([0,1]);X=s.Matrix([x,y])
check('879 centroid global identity',sum(((X-P).dot(X-P)) for P in [AA,BB,CC])-3*(X-G).dot(X-G)-sum((G-P).dot(G-P) for P in [AA,BB,CC]))
check('879 source obtuse-angle counterexample',(AA-G).dot(CC-G)-s.Rational(98,9))
check('6.1.8 second path zero',s.limit((x*x/(2*x))*(s.sqrt(1+2*x)+1),x,0))
check('6.1.8 second path minus two',s.limit((x-1)*(s.sqrt(1+x*x)+1),x,0)+2)
check('6.1.8 exponential limit',s.limit(x*x*s.exp(-x),x,s.oo))
for expr,expected1,expected2,name in [(x*x/(x*x+y*y),1,0,'different iterated limits'),(x*y/(x*x+y*y),0,0,'equal iterated limits')]:
 check('6.1.10 '+name+' y then x',s.limit(s.limit(expr,y,0),x,0)-expected1)
 check('6.1.10 '+name+' x then y',s.limit(s.limit(expr,x,0),y,0)-expected2)
report={'scope':'Exact local calculations, not proof certification','status':'passed','count':len(checks),'checks':checks}
output=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(output)
print(output,end='')
