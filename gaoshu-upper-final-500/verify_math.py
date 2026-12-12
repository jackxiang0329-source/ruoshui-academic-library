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

eq("TK019", S.limit((S.log(S.cos(x)) + x*x/2)/x**4, x, 0), -S.Rational(1,12))
eq("TK049", 6*S.Rational(4,3)**2 - 3*S.Rational(4,3)**3, S.Rational(32,9))
eq("TK079", S.integrate(x*x*S.exp(-a*x), (x,0,S.oo)), 2/a**3)
r = (S.sqrt(5)-1)/2
t0 = 1/S.sqrt(2)
A = S.Rational(1,2)-x*x
B = x-S.Rational(1,2)
eq("TK088", sum(S.integrate(f,(x,l,h)) for f,l,h in [
    (A*A-B*B,0,S.Rational(1,2)), (A*A,S.Rational(1,2),r),
    (B*B,r,t0), (B*B-A*A,t0,1)]),
    -5*S.sqrt(5)/12+S.sqrt(2)/15+S.Rational(109,120))
eq("XZ010", S.limit((S.sqrt(1+x)-S.sqrt(1-x)-x)/x**3,x,0), S.Rational(1,8))
eq("XZ022", S.diff(S.log(x)**x,x), S.log(x)**x*(S.log(S.log(x))+1/S.log(x)))
eq("XZ060", S.diff(S.sin(x)**3/3-S.sin(x)**5/5,x), S.sin(x)**2*S.cos(x)**3)
eq("XZ061", S.diff(S.exp(-x)*(S.sin(x)-S.cos(x))/2,x), S.exp(-x)*S.cos(x))
eq("XZ064", S.diff((S.asin(x)-x*S.sqrt(1-x*x))/2,x), x*x/S.sqrt(1-x*x))
eq("XZ067", S.diff(S.atan(S.log(x)),x), 1/(x*(1+S.log(x)**2)))
eq("XZ081", 2*S.integrate(2-x*x-x,(x,0,1)), S.Rational(7,3))
eq("XZ082", S.integrate(1/x**2,(x,1,2)), S.Rational(1,2))
eq("PD094", S.diff(-x*x-2,x,2)-(-x*x-2), x*x)
eq("JS005+", S.limit((S.sqrt(1+4*x)-1-2*x)/x**2,x,0), -2)
eq("JS005-", S.limit((S.sqrt(1-4*x)-1+2*x)/x**2,x,0), -2)
y = x+1
eq("JS063", S.diff(S.Rational(3,2)*S.atan(y)+(y+2)/(2*(1+y*y)),x), (x*x+1)/(x*x+2*x+2)**2)
eq("JS069", S.pi/2*2*S.integrate(1/(3+2*x*x),(x,0,S.oo)), S.pi**2/(2*S.sqrt(6)))
eq("JS070a", (2*x*(1+x**4)-(1+x*x)).subs(x,2), 63)
eq("JS070b", S.diff(2*x*(1+x**4)-(1+x*x),x).subs(x,2), 158)
G = x**3/3-3*x*x/2+2*x
eq("JS073", 2*G.subs(x,1)-2*G.subs(x,2)+G.subs(x,3), S.Rational(11,6))
eq("JS082", S.pi/2-2*S.pi*S.integrate((x*x-S.Rational(1,2))**2,(x,1/S.sqrt(2),1)), S.pi*(4+2*S.sqrt(2))/15)
eq("JS083", 2*S.pi*S.integrate(x*(2*x-x*x),(x,0,2)), 8*S.pi/3)
eq("JS085", S.diff((4+9*x*x)**S.Rational(3,2)/27,x), x*S.sqrt(4+9*x*x))
eq("JS088", 2450*S.pi*S.integrate(x*x*(4-x),(x,0,4)), 156800*S.pi/3)
z = x*S.sqrt(4+2*S.log(x))
eq("JS091-ode", S.diff(z,x), z/x+x/z)
eq("JS091-ic", z.subs(x,1), 2)
z = 1/(1+x)
eq("JS094-ode", S.diff(z,x)+z, x*z*z)
eq("JS094-ic", z.subs(x,0), 1)
z = -x*S.exp(x)+x/2+S.Rational(3,4)
eq("JS099", S.diff(z,x,2)-3*S.diff(z,x)+2*z, S.exp(x)+x)
z = (1+x)*S.sin(x)
eq("JS100-ode", S.diff(z,x,2)+z, 2*S.cos(x))
eq("JS100-ic1", z.subs(x,0), 0)
eq("JS100-ic2", S.diff(z,x).subs(x,0), 1)

eq("JS061", S.diff(-S.cos(x)/(1+S.sin(x)),x), 1/(1+S.sin(x)))
eq("JS084", S.pi*S.integrate(9-(3-x)**2,(x,0,2)), 28*S.pi/3)
eq("JS078", S.integrate(S.sin(x)**6,(x,0,S.pi/2)), 5*S.pi/32)
eq("JS087", S.integrate(200*x,(x,S.Rational(1,10),S.Rational(3,10))), 8)
eq("JS042", (x**4-2*x*x).subs(x,0), 0)
eq("ZM081-constant", S.diff(S.atan(a)+S.atan(1/a),a), 0)
eq("ZM081-value", (S.atan(a)+S.atan(1/a)).subs(a,1), S.pi/2)
eq("ZM092", S.integrate(1-x*x,(x,-1,1)), S.Rational(4,3))

eq("TK037", S.diff(x**3-4*x,x).subs(x,2/S.sqrt(3)), 0)
eq("TK045-critical", S.diff(x*(12-2*x)**2,x).subs(x,2), 0)
eq("TK045-volume", (x*(12-2*x)**2).subs(x,2), 128)
eq("TK050-critical", S.diff(S.log(x)-a*x,x).subs(x,1/a), 0)
eq("TK050-value", (S.log(x)-a*x).subs(x,1/a), -S.log(a)-1)
eq("TK051", S.diff(x/S.sqrt(1+4*x*x),x), (1+4*x*x)**(-S.Rational(3,2)))
eq("TK058", S.diff(-(S.log(x)+1)/x,x), S.log(x)/x**2)
eq("TK066", S.integrate((x*x-x)/(1+x*x),(x,0,1)), 1-S.pi/4-S.log(2)/2)
eq("TK069", S.integrate(2*x*x+2,(x,0,1)), S.Rational(8,3))
eq("TK080", S.integrate(S.sin(x)**2*S.cos(x)**2,(x,0,2*S.pi)), S.pi/4)
z = S.log(1+x*x)+S.atan(x)
eq("TK089-ode", S.diff(z,x), (2*x+1)/(1+x*x))
eq("TK089-ic", z.subs(x,0), 0)
z = 2/x**2
eq("TK091-ode", S.diff(z,x)+2*z/x, 0)
eq("TK091-ic", z.subs(x,1), 2)

# 第五轮：选择题专项复核（XZ061 已在上文检查）。
n = S.symbols("n", positive=True)
eq("XZ001", S.limit((S.log(1+2*x)-2*x)/x**2,x,0), -2)
eq("XZ003", S.limit(n*(S.sqrt(n*n+2*n)-n-1),n,S.oo), -S.Rational(1,2))
eq("XZ007", 3*(3-2)+4, 7)
eq("XZ013-left", S.limit((S.Abs(x)-S.sin(x))/x,x,0,dir="-"), -2)
eq("XZ013-right", S.limit((S.Abs(x)-S.sin(x))/x,x,0,dir="+"), 0)
eq("XZ037", (x**3-3*x).subs(x,-1), (x**3-3*x).subs(x,2))
eq("XZ041-boundary", (x**2+2*x+1).subs(x,-1), 0)
eq("XZ047", S.limit(S.log(1+x)/x,x,0,dir="+"), 1)
eq("XZ056", S.diff((S.log(1+x*x)+1/(1+x*x))/2,x), x**3/(1+x*x)**2)
eq("XZ058", S.diff(S.atan((x-1)/3)/3,x), 1/((x-1)**2+9))
eq("XZ065", S.diff(S.log(1+S.exp(x))+1/(1+S.exp(x)),x), S.exp(2*x)/(1+S.exp(x))**2)
eq("XZ069", S.diff(S.sin(x*x)-S.sin(x),x,2).subs(x,0), 2)
eq("XZ072-lower", S.integrate(x*x,(x,0,2)), S.Rational(8,3))
eq("XZ072-upper", S.integrate(x*(x+1),(x,0,2)), S.Rational(14,3))
eq("XZ084", 4*S.pi*S.integrate(1-x*x,(x,-1,1)), 16*S.pi/3)
eq("XZ086", S.integrate(2*x-3,(x,0,3)), 0)
y = (1-x)*S.exp(x)
eq("XZ093-ode", S.diff(y,x,2)-2*S.diff(y,x)+y, 0)
eq("XZ093-ic1", y.subs(x,0), 1)
eq("XZ093-ic2", S.diff(y,x).subs(x,0), 0)
y = (x**3-1)/3
eq("XZ096-ode", S.diff(y,x,2), 2*x)
eq("XZ096-ic1", y.subs(x,1), 0)
eq("XZ096-ic2", S.diff(y,x).subs(x,1), 1)

# 第六轮：判断题反例及关键计算专项复核
t = S.symbols("t", nonnegative=True)
n = S.symbols("n", positive=True, integer=True)
eq("PD005", S.limit(S.log(1+x*x)/x,x,0), 0)
eq("PD009-factor", t+2-t*t, (2-t)*(t+1))
eq("PD009-ratio", S.limit(1/(2+S.sqrt(t+2)),t,2), S.Rational(1,4))
eq("PD019-bound", S.limit(x*S.sin(1/x),x,0), 0)
eq("PD019-zero", S.sin(n*S.pi), 0)
eq("PD019-nonzero", S.sin(2*n*S.pi+S.pi/2), 1)
eq("PD030-product", (1+S.Abs(x))/(1+S.Abs(x)), 1)
eq("PD032-remainder", S.limit(x*x/x**2,x,0), 1)
f = x**4*S.sin(1/x)
eq("PD036-first", S.diff(f,x), 4*x**3*S.sin(1/x)-x*x*S.cos(1/x))
eq("PD036-at-zero", S.limit(S.diff(f,x)/x,x,0), 0)
eq("PD036-second", S.diff(f,x,2), 12*x*x*S.sin(1/x)-6*x*S.cos(1/x)-S.sin(1/x))
eq("PD045-remainder", S.expand((1+x)**2-1-2*x), x*x)
f = x**4+x**5
eq("PD046-first", S.diff(f,x).subs(x,0), 0)
eq("PD046-second", S.diff(f,x,2).subs(x,0), 0)
eq("PD046-asymmetry", f-f.subs(x,-x), 2*x**5)
f = x+x*x*S.sin(1/x**2)
eq("PD056-ratio", S.limit(f/x,x,0), 1)
eq("PD056-derivative", S.diff(f,x), 1+2*x*S.sin(1/x**2)-2*S.cos(1/x**2)/x)
eq("PD075", S.integrate(x*x,(x,-1,1)), S.Rational(2,3))

print(f"符号抽检：{sum(checks.values())}/{len(checks)} 通过")
if not all(checks.values()):
    raise SystemExit(1)
