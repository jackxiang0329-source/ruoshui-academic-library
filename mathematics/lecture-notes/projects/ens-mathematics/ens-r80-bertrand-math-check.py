from sympy import Matrix, symbols, simplify, sqrt, integrate, limit, Rational, diff, sin, cos, Abs
h,R,a,L,k=symbols('h R a L k',positive=True)
circle=R-sqrt(R**2-h**2)
assert limit(circle/h**2,h,0,dir='+')==1/(2*R)
assert limit(2*sin(h/2)/h,h,0,dir='+')==1
t=symbols('t',real=True)
M=Matrix([R*cos(t),R*sin(t)])
T=Matrix([-sin(t),cos(t)])
O=Matrix([a,0])
P=M+(O-M).dot(T)*T
assert simplify(P.diff(t).dot(P.diff(t))-(O-M).dot(O-M))==0
v=Matrix([h,0,h**2]);w=Matrix([2*h,h**3,4*h**2])
normal=v.cross(w)
assert normal==Matrix([-h**5,-2*h**3,h**4])
assert normal.applyfunc(lambda x:limit(x/h**3,h,0,dir='+'))==Matrix([0,-2,0])
u=Matrix([a,2*a,3*a]);n=Matrix([0,0,1]);p=u.dot(n)*n
assert simplify(p.dot(p-u))==0
q=a*a*n/u.dot(n)
assert u.dot(q)==a*a
x,y,z=symbols('x y z',real=True)
U=x+y+z; V=y*z
J=Matrix([x,U,V]).jacobian([x,y,z])
assert J.det()==y-z
F=x*x*U*V
assert diff(F,x)-2*x*U*V==x*x*y*z
A=x*x*y+y*y
lin=h*diff(A,x)+k*diff(A,y)
rem=simplify(A.subs({x:x+h,y:y+k},simultaneous=True)-A-lin)
assert simplify(rem-(2*x*h*k+h*h*y+h*h*k+k*k))==0
g= h*k/sqrt(h*h+k*k)
assert simplify(g.subs(k,h)/(sqrt(2)*h))==Rational(1,2)
r=symbols('r',positive=True)
assert limit(r**Rational(3,2)/r,r,0,dir='+')==0
assert limit(r**Rational(3,2)/r**2,r,0,dir='+').is_infinite
Fin=lambda a,b:a*b+a*a
U=sin(t);V=cos(t)
assert simplify(diff(Fin(U,V),t)-((V+2*U)*diff(U,t)+U*diff(V,t)))==0
# Verify Cramer's rule for the implicit coordinate pair.
Fu,Fv,Gu,Gv,Fx,Gx=symbols('Fu Fv Gu Gv Fx Gx',real=True)
D=Fu*Gv-Fv*Gu
dx=Matrix([(Fv*Gx-Fx*Gv)/D,(Fx*Gu-Fu*Gx)/D])
assert all(simplify(i)==0 for i in Matrix([[Fu,Fv],[Gu,Gv]])*dx+Matrix([Fx,Gx]))
# A rectangular-strip discrepancy of order |h|^(3/2), not O(h^2).
area=integrate(sqrt(t),(t,0,h))
assert simplify(area-2*h**Rational(3,2)/3)==0
assert limit(area/h,h,0,dir='+')==0 and limit(area/h**2,h,0,dir='+').is_infinite
print("Ms 217: osculating circle, spherical chord, pedal, secant-plane degeneration, polarity, fixed-variable change, total differential and chain-rule checks passed.")
