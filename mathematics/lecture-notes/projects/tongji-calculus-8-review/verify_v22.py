import sympy as s
x=s.symbols('x', real=True)
a=s.symbols('a', positive=True)
z=s.symbols('z', negative=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0,(name,lhs,rhs)
    checks.append(name)
F=x*x/2+x
check('punctured domain derivative left',s.diff(F,x),x+1)
check('punctured domain derivative right',s.diff(F-4,x),x+1)
check('left initial condition',F.subs(x,0),0)
check('right initial condition',(F-4).subs(x,2),0)
check('jump at removed point',F.subs(x,1)-(F-4).subs(x,1),4)
check('mixed rational decomposition',x*x/((x-1)*(x*x+1)),1/(2*(x-1))+(x+1)/(2*(x*x+1)))
check('mixed rational primitive',s.diff(s.log(x-1)/2+s.log(1+x*x)/4+s.atan(x)/2,x),x*x/((x-1)*(x*x+1)))
check('logarithmic integration by parts',s.diff(x*s.log(1+x*x)-2*x+2*s.atan(x),x),s.log(1+x*x))
# x=-a*sqrt(1+u^2) with u>0 ensures the negative branch.
u=s.symbols('u', positive=True)
X=-a*s.sqrt(1+u*u)
check('negative branch primitive derivative',s.diff(s.acos(-a/x)/a,x).subs(x,X),1/(X*s.sqrt(X*X-a*a)))
check('root quotient primitive',s.diff(-s.sqrt(x*x+a*a)/(a*a*x),x),1/(x*x*s.sqrt(x*x+a*a)))
check('shifted logarithmic training',s.diff((x*x-1)*s.log(1+x)/2-x*x/4+x/2,x),x*s.log(1+x))
for n in range(2,7):
    check('cosine recurrence '+str(n),s.diff(s.sin(x)*s.cos(x)**(n-1)/n,x)+s.Rational(n-1,n)*s.cos(x)**(n-2),s.cos(x)**n)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
