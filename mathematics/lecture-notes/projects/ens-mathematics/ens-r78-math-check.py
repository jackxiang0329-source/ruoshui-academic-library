from sympy import (symbols, sin, cos, pi, integrate, simplify, sqrt, diff, exp, series, expand,
                   Matrix, Rational, I, oo, gamma, beta)
t,a,b,c,R = symbols('t a b c R', positive=True)
x=a*(t-sin(t)); y=a*(1-cos(t))
assert integrate(y*diff(x,t),(t,0,2*pi))==3*pi*a**2
z=symbols('z', real=True)
assert integrate(pi*a*b*(1-z**2/c**2),(z,-c,c))==4*pi*a*b*c/3
k0=symbols('k0', positive=True)
assert simplify(k0**2*(1-Rational(3,2)**2*Rational(4,5)**2)+ (k0*sqrt(11)/5)**2)==0
A=1+exp(I*t)+exp(3*I*t)
assert simplify(expand(A*A.conjugate(),complex=True).expand(trig=True)-(3+2*cos(t)+2*cos(2*t)+2*cos(3*t)))==0
assert A.subs(t,pi)==-1
for z0 in [(-1+I*sqrt(3))/2,(-1-I*sqrt(3))/2]:
 assert simplify(z0**3-1)==0 and simplify(1+z0+z0**3)!=0
N,L,v,j=symbols('N L v j',positive=True)
f=lambda j:(2*j-1)*v/(4*N*L)
assert simplify(2*N*L*(f(j+1)-f(j))-v)==0
r,q=symbols('r q',positive=True)
assert Matrix([r*q,r*(1-q)]).jacobian([r,q]).det()==-r
assert simplify(beta(2,3)-gamma(2)*gamma(3)/gamma(5))==0
assert integrate(sin(t)**2,(t,0,R)).expand(trig=True).simplify()==(R/2-sin(2*R)/4).expand(trig=True).simplify()
u,e=symbols('u e',real=True)
c3=sin(u)*cos(u)**2-sin(u)**3/2
h=e*sin(u)+e**2*sin(u)*cos(u)+e**3*c3
assert simplify(series(h-e*sin(u+h),e,0,4).removeO())==0
assert simplify(diff(sin(u)**3,u,2)/6-c3)==0
y=-z*z/4
assert simplify(y-z*diff(y,z)-diff(y,z)**2)==0
A,B=symbols('A B',real=True)
y=(A+B*z)*exp(z)+z+2
assert simplify(diff(y,z,2)-2*diff(y,z)+y-z)==0
assert diff(z**3,z,2).subs(z,0)==diff(z**4,z,2).subs(z,0)==0
assert diff(z**3,z,2).subs(z,-1)<0<diff(z**3,z,2).subs(z,1)
assert diff(z**4,z,2).subs(z,-1)>0 and diff(z**4,z,2).subs(z,1)>0
print('Optics and calculus symbolic cases PASS')
