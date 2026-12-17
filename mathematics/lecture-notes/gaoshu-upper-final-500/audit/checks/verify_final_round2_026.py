#!/usr/bin/env python3
"""第二十六批：TK035 参数切线两重校验、阈值根数与反向二阶。"""
import sympy as S

s = S.symbols("s", positive=True)
d,u,v = S.symbols("d u v", real=True)
x,y,z,w = S.symbols("x y z w", real=True)
X,Y = s**2/12+d**2/4,d*(s**2-d**2)/8
checks = 0
def eq(a,b):
    global checks
    assert S.simplify(a-b) == 0, (a,b)
    checks += 1

# Independently use the tangent direction (2t,3t²) and solve via determinants.
sol = S.solve([2*u*(y-u**3)-3*u**2*(x-u**2),
               -2*v*(y+v**3)-3*v**2*(x-v**2)], [x,y])
pair = {u:(s-d)/2,v:(s+d)/2}
for k,f in ((x,X),(y,Y)):
    eq(sol[k].subs(pair), f)
eq(Y.subs(d,s/S.sqrt(3)), s**3/(12*S.sqrt(3)))
eq(Y.subs(d,-s/S.sqrt(3)), -s**3/(12*S.sqrt(3)))
eq(S.diff(Y,d), (s**2-3*d**2)/8)
eq(X.subs(d,0), s**2/12)
eq(Y.subs(d,0), 0)
eq(S.limit((X-X.subs(d,0))/Y**2, d,0), 16/s**4)
eq(S.diff(S.diff(X,d)/S.diff(Y,d),d).subs(d,0)/S.diff(Y,d).subs(d,0),32/s**4)

# Normalize d/s=z and 8h/s³=w. Count exact roots in (-1,1) by
# Sturm intervals (excluding the endpoints when w=0).
curve = z*(1-z**2)
critical = 2*S.sqrt(3)/9
for height in [S.Rational(j,100) for j in range(-51,52) if j]:
    f = S.Poly(curve-height,z)
    n = int(f.count_roots(-1,1))
    assert n == (2 if abs(height)<critical else 0), height
    checks += 1
for sign in (-1,1):
    fact = -(z-sign/S.sqrt(3))**2*(z+2*sign/S.sqrt(3))
    eq(curve-sign*critical,fact)
eq(curve,-z*(z-1)*(z+1))
print(f"TK035：{checks} 项符号及精确有限检查通过")
