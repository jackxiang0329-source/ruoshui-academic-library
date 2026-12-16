import sympy as s
x,y,t=s.symbols('x y t',real=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
for name,F,pt,d1,d2 in [('exponential implicit',s.exp(y)+x*y-1-x,{x:0,y:0},1,-3),('logarithmic implicit',y+s.log(y)-x*x,{x:1,y:1},1,s.Rational(3,2))]:
    check(name+' point',F.subs(pt),0)
    p=-s.diff(F,x)/s.diff(F,y)
    check(name+' first derivative',p.subs(pt),d1)
    check(name+' second derivative',(s.diff(p,x)+p*s.diff(p,y)).subs(pt),d2)
check('parametric first derivative',s.diff(t**4,t)/s.diff(t**3,t),4*t/3)
check('parametric second derivative',s.diff(4*t/3,t)/s.diff(t**3,t),4/(9*t*t))
check('singular graph positive difference quotient',s.limit(x**s.Rational(4,3)/x,x,0,dir='+'),0)
check('singular graph negative difference quotient',s.limit((-x)**s.Rational(4,3)/x,x,0,dir='-'),0)
for n in range(2,7):
    check('Leibniz derivative '+str(n),s.diff((x*x+1)*s.exp(-x),x,n),(-1)**n*s.exp(-x)*(x*x+1-2*n*x+n*(n-1)))
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
