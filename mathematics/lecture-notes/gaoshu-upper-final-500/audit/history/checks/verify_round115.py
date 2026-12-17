import sympy as s
x,a,b,t,p,q,e,M,c=s.symbols('x a b t p q e M c',positive=True)
checks=[s.diff(-x**(-p)*s.cos(x),x)-x**(-p)*s.sin(x)-p*x**(-p-1)*s.cos(x),s.diff(s.log(1/x),x)+1/x,s.expand_trig(s.sin(6*x)*s.cos(x)-s.sin(x)*(1+2*s.cos(2*x)+2*s.cos(4*x)+s.cos(6*x))),s.integrate(1+2*s.cos(2*x)+2*s.cos(4*x)+s.cos(6*x),(x,0,s.pi/2))-s.pi/2,s.diff(s.exp(x)*(x-1)**2,x)-(x*x-1)*s.exp(x),s.diff(s.exp(x)*(x-1)**2,x,2).subs(x,-1)+2/s.E,s.simplify(sum(s.Rational(j,7) for j in range(1,8))/7-s.Rational(4,7)),s.integrate(M/e*t*(e-t),(t,0,e))-M*e**2/6,s.integrate(M*x,(x,0,1/M))-1/(2*M),s.integrate(M*x,(x,0,c/M))-c*c/(2*M)]
for i,z in enumerate(checks,1):
    assert s.simplify(z)==0,(i,z)
    print('PASS',i)
