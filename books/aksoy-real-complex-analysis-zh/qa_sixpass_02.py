#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Six-pass rigorous audit / pass 2: arithmetic and symbolic regression tests.

Install: pip install sympy mpmath
Run: python3 qa_sixpass_02.py
This does not replace mathematical proof, original-PDF inspection or XeLaTeX.
"""
from fractions import Fraction

import mpmath as mp
import sympy as sp

passed = 0


def confirm(condition, title):
    global passed
    if not condition:
        raise AssertionError(title)
    passed += 1


# Chapter 1 §1.8, exercise 11: the stronger bound L/(2n) is sharp for f(x)=Lx.
for L in (1, 2, 5):
    for n in range(1, 41):
        right = sum(Fraction(L*i, n*n) for i in range(1, n+1))
        exact = abs(Fraction(L, 2) - right)
        confirm(exact == Fraction(L, 2*n), f"sharp quadrature bound L={L}, n={n}")

# §1.8, exercise 12: integrate sin(x)/x on arbitrary [A,B]; the
# rigorous universal tail estimate is |int_A^B sin(x)/x dx| <= 2/A.
mp.mp.dps = 40
for A in (2, 4, 8, 16, 32):
    for B in (A+1, A+4):
        value = mp.quad(lambda x: mp.sin(x)/x, [A, B])
        confirm(abs(value) <= mp.mpf(2)/A + mp.mpf("1e-35"),
                f"Dirichlet tail bound A={A}, B={B}")

# §1.7 inverse function theorem at a regular interior point.
x = sp.symbols("x", positive=True)
g = x**sp.Rational(1, 3)
confirm(sp.simplify(sp.diff(g, x).subs(x, 1) - sp.Rational(1, 3)) == 0,
        "inverse of x^3 at x=1")
confirm(sp.simplify(sp.diff(sp.log(x), x).subs(x, sp.E) - sp.exp(-1)) == 0,
        "inverse of exp at x=e")

# §1.5 connected intersection: two individually connected unit circles
# can intersect in a disconnected two-point set.
xx, yy = sp.symbols("xx yy", real=True)
points = sp.solve([
    (xx+sp.Rational(1, 2))**2 + yy**2 - 1,
    (xx-sp.Rational(1, 2))**2 + yy**2 - 1,
], (xx, yy))
confirm(set(points) == {(0, sp.sqrt(3)/2), (0, -sp.sqrt(3)/2)},
        "two intersecting connected circles yield disconnected intersection")

print(f"PASS: {passed} deterministic math regression checks (120 quadrature, "
      "10 oscillatory integral, 2 inverse derivatives, 1 plane intersection).")
