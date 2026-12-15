import sympy as s
x,t,a=s.symbols('x t a',positive=True)
checks=[]
def eq(name,lhs,rhs):
    assert s.simplify(lhs-rhs)==0, name
    checks.append(name); print('PASS',name)
eq('power with variable exponent',s.limit(x**s.sqrt(x),x,0,dir='+'),1)
eq('exponential beats fifth power',s.limit(t**5*s.exp(-t),t,s.oo),0)
for n in range(1,5):
    eq(f'partial fraction derivative {n}',s.diff(1/(x*x-1),x,n),(-1)**n*s.factorial(n)/2*((x-1)**(-n-1)-(x+1)**(-n-1)))
N=lambda u:(2*u+5/u**2)/3
eq('Newton first',N(s.Rational(2)),s.Rational(7,4))
eq('Newton second',N(s.Rational(7,4)),s.Rational(503,294))
r=s.symbols('r',positive=True)
eq('Newton error identity',(2*x+r**3/x**2)/3-r,(x-r)**2*(2*x+r)/(3*x*x))
f=x**3-2*x+2
for u,v in [(0,1),(1,0)]:eq('Newton cycle '+str(u),u-f.subs(x,u)/s.diff(f,x).subs(x,u),v)
for n in range(4):
    F=s.exp(a*x)*sum((-1)**k*s.factorial(n)/s.factorial(n-k)/a**(k+1)*x**(n-k) for k in range(n+1))
    eq('integration recurrence '+str(n),s.diff(F,x),x**n*s.exp(a*x))
eq('arctan primitive',s.diff(x*s.atan(x)-s.log(1+x*x)/2,x),s.atan(x))
eq('variable limit second derivative',s.diff(2*x*s.cos(x**4),x),2*s.cos(x**4)-8*x**4*s.sin(x**4))
y=s.sin(2*x)
eq('energy equation',s.diff(y,x,2)+4*y,0)
eq('energy initial speed',s.diff(y,x).subs(x,0),2)
eq('energy conservation',s.diff(y,x)**2/2+2*y*y,2)
eq('space curve projection', (t**3)**2-(t**2)**3,0)
print(f'{len(checks)} V9 symbolic checks passed.')
