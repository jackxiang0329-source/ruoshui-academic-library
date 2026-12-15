#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent symbolic and numeric regression checks of verified complex-analysis passages.

Usage:
    python3 -m pip install sympy mpmath
    python3 qa_complex_math.py

This script tests selected mathematical identities, not translation completeness,
figure correspondence, or XeLaTeX compileability.
"""
import math

import mpmath as mp
import sympy as sp

z = sp.symbols("z")
I = sp.I
passed = 0


def check(label, actual, expected):
    global passed
    residual = sp.simplify(actual - expected)
    if residual != 0:
        raise AssertionError(f"{label}: got {actual}; expected {expected}; residual {residual}")
    passed += 1
    print(f"PASS [{passed:02}] {label}")


# Original printed p359, Section 3.8 exercise 12: source claims an incorrect 6.
# The maximum of |z^2+4z-1| on the unit disc is 2 sqrt(5).
check("p359 exercise 12 corrected maximum", sp.sqrt(16 + 4), 2 * sp.sqrt(5))

# p359, ex 11, |sin(x+iy)|^2 = sin^2 x + sinh^2 y.
x, y = sp.symbols("x y", real=True)
check(
    "p359 exercise 11 identity",
    sp.expand_trig(
        sp.sin(x + I * y) * sp.conjugate(sp.sin(x + I * y))
    ).expand(complex=True).trigsimp(),
    sp.sin(x) ** 2 + sp.sinh(y) ** 2,
)
check(
    "p359 exercise 11 maximum",
    sp.sqrt(1 + sp.sinh(2 * sp.pi) ** 2),
    sp.cosh(2 * sp.pi),
)

# p354, Example 111.
g = (z + 1) / (z + 2 * I)
check(
    "p354 Example 111 second derivative",
    sp.diff(g, z, 2).subs(z, 0),
    sp.Rational(1, 2) + I / 4,
)

# p373, exercise 3, residue of a double-pole rational function.
check(
    "p373 exercise 3 residue",
    sp.residue((z ** 3 + z ** 2) / (z - 1) ** 2, z, 1),
    5,
)

# p374, exercise 12.
check(
    "p374 exercise 12(a) residue",
    sp.residue((z ** 2 + 1) / z, z, 0),
    1,
)
check(
    "p374 exercise 12(b) residue",
    sp.residue(sp.sin(z) / z ** 4, z, 0),
    -sp.Rational(1, 6),
)

# p374, ex 14(a): e^(4/z-2) has residue 4e^-2 at 0.
t = sp.symbols("t")
first_coeff = sp.expand(sp.series(sp.exp(4 * t), t, 0, 3).removeO()).coeff(t, 1)
check(
    "p374 exercise 14(a) essential singularity residue",
    sp.exp(-2) * first_coeff,
    4 * sp.exp(-2),
)

# p374, ex 14(b): f=e^z/(z^2(z+2)), poles 0 and -2.
f = sp.exp(z) / (z ** 2 * (z + 2))
check(
    "p374 exercise 14(b) sum of enclosed residues",
    sp.residue(f, z, 0) + sp.residue(f, z, -2),
    (1 + sp.exp(-2)) / 4,
)

# p374, ex 16: tan z poles at +- pi/2 inside |z|=2.
check(
    "p374 exercise 16 tan residues",
    sp.residue(sp.tan(z), z, sp.pi / 2) +
    sp.residue(sp.tan(z), z, -sp.pi / 2),
    -2,
)

# p375, ex 18, annular logarithm on 1<|z|<2.
# L=log(-2)+log(1-z/2)-log(1-1/z) defines a branch.
F = z * (2 - z) / (1 - z)
Lprime = sp.diff(sp.log(1 - z / 2) - sp.log(1 - 1 / z), z)
check(
    "p375 exercise 18 logarithmic-derivative identity",
    Lprime,
    sp.diff(F, z) / F,
)

# p372, trigonometric integral, checked symbolically through residues.
h = (z ** 2 - 1) ** 2 / (z ** 2 * (2 * z + 1) * (z + 2))
check(
    "p372 trigonometric residue sum",
    sp.residue(h, z, 0) + sp.residue(h, z, -sp.Rational(1, 2)),
    -sp.Rational(1, 2),
)
mp.mp.dps = 35
numeric = mp.quad(lambda theta: mp.sin(theta)**2 / (5 + 4 * mp.cos(theta)),
                  [0, mp.pi, 2 * mp.pi])
if abs(numeric - mp.pi / 4) > mp.mpf("1e-29"):
    raise AssertionError(f"p372 integral got {numeric}, not pi/4")
passed += 1
print(f"PASS [{passed:02}] p372 trigonometric integral numeric cross-check")

print(f"PASS: {passed} independent symbolic/numeric checks")
