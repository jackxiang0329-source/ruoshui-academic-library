import sympy as s
x,u,p=s.symbols('x u p', positive=True)
# For the trigonometric identities, x is restricted to (-pi/2,pi/2).
sec=1/s.cos(x)
I7=sec**5*s.tan(x)/6+5*sec**3*s.tan(x)/24+5*sec*s.tan(x)/16+5*s.log(sec+s.tan(x))/16
A=-(p*s.log(u)+1)/(p**2*u**p)
v=s.sqrt(x*x-1)/x
J=2-v-1/v
# the radical check assumes x>1; simplification is algebraic.
K=(3*s.asin(x)-x*s.sqrt(1-x*x)*(3+2*x*x))/8
z,h=s.symbols('z h',real=True)
checks=[s.trigsimp(s.diff(I7,x)-sec**7),s.diff(A,u)-s.log(u)/u**(p+1),s.diff(J,x)-1/(x*x*(x*x-1)**s.Rational(3,2)),s.diff(K,x)-x**4/s.sqrt(1-x*x),s.limit(x**4*J,x,s.oo)+s.Rational(1,4),s.diff(1-s.cos(z)-2*z/s.pi,z)-(s.sin(z)-2/s.pi),s.expand((z+2*h)**2-2*(z+h)**2+z**2)-2*h*h]
for i,c in enumerate(checks,1):
    assert s.simplify(c)==0,(i,c)
    print('PASS',i)
