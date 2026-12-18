"""第44批：独立复核 TK092 的正交轨线、分支与两个端点。"""
from pathlib import Path

import mpmath as mp
import sympy as sp


def main():
    y = sp.symbols("y", positive=True)
    b = sp.exp(sp.Rational(1, 4))
    t = 1 / b
    z = y**2 * (1 - 4 * sp.log(y))
    x = sp.sqrt(z)
    c = (y**2 - x**2) / x**4
    slope = (x + 2 * c * x**3) / y
    assert sp.simplify(sp.diff(x, y) + slope) == 0
    assert z.subs(y, 1) == 1
    assert z.subs(y, b) == 0 and sp.diff(z, y).subs(y, b) == -4*b
    assert sp.limit(z, y, 0, dir="+") == 0
    assert sp.diff(z, y).subs(y, t) == 0
    assert sp.simplify(z.subs(y, t) - 2*t**2) == 0
    assert sp.diff(z, y, 2).subs(y, t) == -8
    assert sp.limit(z / (-y**2*sp.log(y)), y, 0, dir="+") == 4
    assert sp.limit(z/(b-y), y, b, dir="-") == 4*b
    # 独立数值积分 x^2/y^2 的变化，并在峰两侧分别二分反算交点。
    mp.mp.dps = 55
    tip, end = mp.exp(-mp.mpf(1)/4), mp.exp(mp.mpf(1)/4)
    peak2 = 2*tip**2
    zz = lambda u: u*u*(1+mp.quad(lambda v: -4/v, [1, u]))
    ff = sp.lambdify(y, z, "mpmath")
    for i in range(1, 40):
        u = end*i/40
        assert mp.almosteq(ff(u), zz(u))
    for i in range(1, 32):
        level = i*peak2/32
        left = mp.findroot(lambda u: ff(u)-level, (mp.mpf("1e-10"), tip), solver="bisect", maxsteps=210)
        right = mp.findroot(lambda u: ff(u)-level, (tip, end), solver="bisect", maxsteps=210)
        assert 0 < left < tip < right < end
        assert abs(zz(left)-level) < mp.mpf("1e-48")
        assert abs(zz(right)-level) < mp.mpf("1e-48")
    source = (Path(__file__).resolve().parents[2]/"01-fill.tex").read_text()
    # 本批历史数式仍有意义；当前题面不再使用正交轨线术语。
    assert r"\aitem{092}{压轴}" in source
    assert r"x(y)=y\sqrt{1-4\ln y}" in source
    print("TK092: symbolic identities and endpoints; 39 integration values and 62 intersections passed.")


if __name__ == "__main__":
    main()
