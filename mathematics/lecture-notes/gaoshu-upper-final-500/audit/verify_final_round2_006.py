"""Exact symbolic regression for JS051 and JS060; analytic proofs remain primary."""
import sympy as s
x=s.symbols('x', positive=True)
a,b=s.symbols('a b', real=True)
count=0
def check(expr):
    global count
    assert s.simplify(expr)==0, expr
    count+=1
u=x/s.sqrt(1+x*x)
P=u+(a-1)*u**3/3
check(s.diff(P,x)-(1+a*x*x)/(1+x*x)**s.Rational(5,2))
check(s.limit(x*(1+a*x*x+b*x**4)/(1+x*x)**s.Rational(5,2),x,s.oo)-b)
check(s.limit(P,x,s.oo)-(a+2)/3)
F=P.subs(a,-2)
check(F-x/(1+x*x)**s.Rational(3,2))
check(F.subs(x,1/s.sqrt(2))-2/(3*s.sqrt(3)))
check(s.diff(F,x).subs(x,1/s.sqrt(2)))
check(s.limit(x*x*F,x,s.oo)-1)
N=s.log(x)-(x-1)+(x-1)**2/2
H=s.log(x)/2-N/(2*(x-1)**2)
check(s.diff(N,x)-(x-1)**2/x)
check(s.diff(H,x)-N/(x-1)**3)
check(s.limit(N/(x-1)**3,x,1)-s.Rational(1,3))
check(s.limit(H,x,1))
check(s.limit(H/(x-1),x,1)-s.Rational(1,3))
check(s.limit(H,x,0,dir='+')+s.Rational(3,4))
check(s.limit(H-s.log(x)/2,x,s.oo)+s.Rational(1,4))
print(f'{count} exact assertions passed; general validity follows from analytic proofs.')
