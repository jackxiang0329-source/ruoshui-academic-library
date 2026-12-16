import sympy as s
x,y,t,a,b,c,z=s.symbols('x y t a b c z',real=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
f=x**4*y/(x**6+y*y)
check('narrow path value',f.subs(y,x**3),x/2)
check('direction quotient identity',f.subs({x:t*a,y:t*b},simultaneous=True)/t,t*t*a**4*b/(t**4*a**6+b*b))
check('direction quotient limit',s.limit(t*t*a**4/(t**4*a**6+1),t,0),0)
check('coordinate axis value',f.subs(y,0),0)
F=(z-x*x-y*y)**3
for v in (x,y,z):
    check('singular representation gradient '+str(v),s.diff(F,v).subs(z,x*x+y*y),0)
check('regular representation normal',s.diff(z-x*x-y*y,z),1)
check('cusp parametrization',(y*y-x**3).subs({x:t*t,y:t**3}),0)
check('cusp origin gradient x',s.diff(y*y-x**3,x).subs(x,0),0)
check('cusp origin gradient y',s.diff(y*y-x**3,y).subs(y,0),0)
S=c*c+(c-2)**2+(c-4)**2
check('degenerate least squares square',S,3*(c-2)**2+8)
check('degenerate least squares minimum',S.subs(c,2),8)
check('nonattained infimum path',((x*y-1)**2+x*x).subs({x:1/t,y:t},simultaneous=True),1/t**2)
check('nonattained infimum limit',s.limit(1/t**2,t,s.oo),0)
check('cosine estimate coefficient',s.limit((1-s.cos(t))/t**2,t,0),s.Rational(1,2))
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
