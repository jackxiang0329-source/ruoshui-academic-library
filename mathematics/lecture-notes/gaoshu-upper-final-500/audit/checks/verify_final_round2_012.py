"""第十二批：精确符号检验及有限数值交叉检验，不替代一般性证明。"""
import sympy as s
import mpmath as m

x,h,e=s.symbols('x h e', positive=True)
checks=0
def eq(a,b):
    global checks
    assert s.simplify(a-b)==0,(a,b)
    checks+=1

# TK039: both differential identities and the local coefficient.
c=s.log((s.exp(h)-1)/h)
eq(s.diff(c,h,2),h**-2-s.exp(h)/(s.exp(h)-1)**2)
eq(s.series(c,h,0,3).removeO(),h/2+h*h/24)
eq(s.limit(c/h,h,s.oo),1)
eq(s.limit((h-c)/s.log(h),h,s.oo),1)

# PD084: endpoint data, sign by completed square, and parity.
p=x*(1-x)*(x-s.Rational(1,2)); f=x+p
eq(f.subs(x,0),0)
eq(f.subs(x,1),1)
eq(s.diff(f,x),s.Rational(1,2)+3*x*(1-x))
eq(p.subs(x,1-x),-p)
eq(s.diff(f,x).subs(x,1-x),s.diff(f,x))
assert p.subs(x,s.Rational(1,4))!=0
checks+=1

# PD089: derive the three forward volumes from independent integrations.
pi=s.pi
for f, ybar in ((1+x,s.Rational(5,9)),(2-x,s.Rational(4,9))):
    v1,v2=(s.integrate(pi*((f+a)**2-a*a),(x,0,1)) for a in (1,2))
    v3=s.integrate(2*pi*(x+1)*f,(x,0,1))
    eq((v2-v1)/(2*pi),s.Rational(3,2))
    eq(v1/(v2-v1)-1,s.Rational(7,9))
    eq(v3/(v2-v1)-1,ybar)

# ZM089: check an exact model with both even orders and an odd term.
t=s.symbols('t',real=True)
f=t+3*t*t+2*t**4
g=s.simplify((f+f.subs(t,-t))/t**2)
eq(g,6+4*t*t)
eq(s.integrate(g,(t,0,1)),s.Rational(22,3))
expression=(6-4*e*e)*s.atan(1/e)+4*e
eq(s.integrate(g*e/(t*t+e*e),(t,0,1)),expression)
eq(s.limit(expression,e,0,dir='+'),3*pi)
m.mp.dps=45
for z in (m.mpf('0.1'),m.mpf('0.007')):
    measured=m.quad(lambda t: (6+4*t*t)*z/(t*t+z*z),[0,z,1])
    assert abs(measured-((6-4*z*z)*m.atan(1/z)+4*z))<m.mpf('1e-40')
    checks+=1
print(f'第十二批 {checks} 项精确恒等式、极限及高精度交叉检查通过')

