from sympy import symbols,simplify,Matrix,diff,sqrt,sin,cos,integrate,pi,exp,limit
h,x,t=symbols('h x t', real=True)
a,b,c=symbols('a b c',positive=True)
assert simplify(((1+h)+(-1+h))/(1+(-1+h)))==2
assert limit(((h*h+h**3)/(h**3))/(h*h/h**3),h,0)==1
curve=Matrix([a*cos(t),a*sin(t),b*t])
v=curve.diff(t);w=v.diff(t);u=w.diff(t); z=v.cross(w)
assert simplify(v.dot(v))==a*a+b*b
assert simplify(z.dot(z))==a*a*(a*a+b*b)
assert simplify(z.dot(u)/z.dot(z))==b/(a*a+b*b)
f=x*x/4
assert simplify(f-x*diff(f,x)+diff(f,x)**2)==0
l=c*x-c*c
assert simplify(f-l-(x/2-c)**2)==0
R,L=symbols('R L',positive=True)
assert simplify(diff(sin(t),t))==cos(t)
assert integrate((1-cos(t))**3,(t,0,2*pi))==5*pi
assert integrate(2*R*sin(t/2),(t,0,2*pi))==8*R
g=(1+t+t**3)/(1+t)
assert simplify(g-1-t**3/(1+t))==0
assert diff(g,t).subs(t,0)==0
ode=exp(x)*(x+x*x/2)
assert simplify(diff(ode,x,2)-2*diff(ode,x)+ode-exp(x))==0
assert ode.subs(x,0)==0 and diff(ode,x).subs(x,0)==1
assert simplify(t*(L/2-t)-(L**2/16-(t-L/4)**2))==0
print('Exact finite-sum, helix, Clairaut, cycloid, tangent, ODE and area checks passed.')
