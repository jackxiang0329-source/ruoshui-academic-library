import sympy as s
x,t,h,a,b,u=s.symbols('x t h a b u', real=True)
R=s.Rational
checks=[s.series(1-s.cos(h)-2*h/s.pi,h,0,4).removeO()-(-2*h/s.pi+h*h/2),
 s.series(-(1-s.cos(h))-2*h/s.pi,h,0,4).removeO()-(-2*h/s.pi-h*h/2),
 s.factor((1/a-1/b)/(b*b-a*a))-1/(a*b*(a+b)),
 s.diff(s.atan(u/a)/(2*a**3)+u/(2*a*a*(a*a+u*u)),u)-1/(a*a+u*u)**2,
 s.diff(s.log(1+a*t)-t*s.log(1+a),a)/(t*(1-t))-a/((1+a)*(1+a*t)),
 s.integrate(3*t-2,(t,0,1))+R(1,2),
 s.integrate((3*t-2)*t,(t,0,1)),
 s.integrate((3*t-2)*t*t,(t,0,1))-R(1,12)]
count=0
for i,c in enumerate(checks,1):
    assert s.simplify(c)==0,(i,c)
    count+=1
for n in range(2,7):
    P=s.diff(x**n*(x-1)**n,x,n)/s.factorial(n)
    for k in range(n+3):
        want=0 if k<n else s.factorial(k)**2/(s.factorial(k-n)*s.factorial(k+n+1))
        assert s.integrate(x**k*P,(x,0,1))==want,(n,k)
        count+=1
    assert s.integrate(P**2,(x,0,1))==R(1,2*n+1),n
    count+=1
print('PASS',count)
