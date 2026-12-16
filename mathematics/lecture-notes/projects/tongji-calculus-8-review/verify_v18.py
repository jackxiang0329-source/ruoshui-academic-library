import sympy as s
x,c=s.symbols('x c',real=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify((lhs-rhs).rewrite(s.exp))==0,(name,lhs,rhs)
    checks.append(name)
check('positive weight mass',s.integrate(1+x,(x,0,1)),s.Rational(3,2))
check('weighted first moment',s.integrate((1+x)*x*x,(x,0,1)),s.Rational(7,12))
J=s.integrate((1+x)*(x*x-c)**2,(x,0,1))
check('weighted square completion',J,s.Rational(3,2)*(c-s.Rational(7,18))**2+s.Rational(151,1080))
check('signed weight mass',s.integrate(3*x-1,(x,0,1)),s.Rational(1,2))
check('signed weight negative square',s.integrate((3*x-1)*(1-x)**2,(x,0,1)),-s.Rational(1,12))
check('reciprocal integral',s.integrate(1/(1+2*x),(x,0,1)),s.log(3)/2)
check('constant approximation',s.integrate((x-c)**2,(x,0,1)),(c-s.Rational(1,2))**2+s.Rational(1,12))
check('pulse constant coefficient',s.integrate(1,(x,-s.pi/3,s.pi/3))/s.pi,s.Rational(2,3))
for n in range(1,4):
    check('pulse cosine coefficient '+str(n),s.integrate(s.cos(n*x),(x,-s.pi/3,s.pi/3))/s.pi,2*s.sin(n*s.pi/3)/(n*s.pi))
    check('pulse sine coefficient '+str(n),s.integrate(s.sin(n*x),(x,-s.pi/3,s.pi/3))/s.pi,0)
for n in range(1,4):
    a=2*(-1)**n*s.sinh(s.pi)/(s.pi*(1+n*n))
    check('exponential cosine coefficient '+str(n),s.integrate(s.exp(x)*s.cos(n*x),(x,-s.pi,s.pi))/s.pi,a)
    check('exponential sine coefficient '+str(n),s.integrate(s.exp(x)*s.sin(n*x),(x,-s.pi,s.pi))/s.pi,-n*a)
check('exponential constant term',s.integrate(s.exp(x),(x,-s.pi,s.pi))/(2*s.pi),s.sinh(s.pi)/s.pi)
A,B,C,h,k=s.symbols('A B C h k',real=True)
check('Hessian square completion',A*h*h+2*B*h*k+C*k*k,A*(h+B*k/A)**2+(A*C-B*B)*k*k/A)
check('zero-leading Hessian positive direction',(2*B*h+C).subs(h,(1-C)/(2*B)),1)
check('zero-leading Hessian negative direction',(2*B*h+C).subs(h,(-1-C)/(2*B)),-1)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
