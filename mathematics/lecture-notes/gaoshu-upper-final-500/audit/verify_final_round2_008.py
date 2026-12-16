import sympy as s
from itertools import product
n=0
def check(condition):
    global n
    assert bool(condition)
    n+=1
x,y=s.symbols('x y', real=True)
# PD031: explicit local inverse of a*x+x**2, for positive and negative slopes.
for a in [-3,-2,1,2,3]:
    h=(-a+s.sign(a)*s.sqrt(a*a+4*y))/2
    check(s.simplify(a*h+h*h-y)==0)
    check(h.subs(y,0)==0)
    check(s.diff(h,y).subs(y,0)==s.Rational(1,a))
    check(s.diff(h,y,2).subs(y,0)==-s.Rational(2,a**3))
# PD056: exact cubic example, critical points and zero ordering.
f=x*(x-s.Rational(1,2))*(x-1)
check(f.subs(x,0)==f.subs(x,1)==0)
d=s.diff(f,x)
check(d.subs(x,0)==d.subs(x,1)==s.Rational(1,2))
check(s.diff(f,x,3)==6)
u,v=s.solve(d,x)
check(0<u<s.Rational(1,2)<v<1)
check(f.subs(x,u)>0)
check(f.subs(x,v)<0)
# PD062: exact finite tests of the weighted inequality and feasible constants.
for a,b in product(range(-4,5),repeat=2):
    check(abs(b*b-a*a)<=2+a*a+b*b)
for c in [s.Rational(-1,2),0,s.Rational(1,2)]:
    for t in range(-4,5):
        check(abs(s.Rational(t*t,2)+c)<=s.Rational(1+t*t,2))
check(s.limit(x*x/(2*(2+x*x)),x,s.oo)==s.Rational(1,2))
print(f'{n} exact symbolic/finite assertions passed; not a substitute for general proof')
