import sympy as s
x,t,a,b,L,h,d,m,v=s.symbols('x t a b L h d m v', real=True)
R=s.Rational
F=lambda x:x**3+3*x*x+3*x
checks=[s.expand(F(m+d/2)-F(m-d/2)-d*(3*(m+1)**2+d*d/4)),
s.series(s.sin(x)/x,x,0,5).removeO()-(1-x*x/6+x**4/120),
s.series(x/((1+x*x)*s.atan(x)),x,0,5).removeO()-(1-R(2,3)*x*x+R(26,45)*x**4),
s.series((1-x)*s.log(1-x),x,0,4).removeO()-(-x+x*x/2+x**3/6),
s.series(d/(s.exp(d)-1),d,0,5).removeO()-(1-d/2+d*d/12-d**4/720),
s.series(d/(s.exp(d)-1)-s.log(d/(s.exp(d)-1))-1,d,0,5).removeO()-(d*d/8-d**4/576),
s.expand((t-1)**2/t-(t+1/t-2))]
r1,r2,r3,lam=s.symbols('r1 r2 r3 lam', nonzero=True)
P=(x-r1)*(x-r2)*(x-r3); Q=s.Poly(P-s.diff(P,x)/lam,x)
S=r1+r2+r3; S2=r1*r1+r2*r2+r3*r3
checks.extend([-Q.nth(2)-S-3/lam,Q.nth(2)**2-2*Q.nth(1)-S2-2*S/lam-9/lam**2])
for i,c in enumerate(checks,1):
 assert s.simplify(c)==0,(i,c)
 print('PASS',i)
