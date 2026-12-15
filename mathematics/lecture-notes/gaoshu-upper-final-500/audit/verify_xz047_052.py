import sympy as s
v,x,h,u,q,t,d,w=s.symbols('v x h u q t d w', real=True)
R=s.Rational
B=lambda x:s.log(1+x*x)-2*x*x/(1+x*x)
checks=[
 s.series((1+v)*s.log(1+v)-v,v,0,4).removeO()-(v*v/2-v**3/6),
 s.series(1-1/(1+w+w*w/6),w,0,3).removeO()-(w-5*w*w/6),
 s.factor(t+4/t-4)-(t-2)**2/t,
 s.series(x+1/x+4/(x+1/x)-4,x,1,5).removeO()-(x-1)**4/2,
 s.series(B(1+h)-B(1),h,0,4).removeO()-(h*h/2-h**3/6),
 s.integrate(t-q,(t,0,1))+2*s.integrate(t-q,(t,q,1))-q-(q*q-4*q+R(3,2)),
 s.integrate(t-q,(t,0,1))+2*s.integrate(t-q,(t,0,q))-q-(R(1,2)-2*q-q*q),
 (q*q-4*q+R(3,2)).subs(q,2-s.sqrt(10)/2),
 (R(1,2)-2*q-q*q).subs(q,s.sqrt(6)/2-1),
 s.series((1+4*u/3)**(-R(3,4)),u,0,2).removeO()-(1-u)]
for i,c in enumerate(checks,1):
 assert s.simplify(c)==0,(i,c)
 print('PASS',i)
