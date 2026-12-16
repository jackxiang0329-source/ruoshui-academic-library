import sympy as s
x,t=s.symbols('x t', real=True)
checks=0
for f in [1,1+t,2+t**2,1+(t-1)**2]:
    f=s.sympify(f)
    A=s.integrate((x-t)*f,(t,0,x)); B=s.integrate((t-x)**2*f,(t,x,1))
    for lhs,rhs in [(s.diff(A,x),s.integrate(f,(t,0,x))), (s.diff(B,x),-2*s.integrate((t-x)*f,(t,x,1))), (s.limit(A/x**2,x,0),f.subs(t,0)/2),(s.limit(B/(1-x)**3,x,1),f.subs(t,1)/3),(s.limit(x*(s.diff(A,x)/A-s.diff(B,x)/B),x,0),2),(s.limit((1-x)*(s.diff(A,x)/A-s.diff(B,x)/B),x,1),3)]:
        assert s.simplify(lhs-rhs)==0,(f,lhs,rhs)
        checks+=1
print(f'PD083: {checks} exact polynomial identities/limits passed')
