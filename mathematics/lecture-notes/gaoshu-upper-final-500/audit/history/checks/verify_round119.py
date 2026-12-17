import sympy as s
x,h,a,l,r,k,c=s.symbols('x h a l r k c', real=True)
y=1/(1-s.exp(-h))
z=x*s.sin(x)+s.cos(x)*s.log(s.cos(x))
A=(l-k*c)/(1-k); B=(r-k*c)/(1-k)
checks=[s.diff(y,h)-y+y*y,s.limit(y-1/h,h,0,dir='+')-s.Rational(1,2),s.diff(z,x,2)+z-1/s.cos(x),z.subs(x,0),s.diff(z,x).subs(x,0),s.limit(z,x,s.pi/2,dir='-')-s.pi/2,s.diff((x-a)**3,x)-3*(x-a)**2,A+(c-A)*k-l,B+(c-B)*k-r]
for i,v in enumerate(checks,1):
    assert s.simplify(v)==0,(i,v)
    print('PASS',i)
