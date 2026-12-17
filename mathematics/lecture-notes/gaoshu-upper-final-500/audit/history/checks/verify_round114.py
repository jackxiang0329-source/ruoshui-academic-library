import sympy as s
x,a,b,u,r,n=s.symbols('x a b u r n',positive=True)
P=(s.atan(u/a)/a-s.atan(u/b)/b)/(b*b-a*a)
L=(s.atan(u/a)+a*u/(a*a+u*u))/(2*a**3)
g=9-36*x+30*x*x
A=(n-1)/(2*n-3); B=3*(n-1)*(n-2)/(2*(2*n-3)*(2*n-5))
checks=[s.diff(P,u)-1/((u*u+a*a)*(u*u+b*b)),s.diff(L,u)-1/(u*u+a*a)**2,s.simplify((x/(1+a*x)-x/(1+a))/(x*(1-x)))-a/((1+a)*(1+a*x)),s.integrate((3*x-2)*x,(x,0,1)),s.integrate((3*x-2)*x*x,(x,0,1))-s.Rational(1,12),s.diff(s.log(1+x),x,2).subs(x,1)+s.Rational(1,4),s.Rational(3,8)-3*A/2+B-9/(8*(2*n-3)*(2*n-5)),s.integrate(g,(x,0,1))-1,s.integrate(x*g,(x,0,1)),s.integrate(x*x*g,(x,0,1)),s.integrate(g*g,(x,0,1))-9]
for i,z in enumerate(checks,1):
    assert s.simplify(z)==0,(i,z)
    print('PASS',i)
