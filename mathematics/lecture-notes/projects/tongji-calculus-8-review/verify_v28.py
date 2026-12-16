import sympy as s
x,y,r,phi,theta=s.symbols('x y r phi theta',positive=True)
a,b,k=s.symbols('a b k',positive=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
check('annulus mass',2*s.pi*k*s.integrate(r**3,(r,a,b)),s.pi*k*(b**4-a**4)/2)
check('annulus inertia',2*s.pi*k*s.integrate(r**5,(r,a,b)),s.pi*k*(b**6-a**6)/3)
check('upper shell first moment',2*s.pi*s.integrate(r**3,(r,a,b))*s.integrate(s.cos(phi)*s.sin(phi),(phi,0,s.pi/2)),s.pi*(b**4-a**4)/4)
lo=(1-s.sqrt(1-4*y))/2
hi=(1+s.sqrt(1-4*y))/2
check('left root',lo*(1-lo),y)
check('right root',hi*(1-hi),y)
check('disconnected slices area',s.integrate(lo+1-hi,(y,0,s.Rational(1,4))),s.Rational(1,12))
check('original region area',s.integrate(s.Rational(1,4)-x*(1-x),(x,0,1)),s.Rational(1,12))
check('right semicircle moment',s.integrate(s.cos(theta),(theta,-s.pi/2,s.pi/2))*s.integrate(r*r,(r,0,1)),s.Rational(2,3))
check('tetrahedron first moment',s.integrate(x*(1-x)**2/2,(x,0,1)),s.Rational(1,24))
check('tetrahedron centroid',s.Rational(1,24)/s.Rational(1,6),s.Rational(1,4))
check('polar double covering',s.integrate(r,(r,0,1))*s.integrate(1,(theta,0,4*s.pi)),2*s.pi)
f=(x*x-y*y)/(x*x+y*y)**2
check('first primitive',s.diff(y/(x*x+y*y),y),f)
check('second primitive',s.diff(-x/(x*x+y*y),x),f)
check('first iterated integral',s.integrate(1/(1+x*x),(x,0,1)),s.pi/4)
check('second iterated integral',s.integrate(-1/(1+y*y),(y,0,1)),-s.pi/4)
check('absolute angular integral',s.integrate(s.cos(2*theta),(theta,0,s.pi/4))-s.integrate(s.cos(2*theta),(theta,s.pi/4,s.pi/2)),1)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
