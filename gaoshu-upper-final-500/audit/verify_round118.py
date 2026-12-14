import sympy as s
x,a,b,k,n,z=s.symbols('x a b k n z', real=True)
Y=(a-x/3)*s.exp(-2*x)
q=s.symbols('q', positive=True)
v=s.sinh(q*x+s.asinh(b))
# n odd, exact residue and finite part satisfy the differential identities.
R=4/(s.pi*n)*s.sin(n*x)
Q=(1-s.cos(n*x))/n**2+2*x*s.cos(n*x)/(s.pi*n**2)-3*s.sin(n*x)/(s.pi*n**3)
L=1-s.log(x)
w=x/L
u=1-a*s.atan(x)
y=-s.log(u)
checks=[s.diff(Y,x,2)+s.diff(Y,x)-2*Y-s.exp(-2*x),s.diff(Y,x).subs(x,0)+2*a+s.Rational(1,3),s.diff(v,x,2)-v*s.diff(v,x)**2/(1+v*v),s.diff(R,x,2)+n*n*R,s.diff(Q,x,2)+n*n*Q-1+R,s.diff(w,x)-w/x-(w/x)**2,s.diff(w,x,2)-(1/L**2+2/L**3)/x,s.diff(y,x,2)-s.diff(y,x)**2+2*x*s.diff(y,x)/(1+x*x),s.diff(y,x).subs(x,0)-a]
for j,c in enumerate(checks,1):
    assert s.simplify(c)==0,(j,c)
    print('PASS',j)
# Gaussian tail expansion reciprocal: t = x^{-2}.
t=s.symbols('t')
assert s.series(1/(1-t/2+3*t*t/4),t,0,3).removeO()==1+t/2-t*t/2
print('PASS 10')
