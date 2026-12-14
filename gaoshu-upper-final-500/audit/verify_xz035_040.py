import sympy as s
t,h,u,w,a,b,d,x=s.symbols('t h u w a b d x',real=True)
X=t**3-3*t; Y=t**4-2*t**2
P=t**5-5*t**3+a*t
F=x**4-4*a*x**3+6*x*x
G=s.atan(x+h)-s.atan(x)
R=b+s.sqrt(1+b*b)
H=w+w**3/60+w**5/1400
checks=[s.diff(X,t)*s.diff(Y,t,2)-s.diff(Y,t)*s.diff(X,t,2)-12*(t*t-1)**2,
 s.diff(X,t,2)*s.diff(Y,t,3)-s.diff(Y,t,2)*s.diff(X,t,3)-24*(3*t*t+1),
 s.diff(G,x,2).subs(x,-h/2)+2*h/(1+h*h/4)**2,
 s.series(H-s.sin(H)-w**3/6,w,0,9).removeO(),
 s.diff(H,w)-(1+w*w/20+w**4/280),
 s.expand(P.subs(a,5*u*(3-u)).subs(t,s.sqrt(u)))-2*u**s.Rational(3,2)*(5-2*u),
 s.diff(2*s.sqrt(1+b*b)-2*b*s.log(R),b,2)+2/s.sqrt(1+b*b),
 s.series(2*s.sqrt(1+b*b)-2*b*s.log(R),b,0,6).removeO()-(2-b*b+b**4/12),
 s.expand(F.subs(x,a+d)-F.subs(x,a-d)-2*d*s.diff(F,x).subs(x,a)),
 s.expand(s.expand(s.diff(F,x).subs(x,a+d)-s.diff(F,x).subs(x,a-d)).subs(a*a,d*d+1)+16*d**3)]
for i,expr in enumerate(checks,1):
 assert s.simplify(expr)==0,(i,expr)
 print('PASS',i)
