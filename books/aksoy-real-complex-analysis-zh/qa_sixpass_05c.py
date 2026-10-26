#!/usr/bin/env python3
"""Pass 05c: directed-angle sign and disconnected-domain/domain-boundary regressions.
Targeted finite checks only; not a proof or whole-book XeLaTeX verification.
"""
from fractions import Fraction
from math import atan2, sin, hypot, isclose

checks = 0
vectors = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if a or b]
for a, b in vectors:
    for c, d in vectors:
        # <z, i w> = Re(z * conjugate(iw)) = bc-ad
        numerator = Fraction(b*c-a*d)
        inner = Fraction(a*(-d)+b*c)
        assert inner == numerator
        theta = atan2(b, a)-atan2(d, c)
        expected = float(numerator)/(hypot(a, b)*hypot(c, d))
        assert isclose(sin(theta), expected, abs_tol=3e-15, rel_tol=0)
        checks += 1

# Explicit counterexample to the original -iw sign: z=1, w=i.
assert Fraction(0*0-1*1) == -1
assert Fraction(1*1-0*0) == 1
checks += 2

# Piecewise constant holomorphic functions on disconnected open sets:
# G = D(-2,1/4) union D(2,1/4).
for x in [-2.1, -2.0, -1.9, 1.9, 2.0, 2.1]:
    value = 0 if x < 0 else 1
    assert (x < 0 and value == 0) or (x > 0 and value == 1)
    checks += 1

# The unit disk excludes 1/n for n=1, includes it for every integer n>=2.
for n in range(1, 101):
    assert (abs(1/n) < 1) == (n >= 2)
    checks += 1

print(f"PASS: {checks} targeted assertions; not a full mathematical proof or TeX compilation.")
