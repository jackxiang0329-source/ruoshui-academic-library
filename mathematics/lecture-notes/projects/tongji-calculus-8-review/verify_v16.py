import sympy as s
x,t,n=s.symbols('x t n', real=True)
a,b,R=s.symbols('a b R', positive=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
check('cube difference limit',s.limit((n+1)**3/((n+1)**4-n**4),n,s.oo),s.Rational(1,4))
check('square difference limit',s.limit((n+1)**2/((n+1)**3-n**3),n,s.oo),s.Rational(1,3))
check('harmonic logarithmic limit',s.limit(1/((n+1)*s.log(1+1/n)),n,s.oo),1)
N=lambda z:(z+5/z)/2
check('Newton first iterate',N(s.Integer(3)),s.Rational(7,3))
check('Newton second iterate',N(s.Rational(7,3)),s.Rational(47,21))
check('Newton square residual',s.Rational(47,21)**2-5,s.Rational(4,441))
f=x**3+x-1
N=lambda z:z-f.subs(x,z)/s.diff(f,x).subs(x,z)
check('cubic Newton first',N(1),s.Rational(3,4))
check('cubic Newton second',N(s.Rational(3,4)),s.Rational(59,86))
f=(x-2)**3
check('multiple root error',x-f/s.diff(f,x)-2,2*(x-2)/3)
f=x**3-2*x+2
N=lambda z:z-f.subs(x,z)/s.diff(f,x).subs(x,z)
check('cycle zero',N(0),1)
check('cycle one',N(1),0)
check('sine tail bound integral',s.integrate(x**-2,(x,R,s.oo)),1/R)
check('cosine phase tail bound',s.integrate(x**(-s.Rational(3,2))/4,(x,R**2,s.oo)),1/(2*R))
P=s.Matrix([2,1,3]);v=s.Matrix([1,2,2]);H=P-(v.dot(P)-1)/v.dot(v)*v
check('plane projection',H.dot(v),1)
check('reflection distance squared',(P-H).dot(P-H),9)
check('reflection coordinates',(2*H-P-s.Matrix([0,-3,-1])).norm(),0)
A=s.Matrix([1,0,2]);B=s.Matrix([3,2,-1]);Q=A+s.Rational(2,3)*(B-A)
check('reflection path plane',Q[2],0)
check('reflection path length squared',(B-A).dot(B-A),17)
check('ellipse area',s.integrate(a*b/2,(t,0,2*s.pi)),s.pi*a*b)
check('curved region area',1+s.integrate(2*x*x,(x,1,0)),s.Rational(1,3))
check('curved region moment x',s.Rational(1,2)+s.integrate(x**3,(x,1,0)),s.Rational(1,4))
check('curved region moment y',s.integrate(x**4/2,(x,0,1)),s.Rational(1,10))
check('paraboloid flux',2*s.pi*s.integrate((2*x*x+1)*x,(x,0,2)),20*s.pi)
check('paraboloid volume',2*s.pi*s.integrate((4-x*x)*x,(x,0,2)),8*s.pi)
check('Fourier coefficient plus',s.integrate(s.cos(3*x)*s.exp(-3*s.I*x),(x,-s.pi,s.pi))/(2*s.pi),s.Rational(1,2))
check('Fourier coefficient other',s.integrate(s.cos(3*x)*s.exp(-2*s.I*x),(x,-s.pi,s.pi))/(2*s.pi),0)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
