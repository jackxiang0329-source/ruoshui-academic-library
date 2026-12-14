import sympy as s
x,c,u,d,t,z,k,a,m,v=s.symbols('x c u d t z k a m v', positive=True)
U=u*u-d*d/4; L=-d*d/2+d*u
q=[-s.I/2,s.Rational(1,4),-s.Rational(1,4)+s.I/8,-s.Rational(1,16)-3*s.I/8]
Q=sum(qj/x**j for j,qj in enumerate(q,1))
checks=[s.integrate(2*(c-x)*(x-x**3),(x,0,1))-(c/2-s.Rational(4,15)),s.expand(v**3-3*m*m*v+2*m**3-(v-m)**2*(v+2*m)),2*s.integrate(U-L,(u,0,d/2))-d**3/12,s.integrate(L**2-U**2,(u,0,d/2))-d**5/40,s.integrate(4*(1-z*z),(z,0,a))-4*(a-a**3/3),s.diff((1-2*x),x)+2,s.simplify(s.diff(k*(1+c*s.exp(2*k*x))/(1-c*s.exp(2*k*x)),x)-(k*(1+c*s.exp(2*k*x))/(1-c*s.exp(2*k*x)))**2+k*k)]
res=s.expand(s.diff(Q,x)+(1+2*s.I*x)*Q-1)
checks.extend([res.coeff(x,-j) for j in range(4)])
for i,val in enumerate(checks,1):
    assert s.simplify(val)==0,(i,val)
    print('PASS',i)
