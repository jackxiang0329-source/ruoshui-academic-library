import sympy as s
checks=0
def eq(a,b):
    global checks
    assert s.simplify(a-b)==0,(a,b)
    checks+=1
x,t,z,p,q,M=s.symbols('x t z p q M', positive=True)
eq(s.limit(s.log(1+x)/x,x,0,dir='+'),1)
eq(s.limit(s.sin(s.log(1+x))/x,x,0,dir='+'),1)
eq(s.limit((s.cos(s.log(1+x))-1)/x,x,0,dir='+'),0)
eq(s.cos(t)**2+s.sin(t)**2,1)
eq((s.cos(t)-2*s.sin(t))**2+(2*s.cos(t)+s.sin(t))**2,5)
eq(-s.cos(t)*s.sin(t),-s.sin(2*t)/2)
eq((s.cos(t)-2*s.sin(t)).subs({t:-s.atan(2)}),s.sqrt(5))
eq((-s.cos(t)*s.sin(t)).subs(t,s.pi/4),-s.Rational(1,2))
T=M*s.exp(-z)
eq(-s.diff(T,z)*T**(-p),T**(1-p))
for Q in [s.Rational(3,2),s.Integer(2),s.Integer(3)]:
    G=(1+z)**(1-Q)/(Q-1)
    eq(-s.diff(G,z),(1+z)**(-Q))
    eq(s.limit(G,z,s.oo),0)
a=s.symbols('a',positive=True)
D=s.exp(-a*z)*(1+z)**(-q)/a
eq(-s.diff(D,z)/(s.exp(-a*z)*(1+z)**(-q)),1+q/(a*(1+z)))
eq(s.limit(1+q/(a*(1+z)),z,s.oo),1)
for A in [s.Rational(1,2),s.Integer(1),s.Integer(2)]:
    eq(s.integrate(s.exp(-A*t),(t,z,s.oo)),s.exp(-A*z)/A)
    eq(s.limit(s.exp(-A*z)*(1+z)**3,z,s.oo),0)
print(f'XZ009/PD071: {checks} exact identities and limits passed')
