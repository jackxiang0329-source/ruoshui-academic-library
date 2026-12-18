#!/usr/bin/env python3
"""重点数学答案的符号抽检；不替代逐题独立数学审校。依赖 sympy。"""
import sympy as S

x = S.symbols("x", real=True)
a = S.symbols("a", positive=True)
checks = {}

def eq(key, actual, expected):
    residual = S.simplify(actual - expected)
    checks[key] = residual == 0
    if residual != 0:
        print(key, "差值：", residual)

eq("TK049", 6*S.Rational(4,3)**2 - 3*S.Rational(4,3)**3, S.Rational(32,9))
eq("TK079-kernel", a*S.integrate(S.exp(-a*x)*x*(1-x),(x,0,1))/(1-S.exp(-a)), (1+S.exp(-a))/(a*(1-S.exp(-a)))-2/a**2)
eq("TK079-fourth", S.limit(((1+S.exp(-a))/(a*(1-S.exp(-a)))-2/a**2-S.Rational(1,6)+a*a/360)/a**4,a,0,dir="+"), S.Rational(1,15120))
r = (S.sqrt(5)-1)/2
t0 = 1/S.sqrt(2)
A = S.Rational(1,2)-x*x
B = x-S.Rational(1,2)
eq("TK088", sum(S.integrate(f,(x,l,h)) for f,l,h in [
    (A*A-B*B,0,S.Rational(1,2)), (A*A,S.Rational(1,2),r),
    (B*B,r,t0), (B*B-A*A,t0,1)]),
    -5*S.sqrt(5)/12+S.sqrt(2)/15+S.Rational(109,120))
# Round 51: layer count identity and oscillation envelope.
s51,u51=S.symbols('s51 u51',real=True)
m51=s51-u51
eq("XZ010-layer",m51*s51**2-m51**3/3-m51**2/2+5*m51/6,2*s51**3/3-s51**2/2+s51*(S.Rational(5,6)+u51-u51**2)+u51**3/3-u51**2/2-5*u51/6)
eq("XZ010-maximum",S.Rational(5,6)+S.Rational(1,2)-S.Rational(1,4),S.Rational(13,12))
# XZ022: exact derivative identities after log differentiation.
u62=S.Symbol("u62", positive=True)
p62=S.Symbol("p62", positive=True)
a62=S.Symbol("a62", real=True)
L62=S.log(1+p62)/p62-a62/(1+p62)
A62=(1+p62)**2*(S.log(1+p62)-p62/(1+p62))/p62**2
B62=(1+p62)**3*(S.log(1+p62)+2/(1+p62)-1/(2*(1+p62)**2)-S.Rational(3,2))/p62**3
eq("XZ022-first",S.diff(L62,p62),(a62-A62)/(1+p62)**2)
eq("XZ022-second",S.diff(L62,p62,2),2*(B62-a62)/(1+p62)**3)
eq("XZ022-A0",S.limit(A62,p62,0,dir="+"),S.Rational(1,2))
eq("XZ022-B0",S.limit(B62,p62,0,dir="+"),S.Rational(1,3))
eq("XZ064", S.diff((S.asin(x)-x*S.sqrt(1-x*x))/2,x), x*x/S.sqrt(1-x*x))

# Round 55: exact moment identities and endpoint-kernel checks.
u55=(1-1/S.sqrt(3))/2
v55=(1+1/S.sqrt(3))/2
for k55 in range(4):
    eq('JS005-moment-'+str(k55),(u55**k55+v55**k55)/2,S.Rational(1,k55+1))
eq('JS005-defect',S.Rational(1,5)-(u55**4+v55**4)/2,S.Rational(1,180))
y = x+1
eq("JS063", S.diff(S.Rational(3,2)*S.atan(y)+(y+2)/(2*(1+y*y)),x), (x*x+1)/(x*x+2*x+2)**2)
# JS069: exact integration on common grid using one-sided polynomial pieces.
for m59,n59 in [(1,1),(2,3),(4,6),(5,7)]:
    d59=S.gcd(m59,n59)
    p59,q59=m59//d59,n59//d59
    w59=S.Symbol('w59', real=True)
    val59=sum(S.integrate(((k%q59+w59)/q59-S.Rational(1,2))*((k%p59+w59)/p59-S.Rational(1,2)),(w59,0,1)) for k in range(p59*q59))/(p59*q59)
    eq('JS069-'+str(m59)+'-'+str(n59),val59,S.Rational(1,12*p59*q59))
G = x**3/3-3*x*x/2+2*x
eq("JS073",S.integrate(S.cos(2*x)*S.sin(x),(x,0,S.pi/4))-S.integrate(S.cos(2*x)*S.sin(x),(x,S.pi/4,3*S.pi/4))+S.integrate(S.cos(2*x)*S.sin(x),(x,3*S.pi/4,S.pi)),(4*S.sqrt(2)-2)/3)
eq("JS082", S.pi/2-2*S.pi*S.integrate((x*x-S.Rational(1,2))**2,(x,1/S.sqrt(2),1)), S.pi*(4+2*S.sqrt(2))/15)
# JS083: exact intersection and scaled deficit.
z59=S.Symbol('z59', real=True)
a59=S.Symbol('a59', real=True, nonnegative=True)
s59=(a59+S.sqrt(2-a59*a59))/2
eq('JS083-interface',(s59-a59)**2,1-s59*s59)
eq('JS083-volume',S.pi*(S.integrate((z59-a59)**2,(z59,a59,s59))+S.integrate(1-z59*z59,(z59,s59,1))),S.pi*((s59-a59)**3/3+S.Rational(2,3)-s59+s59**3/3))
eq("JS085", S.diff((4+9*x*x)**S.Rational(3,2)/27,x), x*S.sqrt(4+9*x*x))
eq("JS088", 2450*S.pi*S.integrate(x*x*(4-x),(x,0,4)), 156800*S.pi/3)
z = x*S.sqrt(4+2*S.log(x))
z = 1/(1+x)
eq("JS094-ode", S.diff(z,x)+z, x*z*z)
eq("JS094-ic", z.subs(x,0), 1)
z = -x*S.exp(x)+x/2+S.Rational(3,4)
eq("JS099", S.diff(z,x,2)-3*S.diff(z,x)+2*z, S.exp(x)+x)
z = (1+x)*S.sin(x)
eq("JS100-ode", S.diff(z,x,2)+z, 2*S.cos(x))
eq("JS100-ic1", z.subs(x,0), 0)
eq("JS100-ic2", S.diff(z,x).subs(x,0), 1)


eq("JS084", S.pi*S.integrate(9-(3-x)**2,(x,0,2)), 28*S.pi/3)
eq("JS078", S.integrate(S.sin(x)**6,(x,0,S.pi/2)), 5*S.pi/32)
eq("JS042", (x**4-2*x*x).subs(x,0), 0)

z = S.log(1+x*x)+S.atan(x)
z = 2/x**2

# 第五轮：选择题专项复核（XZ061 已在上文检查）。
n = S.symbols("n", positive=True)

eq("XZ041-boundary", (x**2+2*x+1).subs(x,-1), 0)


y = (1-x)*S.exp(x)
y = (x**3-1)/3

# 第六轮：判断题反例及关键计算专项复核
t = S.symbols("t", nonnegative=True)
n = S.symbols("n", positive=True, integer=True)
eq("PD009-factor", t+2-t*t, (2-t)*(t+1))
eq("PD009-ratio", S.limit(1/(2+S.sqrt(t+2)),t,2), S.Rational(1,4))
eq("PD019-bound", S.limit(x*S.sin(1/x),x,0), 0)
eq("PD019-zero", S.sin(n*S.pi), 0)
eq("PD019-nonzero", S.sin(2*n*S.pi+S.pi/2), 1)
f = x**4*S.sin(1/x)
eq("PD036-first", S.diff(f,x), 4*x**3*S.sin(1/x)-x*x*S.cos(1/x))
eq("PD036-at-zero", S.limit(S.diff(f,x)/x,x,0), 0)
eq("PD036-second", S.diff(f,x,2), 12*x*x*S.sin(1/x)-6*x*S.cos(1/x)-S.sin(1/x))
f = x**4+x**5
f = x+x*x*S.sin(1/x**2)
eq("PD056-ratio", S.limit(f/x,x,0), 1)
eq("PD056-derivative", S.diff(f,x), 1+2*x*S.sin(1/x**2)-2*S.cos(1/x**2)/x)

from audit.history.checks.verify_revision30 import check_cases
for key, value in check_cases().items():
    if key.startswith('XZ'):
        assert key not in checks, key
        checks[key]=value

print(f"符号抽检：{sum(checks.values())}/{len(checks)} 通过")
if not all(checks.values()):
    raise SystemExit(1)
