from sympy import Matrix,Rational,Symbol,symbols,sqrt,diff,integrate,cosh,sinh,simplify,expand,cancel,discriminant,cos,sin,Function
a,x=symbols('a x',positive=True)
y=a*(cosh(x/a)-1)
assert simplify(diff(y,x,2)**2-(1+diff(y,x)**2)/a**2)==0
assert diff(y,x).subs(x,0)==0 and diff(y,x,2)>0
r,R=symbols('r R',positive=True)
u=Symbol('u')
D=sqrt(r*r+R*R-2*r*R*u)
assert simplify(diff(-D/(r*R),u)-1/D)==0
assert (3+2-abs(3-2))==4 and (1+2-abs(1-2))==2
z=Symbol('z')
for n in range(1,12):
 assert cancel(sum(z**i for i in range(n))*(1-z)-(1-z**n))==0
 assert cancel(-sum(z**(-i) for i in range(1,n+1))*(1-z)-(1-z**(-n)))==0
b,h,F,S=symbols('b h F S',positive=True)
t=Symbol('t')
I=integrate(b*t*t,(t,-h/2,h/2))
assert simplify(I-b*h**3/12)==0
assert simplify((F*x*h/2/I).subs(h,sqrt(6*F*x/(b*S)))-S)==0
R,r,c,u,v=symbols('R r c u v',real=True)
p=(u*u+v*v+c*c)**2-4*(c*c*u*u+R*R*v*v)
q=(u*u+(v-r)**2-R*R)*(u*u+(v+r)**2-R*R)
assert expand(p-q).subs(c*c,R*R-r*r).expand()==0
x,d,e,y=symbols('x d e y',real=True)
p=x*x+y*y-e*e*(x-d)**2
assert expand(discriminant(p,x)/4)==expand(e*e*d*d-(1-e*e)*y*y)
points=[(1,0),(-1,0),(0,1),(0,-1)]
for fifth,ans in [((Rational(3,5),Rational(4,5)),Matrix([-1,0,-1,0,0,1])),((0,0),Matrix([0,1,0,0,0,0]))]:
 A=Matrix([[u*u,u*v,v*v,u,v,1] for u,v in points+[fifth]])
 assert A.rank()==5 and A*ans==Matrix.zeros(5,1)
t,w=symbols('t w',real=True); r=Function('r')(t); x=r*cos(w*t); y=r*sin(w*t)
assert simplify((x*diff(y,t)-y*diff(x,t))/2-r**2*w/2)==0
omega=Matrix([0,0,2]); U=Matrix([2,0,3]); r0=omega.cross(U)/omega.dot(omega)
assert r0==Matrix([0,1,0]) and U+omega.cross(r0)==Matrix([0,0,3])
assert (Rational(5,4)-Rational(3,2))*Rational(1,5)==-Rational(1,20)
v=Symbol('v',real=True); m,k,L,g=symbols('m k L g',positive=True)
theta=Symbol('theta',real=True)
acc=(-m*g*sin(theta)-k*L**2*abs(v)*v)/(m*L)
assert simplify(m*L**2*v*acc+m*g*L*sin(theta)*v+k*L**3*abs(v)**3)==0
print('Ms 224: exact symbolic checks passed.')
