"""Exact symbolic checks for JS049 and JS052; proofs in the solutions."""
import sympy as s
x=s.symbols('x', positive=True)
count=0
def check(expr):
    global count
    assert s.simplify(expr)==0, expr
    count+=1
G=x*s.log(x)/(1+x)-s.log(1+x)
check(s.diff(G,x)-s.log(x)/(1+x)**2)
check(G.subs(x,1)+s.log(2))
check(s.limit(G,x,0,dir='+'))
check(s.limit(G,x,s.oo))
check(s.limit(s.diff(G,x,2),x,1)-s.Rational(1,4))
check(s.limit(-s.diff(G,x,2),x,1)+s.Rational(1,4))
y=s.symbols('y',real=True)
A=s.sqrt(y*y+4); B=s.sqrt(y*y+1)
F=(y*(A-B)+4*s.asinh(y/2)-s.asinh(y))/6
check(s.diff(F,y)-1/(A+B))
check(F.subs(y,0))
check(F.subs(y,-y)+F)
check(s.limit(x*(s.sqrt(x*x+4)-s.sqrt(x*x+1)),x,s.oo)-s.Rational(3,2))
check(s.limit((x+s.sqrt(x*x+4))/(2*x),x,s.oo)-1)
check(s.limit((x+s.sqrt(x*x+1))/x,x,s.oo)-2)
check(s.Rational(3,2)/6-s.Rational(1,4))
print(f'{count} exact assertions passed; general validity follows from analytic proofs.')
