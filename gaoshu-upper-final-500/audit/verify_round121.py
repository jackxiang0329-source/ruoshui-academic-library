"""XZ099: derivative reduction, initial values, residual and scale checks."""
import sympy as s
x,t,b=s.symbols('x t b', real=True)
y=1+b*x-2*s.Integral((x-t)*s.exp(t*t),(t,0,x))
dy=s.diff(y,x)
ddy=s.diff(y,x,2)
D=s.exp(x*x)/x**2
A=s.exp(x*x)/(2*x)
checks=[y.subs(x,0)-1,dy.subs(x,0)-b,ddy+2*s.exp(x*x),s.diff(ddy,x)-2*x*ddy,s.diff(ddy-2*x*dy+2*y,x),(ddy-2*x*dy+2*y).subs(x,0),s.limit(s.exp(x*x)/s.diff(A,x),x,s.oo)-1,s.limit((-s.exp(x*x)/x)/s.diff(D,x),x,s.oo)+s.Rational(1,2)]
for i,z in enumerate(checks,1):
    assert s.simplify(z.doit())==0,(i,z)
    print('PASS',i)
