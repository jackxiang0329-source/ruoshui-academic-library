import sympy as s
x,t=s.symbols('x t',real=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
check('arctangent derivative',s.diff(s.atan(x),x),1/(1+x*x))
check('arctangent lower bound derivative',s.diff(s.atan(x)-x/(1+x*x),x),2*x*x/(1+x*x)**2)
check('arctangent upper bound derivative',s.diff(x-s.atan(x),x),x*x/(1+x*x))
check('arctangent equivalent',s.limit(s.atan(x)/x,x,0),1)
check('square root cubic coefficient',s.diff(s.sqrt(1+x),x,3).subs(x,0)/s.factorial(3),s.Rational(1,16))
check('square root cancellation limit',s.limit((s.sqrt(1+x)-1-x/2+x*x/8)/x**3,x,0),s.Rational(1,16))
f=x**4-4*x
check('quartic derivative',s.diff(f,x),4*(x**3-1))
check('quartic second derivative',s.diff(f,x,2),12*x*x)
check('quartic minimum value',f.subs(x,1),-3)
check('quartic tangent difference',f-f.subs(x,t)-s.diff(f,x).subs(x,t)*(x-t),(x-t)**2*(x*x+2*x*t+3*t*t))
check('logarithm derivative',s.diff(s.log(1+x),x),1/(1+x))
check('circle speed squared',s.diff(s.cos(t),t)**2+s.diff(s.sin(t),t)**2,1)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
