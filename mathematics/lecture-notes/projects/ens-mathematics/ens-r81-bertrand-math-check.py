from sympy import (Matrix, symbols, sin, cos, pi, sqrt, Rational, simplify, diff,
                   limit, integrate, trigsimp, expand)
t,a,r,s=symbols('t a r s',positive=True)
assert limit((s-2*r*sin(s/(2*r)))/s**3,s,0,dir='+')==1/(24*r*r)
g=Matrix([a*(t-sin(t)),a*(1-cos(t))])
v=g.diff(t)
assert trigsimp(v.dot(v)-2*a*a*(1-cos(t)))==0
assert integrate(2*a*sin(t/2),(t,0,2*pi))==8*a
y=a*(1+cos(t))
assert trigsimp(1+(2*a-y)/y-2*a/y)==0
for rho in (a,a*cos(t)):
 assert trigsimp(rho**2+diff(rho,t)**2-a*a)==0
assert diff(a*cos(t),t,2).subs(t,0)==-a
x,y,z=symbols('x y z',real=True)
q=Matrix([x,y,z])
U=Matrix([2*x,2*y,2*z]); V=Matrix([1,-1,0]); tangent=U.cross(V)
assert simplify(U.dot(tangent))==simplify(V.dot(tangent))==0
assert limit(t**Rational(3,2)/t,t,0,dir='+')==0
assert limit(t**Rational(3,2)/t**2,t,0,dir='+').is_infinite
p0,p1,f0,f1,psi1,F1=symbols('p0 p1 f0 f1 psi1 F1',real=True)
A=z*p1+psi1;B=z*f1+F1
dzdx=B/(p0*B-f0*A)
dalpha=-f0/(p0*B-f0*A)
assert all(simplify(k)==0 for k in Matrix([[p0,A],[f0,B]])*Matrix([dzdx,dalpha])-Matrix([1,0]))
assert simplify(diff(A/B,z)-(p1*F1-f1*psi1)/B**2)==0
c1=Matrix([psi1,F1,0]);d=Matrix([p0,f0,1]);d1=Matrix([p1,f1,0])
assert simplify(Matrix.hstack(d,c1,d1).det()-(psi1*f1-p1*F1))==0
u=symbols('u', real=True)
X=Matrix([u,u*z,z]);n=X.diff(u).cross(X.diff(z))
assert n==Matrix([z,-1,u])
assert n.diff(z).cross(n)!=Matrix.zeros(3,1)
X=Matrix([z*cos(u),z*sin(u),z]);n=X.diff(u).cross(X.diff(z))
assert simplify(n.diff(z).cross(n))==Matrix.zeros(3,1)
# The second differential under a nonlinear reparametrization contains a first-derivative term.
x_of_t=t**2; f=lambda x:x**3
assert expand(diff(f(x_of_t),t,2))==expand(6*x_of_t*diff(x_of_t,t)**2+3*x_of_t**2*diff(x_of_t,t,2))
# Two-variable finite-difference signs and regular mixed-partial limit.
h,k=symbols('h k',positive=True)
F=lambda x,y:x*x*y**3+x*y
R=F(x+h,y+k)-F(x+h,y)-F(x,y+k)+F(x,y)
assert simplify(limit(limit(R/(h*k),h,0,dir='+'),k,0,dir='+')-diff(F(x,y),x,y))==0
# Uniformly small functions need not have uniformly small derivatives.
ep=symbols('ep',positive=True)
f=ep*sin(x/ep)
assert diff(f,x).subs(x,0)==1
# First three forward differences, checked without differentiating an uncontrolled remainder.
p0=x**5+3*x*x
for n in (1,2,3):
 from sympy import binomial
 q=sum((-1)**(n-j)*binomial(n,j)*p0.subs(x,x+j*h) for j in range(n+1))
 assert simplify(limit(q/h**n,h,0,dir='+')-diff(p0,x,n))==0
print("Arc/chord, cycloid, polar arc, intersection, contact, ruled-surface, chain-rule and finite-difference checks passed.")
