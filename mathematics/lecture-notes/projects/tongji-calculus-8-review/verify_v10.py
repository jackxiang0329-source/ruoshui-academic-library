import sympy as s
x,y,z,t,a=s.symbols('x y z t a', real=True);u,v=s.symbols('u v', real=True);checks=[]
def check(name, lhs, rhs):
    assert s.simplify(lhs-rhs)==0, (name,lhs,rhs)
    checks.append(name)
# V10 representative computations; mathematical arguments need separate review.
f=(x*x+y*y)**2+(x*y)**2
check('chain rule second derivative',s.diff(f,x,2),12*x*x+6*y*y)
check('implicit second derivative at y=1',(-6*y/(3*y*y+1)**3).subs(y,1),-s.Rational(3,32))
check('implicit first derivative at y=1',(1/(3*y*y+1)).subs(y,1),s.Rational(1,4))
n=s.Matrix([2,4,6]);m=s.Matrix([1,1,1]);d=s.Matrix([-1,2,-1]);check('intersection tangent orthogonality F',n.dot(d),0);check('intersection tangent orthogonality G',m.dot(d),0)
check('normal section curvature',s.diff(t*t,t,2).subs(t,0),2)
g=s.Matrix([2*s.sqrt(3),4]);e=s.Matrix([2,-s.sqrt(3)])/s.sqrt(7)
check('gradient orthogonality',g.dot(e),0);check('gradient norm',g.norm(),2*s.sqrt(7));check('gradient level', (x*x+4*y*y).subs({x:s.sqrt(3),y:s.Rational(1,2)}),4)
check('log Taylor',s.expand(s.series(s.log(1+t*(x+2*y)),t,0,3).removeO()).subs(t,1),x+2*y-x*x/2-2*x*y-2*y*y)
check('degenerate saddle path',((y-x*x)**2-x**6).subs(y,x*x),-x**6)
check('weighted mean',s.integrate(x*(x+y),(x,0,1),(y,0,1))/s.Rational(1,2),s.Rational(7,6))
check('weighted variance disk',2*s.pi*s.integrate((t*t-s.Rational(1,2))**2*t,(t,0,1)),s.pi/12)
w=1+x;h=1-x/2
check('triangle mass',s.integrate(w*h,(x,0,2)),s.Rational(5,3));check('triangle first moment y axis',s.integrate(x*w*h,(x,0,2)),s.Rational(4,3));check('triangle first moment x axis',s.integrate(w*h*h/2,(x,0,2)),s.Rational(1,2))
check('paraboloid area',2*s.pi*s.integrate(t*s.sqrt(1+4*t*t),(t,0,1)),s.pi*(5*s.sqrt(5)-1)/6)
check('curve x ds',s.integrate(t*s.sqrt(1+4*t*t),(t,0,1)),(5*s.sqrt(5)-1)/12)
check('wire centroid y',s.integrate(a**3*s.sin(t)**2,(t,0,s.pi))/(2*a*a),s.pi*a/4)
check('line work',s.integrate(t,(t,0,1)),s.Rational(1,2));check('parabola work',s.integrate(2*t*t,(t,0,1)),s.Rational(2,3));check('spatial work',s.integrate(t**3+2*t*t+3*t**4,(t,0,1)),s.Rational(91,60))
check('cylinder integral',2*s.pi*a*s.integrate(z*z,(z,0,a)),2*s.pi*a**4/3)
check('sphere cap',2*s.pi*a**3*s.integrate(s.cos(t)*s.sin(t),(t,0,s.pi/3)),3*s.pi*a**3/4)
rad=(x*x+y*y+z*z)**s.Rational(3,2)
check('radial field divergence',sum(s.diff(q/rad,q) for q in (x,y,z)),0)
check('cube divergence integral',s.integrate(2*(x+y+z),(x,0,a),(y,0,a),(z,0,a)),3*a**4)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
