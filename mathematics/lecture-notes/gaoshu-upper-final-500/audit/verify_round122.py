"""Independently verify the revised XZ013–018 exact identities and coefficients."""
import sympy as s
x,t,u,w,d,m,n=s.symbols('x t u w d m n', real=True)
h=lambda z:z/(1+z*z)
V=w*(1-w)*d*d
K=w*(1-w)*(1-2*w)*d**3
z=-s.log(1-u)-u**2/(2*(1-u))+u**2/12*((1-u)**(-2)-1)+u**4/120*(1-(1-u)**(-4))
checks=[h((m+1)*x)-h(m*x)-x*(1-m*(m+1)*x*x)/((1+m*m*x*x)*(1+(m+1)**2*x*x)),s.series(z,u,0,7).removeO()-u,s.Rational(1,120)*(s.Rational(1,16)-1)+s.Rational(1,128),w*(1-w)*d-(1-w)*w*d,(w*((1-w)*d)**2+(1-w)*(-w*d)**2)-V,(w*((1-w)*d)**3+(1-w)*(-w*d)**3)-K,s.series(s.tan(x)-s.sin(x)-x**3/2-x**5/8,x,0,9).removeO()-s.Rational(13,240)*x**7,s.series(1/(2*n-1)**2,n,s.oo,3).removeO()-1/(4*n*n)]
for i,c in enumerate(checks,1):
    assert s.simplify(c)==0,(i,c)
    print('PASS',i)
