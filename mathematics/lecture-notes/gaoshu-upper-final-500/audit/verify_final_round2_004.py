"""PD069/TK083: exact finite regression, not a replacement for proofs."""
import sympy as s
x,t,a,p,K=s.symbols('x t a p K', positive=True)
X=3*a*t/(1+t**3)
count=0
def check(expr):
    global count
    assert s.simplify(expr)==0, expr
    count+=1
for q in (s.Rational(1),s.Rational(3,2),s.Rational(2),s.Rational(7,3),s.Rational(5),s.Rational(9)):
    c=q/(q+1)
    A=K*x**q/q
    B=K*x**(q+1)/(q+1)
    check(B-c*x*A)
    check((1-c)*x*s.diff(A,x)-c*A)
    check((2*c-1)/(1-c)-(q-1))
check(s.diff(t*X**4,t)-X**4-4*t*X**3*s.diff(X,t))
check(s.diff(t**2*X**4,t)-2*t*X**4-4*t**2*X**3*s.diff(X,t))
for e in (1,2):
    for lim in (0,s.oo):
        check(s.limit(t**e*X**4,t,lim))
check(s.diff(t**5/(1+t**3)**3,t)-(5*t**4/(1+t**3)**3-9*t**7/(1+t**3)**4))
check(s.integrate(t**5/(1+t**3)**4,(t,0,s.oo))-s.Rational(1,18))
check(s.integrate(t**4/(1+t**3)**4,(t,0,s.oo))-8*s.pi/(243*s.sqrt(3)))
print(f'{count} exact assertions passed; general validity follows from analytic proofs.')
