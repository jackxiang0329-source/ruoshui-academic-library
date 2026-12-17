import sympy as s
h,w,x,u,t,a,K,H,m=s.symbols('h w x u t a K H m', positive=True)
R=s.Rational
checks=[s.series((1+h)*s.exp(-h),h,0,4).removeO()-(1-h*h/2+h**3/3),
 s.series((1+w+w*w/3)*s.exp(-w-w*w/3),w,0,4).removeO()-(1-w*w/2),
 s.series((1-w+w*w/3)*s.exp(w-w*w/3),w,0,4).removeO()-(1-w*w/2),
 2*s.integrate(H-2*K*t,(t,0,H/(2*K)))-H*H/(2*K),
 s.integrate((1-t)**3,(t,0,1))/6-R(1,24),
 s.integrate(t*(1-t)**3,(t,0,1))/6-R(1,120),
 s.diff(x**m/(m*(1+x)**m),x)-x**(m-1)/(1+x)**(m+1),
 s.diff(x/(1+x*x)**(m-1),x)-(1-(2*m-3)*x*x)/(1+x*x)**m,
 s.series(s.log(1+a*x)/x,x,0,3).removeO()-(a-a*a*x/2+a**3*x*x/3),
 s.log(1+a*x)-s.log(1+1/(a*x))-s.log(a*x)]
for i,c in enumerate(checks,1):
    assert s.simplify(s.expand_log(c,force=True))==0,(i,c)
    print('PASS',i)
