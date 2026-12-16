import sympy as s
D,R,r,t=s.symbols('d R r t',positive=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
a=(D**2+R**2-r**2)/(2*D)
rho2=R**2-a**2
check('sphere radical plane',a*a-(a-D)**2,R*R-r*r)
check('sphere radius factorization',4*D**2*rho2,((R+r)**2-D**2)*(D**2-(R-r)**2))
check('sphere second equation',(a-D)**2+rho2,r*r)
for name,values,expected_a,expected_rho2 in [('intersecting',(2,3,s.sqrt(5)),2,5),('internal tangent',(2,5,3),5,0),('external tangent',(4,2,2),2,0),('contained disjoint',(2,5,2),s.Rational(25,4),-s.Rational(225,16))]:
    subs=dict(zip((D,R,r),values))
    check(name+' plane',a.subs(subs),expected_a)
    check(name+' radius squared',rho2.subs(subs),expected_rho2)
m=s.symbols('m',positive=True,integer=True)
check('sine tail lower bound',(m+1)/(2*m)*s.sqrt(2)/2,s.sqrt(2)*(m+1)/(4*m))
check('sine angle lower endpoint',m*s.pi/(4*m),s.pi/4)
check('sine angle upper endpoint',2*m*s.pi/(4*m),s.pi/2)
for j in (1,2,5,20,100):
    assert sum(s.sin(s.pi*k/(4*j)).evalf(30)/k for k in range(j,2*j+1))>s.sqrt(2)/4
    checks.append('sine tail numeric witness '+str(j))
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
