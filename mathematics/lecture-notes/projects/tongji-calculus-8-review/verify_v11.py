import sympy as s
x,u,C,A,B=s.symbols('x u C A B', real=True)
c=s.symbols('c', nonnegative=True)
checks=[]
def check(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0, (name,lhs,rhs)
    checks.append(name)
y=1/(1-x)
check('blow-up ODE',s.diff(y,x),y**2)
check('blow-up initial',y.subs(x,0),1)
y=(x-c)**2/4
check('waiting branch ODE for x>c',s.diff(y,x),(x-c)/2)
check('waiting branch junction value',y.subs(x,c),0)
check('waiting branch junction slope',s.diff(y,x).subs(x,c),0)
# The log expression is checked on x>0; d(log|x|)/dx=1/x on either half-axis.
y=-x/(s.log(x)+C)
check('homogeneous explicit solution',s.diff(y,x),y/x+(y/x)**2)
check('implicit antiderivative',s.diff(s.atan(u)-s.log(1+u**2)/2,u),(1-u)/(1+u**2))
check('homogeneous substitution',(1+u)/(1-u)-u,(1+u**2)/(1-u))
y=x**2/3+C/x
check('singular linear equation',x*s.diff(y,x)+y,x**2)
y=1/(1+s.exp(x))
check('Bernoulli ODE',s.diff(y,x)+y,y**2)
check('Bernoulli initial',y.subs(x,0),s.Rational(1,2))
y=s.exp(x)*(1-x+3*x**2/2)
check('triple root ODE',s.diff(y,x,3)-3*s.diff(y,x,2)+3*s.diff(y,x)-y,0)
for k,target in enumerate([1,0,2]):
    check(f'triple root initial order {k}',s.diff(y,x,k).subs(x,0),target)
y=s.exp(-x)*s.sin(2*x)
check('damped ODE',s.diff(y,x,2)+2*s.diff(y,x)+5*y,0)
check('damped initial value',y.subs(x,0),0)
check('damped initial slope',s.diff(y,x).subs(x,0),2)
y=s.exp(x)*(A+B*x+x**2+x**3)
check('double-root resonance',s.diff(y,x,2)-2*s.diff(y,x)+y,s.exp(x)*(2+6*x))
y=x*s.sin(2*x)/4
check('trig resonance',s.diff(y,x,2)+4*y,s.cos(2*x))
y=x*(A+B*s.log(x)+s.log(x)**2/2)
check('Euler resonance',x**2*s.diff(y,x,2)-x*s.diff(y,x)+y,x)
y=A*s.cos(s.log(-x))+B*s.sin(s.log(-x))
check('Euler negative half-axis',x**2*s.diff(y,x,2)+x*s.diff(y,x)+y,0)
for name in checks: print('PASS:',name)
print(f'{len(checks)}/{len(checks)} PASS')
