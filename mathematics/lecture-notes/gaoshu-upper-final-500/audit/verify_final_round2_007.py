"""Exact polynomial regression for PD034 and PD043; not a substitute for proof."""
import sympy as s
x=s.symbols('x', real=True)
count=0
def check(expr):
    global count
    assert s.simplify(expr)==0, expr
    count+=1
f=x+x*x; g=x-x*x
check(f.subs(x,0)-g.subs(x,0))
check(s.diff(f-g,x).subs(x,0))
check(s.diff(f-g,x,2).subs(x,0)-4)
check(f-g-2*x*x)
check(s.diff(f,x,2)-2)
k=s.symbols('k', positive=True)
u=x*x-k*x**3
H=x*s.diff(u,x)-u
check(H-x*x*(1-2*k*x))
check(s.diff(H,x)-x*s.diff(u,x,2))
check(s.diff(u,x,2).subs(x,1/(3*k)))
for K in (s.Rational(2,5),s.Rational(1,2),s.Integer(1)):
    check(H.subs({x:1,k:K})-(1-2*K))
    check(H.subs({x:1/(2*K),k:K}))
print(f'{count} exact assertions passed; general validity follows from analytic proofs.')
