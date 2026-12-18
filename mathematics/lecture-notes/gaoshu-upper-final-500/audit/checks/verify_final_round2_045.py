"""第45批：独立积分复核 TK088 水压力和逆水位分类。"""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp


def main():
    y, h = sp.symbols("y h", positive=True)
    half, twothirds = sp.Rational(1, 2), sp.Rational(2, 3)
    strip = 2*y*(h-y)
    for u, expected_f, expected_b in [
        (h, h**3/3, h/2), (1, h-twothirds, twothirds-1/(18*(h-twothirds)))
    ]:
        f = sp.integrate(strip, (y, 0, u))
        b = sp.cancel(sp.integrate(y*strip, (y, 0, u))/f)
        assert sp.simplify(f-expected_f) == sp.simplify(b-expected_b) == 0

    low, high = h/2, twothirds-1/(18*(h-twothirds))
    d = sp.symbols("d")
    for expr, expected in [(low, 0), (high, -3)]:
        assert expr.subs(h, 1) == half
        assert sp.limit((expr.subs(h, 1+d)-half)/d, d, 0) == half
        assert sp.limit((sp.diff(expr, h).subs(h, 1+d)-half)/d, d, 0) == expected
    assert sp.limit(high, h, sp.oo) == twothirds

    # Newton--Cotes 三节点积分独立算每个压力与一阶矩（两项均为三次以下多项式）。
    def measure(height):
        end = min(height, Q(1))
        points = (0, end/2, end)
        weights = (1, 4, 1)
        f, m = (end/6*sum(k*t**power*2*t*(height-t) for k, t in zip(weights, points))
                for power in (0, 1))
        return f, m/f

    for i in range(1, 181):
        ht = Q(i, 90)
        f, b = measure(ht)
        assert f == (ht**3/3 if ht <= 1 else ht-Q(2, 3))
        assert b == (ht/2 if ht <= 1 else Q(2, 3)-1/(18*(ht-Q(2, 3))))
    for i in range(1, 120):
        a = Q(i, 180)
        ht = 2*a if a <= Q(1, 2) else Q(2, 3)+1/(18*(Q(2, 3)-a))
        assert measure(ht)[1] == a
    src = (Path(__file__).resolve().parents[2]/"01-fill.tex").read_text()
    assert r"\aitem{088}{较难综合}{三角闸板的分段水压力、合力高度与临界水位}" in src
    print("TK088: symbolic integrals and junction; 180 exact pressure/height checks, 119 inverse levels passed.")


if __name__ == "__main__":
    main()
