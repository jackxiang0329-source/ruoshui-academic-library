#!/usr/bin/env python3
"""证明题关键恒等式抽检；不自动证明量词、定理前提或逻辑完备性。"""
import sympy as S

x, t, u, v, c, A, B, D, lam = S.symbols('x t u v c A B D lam', real=True)
a, R, T, eps, delta, C = S.symbols('a R T eps delta C', positive=True)
n = S.symbols('n', integer=True, positive=True)
checks = {}


def eq(key, lhs, rhs):
    if key in checks:
        raise ValueError('重复检查标识：' + key)
    residual = S.simplify(lhs - rhs)
    checks[key] = residual == 0
    if residual != 0:
        print(key, residual)


# 递推误差、辅助函数及凸性证明中的代数变换。
z = S.symbols('z', real=True)
seq = 1 + 3**(1-n)*(z-1)
eq('ZM007-initial', seq.subs(n, 1), z)
eq('ZM007-recurrence', seq.subs(n, n+1), (seq+2)/3)
eq('ZM007-limit', S.limit(seq, n, S.oo), 1)
f = S.Function('f')
H = f(x)-f(0)-x*x*(f(1)-f(0))
eq('ZM049-left', H.subs(x, 0), 0)
eq('ZM049-right', H.subs(x, 1), 0)
eq('ZM049-derivative', S.diff(H, x), S.diff(f(x), x)-2*x*(f(1)-f(0)))
eq('ZM055-slope', u*(f(v)-f(u))-(v-u)*f(u), u*f(v)-v*f(u))
H = f(x)-x+x*x
eq('ZM063-derivative', S.diff(H, x, 2), S.diff(f(x), x, 2)+2)
# 积分矩、对称加权及平方展开。
eq('ZM073-moment', A-c*B, (x-c).expand().coeff(x, 1)*A+(x-c).expand().coeff(x, 0)*B)
eq('ZM076-expand', (x-c)**2-x*x, -2*c*x+c*c)
eq('ZM076-odd-example', S.integrate(x*(1+x*x), (x, -a, a)), 0)
eq('ZM081-substitute', (1/t**2)/(1+1/t**2), 1/(1+t*t))
eq('ZM081-total', S.integrate(1/(1+x*x), (x, 0, S.oo)), S.pi/2)
eq('ZM082-complete-square', (A-2*lam*B+lam*lam*D).subs(lam, B/D), A-B*B/D)
eq('ZM086-constant', S.integrate(c*(x-S.Rational(1,2)), (x,0,1)), 0)
eq('ZM088-tail', S.integrate(x**(-2), (x,R,T)), 1/R-1/T)
eq('ZM090-tail', S.integrate(C/S.sqrt(x), (x,delta,eps)), 2*C*(S.sqrt(eps)-S.sqrt(delta)))
# 体积及线性方程的推导。
b, h = S.symbols('b h', positive=True)
eq('ZM092-volume', S.integrate(S.pi*b*C*(1-x*x/a**2), (x,-a,a)), 4*S.pi*a*b*C/3)
eq('ZM093-volume', S.integrate(S.pi*R*R*x*x/h**2, (x,0,h)), S.pi*R*R*h/3)
k = S.symbols('k', real=True)
eq('ZM094-affine-length', S.sqrt(1+k*k), S.sqrt(1+S.Abs(k)**2))
y1, y2, p, q = [S.Function(name)(x) for name in ('y1','y2','p','q')]
W = y1*S.diff(y2,x)-S.diff(y1,x)*y2
repl = {S.diff(y,x,2): -p*S.diff(y,x)-q*y for y in (y1,y2)}
eq('ZM096-Wronskian', S.diff(W,x).subs(repl), -p*W)
P = S.Function('P')(x)
eq('ZM096-factor', S.diff(S.exp(P)*W,x).subs(repl).subs(S.diff(P,x),p), 0)
print(f'证明题关键式抽检：{sum(checks.values())}/{len(checks)} 通过；覆盖 {len({k.split("-")[0] for k in checks})} 个题号')
if not all(checks.values()):
    raise SystemExit(1)
