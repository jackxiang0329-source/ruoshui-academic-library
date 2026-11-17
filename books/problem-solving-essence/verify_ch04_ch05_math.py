"""Recompute selected chapter-four identities and chapter-five derivatives."""
from pathlib import Path
import json

import sympy as s

x, t, h, a, u, v = s.symbols("x t h a u v", real=True)
positive_x = s.symbols("x", positive=True)
n = s.symbols("n", integer=True, positive=True)
half = s.Rational(1, 2)
checks = {}


def check(name, actual, expected=0):
    error = s.simplify(s.trigsimp(actual - expected, method="fu"))
    if error != 0:
        raise ArithmeticError(f"{name}: residual {error}")
    checks[name] = "pass"


def derivative(number, primitive, integrand, variable=x):
    check(f"{number} 求导", s.diff(primitive, variable), integrand)


for power, expected in ((2, 2), (3, 6 * (x + h))):
    values = (x, x + h, x + 2 * h)
    matrix = s.Matrix([[1, value, value**power] for value in values])
    check(f"421 原题头例证 {power}", matrix.det() / h**3, expected)

f = (x + 2) * s.exp(-1 / x)
check("442 二阶导数", s.diff(f, x, 2), s.exp(-1 / x) * (2 - 3 * x) / x**4)
check("442 右斜渐近线截距", s.limit(f - x, x, s.oo), 1)
check("442 左斜渐近线截距", s.limit(x - f, x, -s.oo), -1)
check("468 原印分母反例", (1 + 2 + 4) * 3 * x**2 / (2 * x**2) - (2**3 - 1), s.Rational(7, 2))
check("473 任意方向面积界的平方余项", 4*u**2 + v**2 - 4*u*v, (2*u-v)**2)
check("474 极小面积", ((1+x*x)**2 / (4*x)).subs(x, 1/s.sqrt(3)), 4*s.sqrt(3)/9)
check("475 二阶导数", s.diff(s.sec(x)-s.cos(x)-x*x, x, 2),
      s.sec(x)+s.cos(x)-2+2*s.sec(x)*s.tan(x)**2)
check("478 中点余项核总质量", 2 * s.integrate(t*t / 2, (t, 0, h)), (2*h)**3 / 24)

derivative("485", s.asin(x) + s.pi, 1 / s.sqrt(1-x*x))
check("486 零点右斜率", s.diff(x*x/2 + x, x).subs(x, 0), 1)
check("486 一处拼接值", (x*x/2 + x - (x*x + half)).subs(x, 1))
check("486 一处拼接导数", s.diff(x*x/2 + x - (x*x + half), x).subs(x, 1))
for k, primitive, integrand in (
    ("1", x**3/3-s.Rational(2, 3), x*x),
    ("2", x, 1),
    ("3", x**4/4+s.Rational(3, 4), x**3),
):
    derivative(f"487 分段{k}", primitive, integrand)
check("487 负接点函数值", (x**3/3-s.Rational(2, 3)-x).subs(x, -1))
check("487 正接点函数值", (x**4/4+s.Rational(3, 4)-x).subs(x, 1))

cos4, sin4 = s.cos(x)**4, s.sin(x)**4
for k, primitive, integrand in (
    ("1", s.sin(2*x)/2, cos4-sin4),
    ("2", 3*x/4+s.sin(4*x)/16, cos4+sin4),
    ("3", 3*x/8+s.sin(2*x)/4+s.sin(4*x)/32, cos4),
    ("4", 3*x/8-s.sin(2*x)/4+s.sin(4*x)/32, sin4),
):
    derivative(f"489 ({k})", primitive, integrand)

derivative("490", s.cos(x)**2/2-s.log(1+s.cos(x)**2), s.cos(x)*s.sin(x)**3/(1+s.cos(x)**2))
derivative("491", -s.atan(x)/x-s.atan(x)**2/2+s.log(x*x/(1+x*x))/2,
           s.atan(x)/(x*x*(1+x*x)))
log_ratio = s.log((1+x)/(1-x))
derivative("492", x+(x*x-1)*log_ratio/2, x*log_ratio)
# On each interval away from a zero, (log|z|)' = z'/z.
derivative("493", -s.log(1+x)/x+s.log(x/(1+x)), s.log(1+x)/x**2)
root = s.sqrt(1+x*x)
derivative("494", root**3/3-root, x**3/root)
derivative("495", s.tan(x)**3/3-s.tan(x)+x, s.tan(x)**4)
exp_root = s.sqrt(s.exp(x)-2)
derivative("496", 2*exp_root*(x-2)+4*s.sqrt(2)*s.atan(exp_root/s.sqrt(2)),
           x*s.exp(x)/exp_root)
derivative("497 (1)", root+s.log((root-1)/(root+1))/2, root/x)
check("497 (2) 半角代入后求导", s.diff(2*t*s.tan(t), t) / 2,
      (2*t+2*s.sin(t)*s.cos(t))/(2*s.cos(t)**2))
xp = positive_x
rp = s.sqrt(1+xp*xp)
check("498 递推恒等式", s.diff(xp**(1-n)*rp, xp), (2-n)*xp**(2-n)/rp-(n-1)*xp**(-n)/rp)
derivative("498 基项0", s.log(x+root), 1/root)
derivative("498 基项1", s.log(x/(1+root)), 1/(x*root))
check("499 半角代入后求导", s.diff(s.exp(2*t)*s.tan(t), t) / 2,
      s.exp(2*t)*(1+2*s.sin(t)*s.cos(t))/(2*s.cos(t)**2))
derivative("500 a=-1", s.log(xp)**2/2, s.log(xp)/xp, xp)
derivative("500 a≠-1", xp**(a+1)/(a+1)*(s.log(xp)-1/(a+1)), xp**a*s.log(xp), xp)
derivative("501", s.log(2+s.cos(x))/3-s.log(1+s.cos(x))/2+s.log(1-s.cos(x))/6,
           1/((2+s.cos(x))*s.sin(x)))
derivative("502", -s.cot(x)*(s.log(s.sin(x))+1)-x, s.log(s.sin(x))/s.sin(x)**2)
derivative("503", s.exp(3*s.atan(x))*(3+x)/(10*root), s.exp(3*s.atan(x))/root**3)
derivative("504", x*s.log(s.log(x)), s.log(s.log(x))+1/s.log(x))
check("505 递推恒等式", s.diff(xp*s.log(xp)**n, xp), s.log(xp)**n+n*s.log(xp)**(n-1))
derivative("506", s.Rational(2,9)*s.log((x-1)/(x+2))-1/(3*(x-1)), x/(x**3-3*x+2))
derivative("507", (x*root+s.log(x+root))/2, root)
A = s.sqrt(5)*s.cos(x/2)+s.sqrt(3)*s.sin(x/2)
B = s.sqrt(5)*s.cos(x/2)-s.sqrt(3)*s.sin(x/2)
check("508 半角分母", A*B, 1+4*s.cos(x))
check("508 对数导数分子", s.diff(A, x)*B-A*s.diff(B, x), s.sqrt(15))
derivative("508", s.log(A/B)/s.sqrt(15), 1/(1+4*s.cos(x)))

output = {"method": "SymPy 精确恒等式与原函数求导", "checks": checks}
target = Path(__file__).with_name("math-check-ch04-ch05-420-508.json")
target.write_text(json.dumps(output, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(f"PASS: {len(checks)} symbolic spot checks")
