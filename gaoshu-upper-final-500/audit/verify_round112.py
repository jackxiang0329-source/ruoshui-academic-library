import sympy as s
x,b,d,a=s.symbols('x b d a',positive=True)
m,j=s.symbols('m j',integer=True,positive=True)
f=s.exp(x)-1-x-x**2/2-x**3/6
checks=[s.diff(f,x,2)-(s.exp(x)-1-x),s.limit((f-x**4/24)/x**5,x,0)-s.Rational(1,120),s.diff(x**m/(m*(1+x)**m),x)-x**(m-1)/(1+x)**(m+1),s.diff(x**(2*j-1)/(1+x*x)**(m-1),x)-((2*j-1)*x**(2*j-2)+(2*j-2*m+1)*x**(2*j))/(1+x*x)**m,s.simplify((1+a*x)/(1+1/(a*x))-a*x),s.diff(2*s.pi/s.sqrt(a*a-b*b),a,2)/2-s.pi*(2*a*a+b*b)/(a*a-b*b)**s.Rational(5,2),s.diff(s.pi*(3*b*b+4*b*d+2*d*d)/(2*b+d)**s.Rational(5,2),d).subs(d,0)-s.pi/(2**s.Rational(9,2)*b**s.Rational(3,2))]
for i,z in enumerate(checks,1):
    assert s.simplify(z)==0,(i,z)
    print('PASS',i)
