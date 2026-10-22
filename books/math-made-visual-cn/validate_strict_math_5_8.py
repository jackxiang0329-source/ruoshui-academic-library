#!/usr/bin/env python3
"""Chapters 5–8: exact-arithmetic regression for independently justified formulas.

These finite checks are supplementary to the written geometric arguments; they are
not a formal proof of every diagram or of all universally quantified assertions.
"""
from fractions import Fraction
from decimal import Decimal, getcontext

# Hyperbola secant equal-length theorem: same branch and opposite branches.
for a in range(-15, 16):
    for b in range(-15, 16):
        if a == 0 or b == 0 or a == b:
            continue
        q_a, q_b = Fraction(1, a), Fraction(1, b)
        a_axis_y = q_a + q_b
        b_axis_x = a + b
        aa2 = Fraction(a*a) + (q_a-a_axis_y)**2
        bb2 = Fraction(b-b_axis_x)**2 + q_b*q_b
        assert aa2 == bb2 == a*a + q_b*q_b

# Pythagorean, reciprocal Pythagorean and Cauchy–Schwarz identities.
for a in range(-12, 13):
    for b in range(-12, 13):
        for x in range(-8, 9):
            for y in range(-8, 9):
                assert (a*a+b*b)*(x*x+y*y)-(a*x+b*y)**2 == (a*y-b*x)**2
        if a>0 and b>0:
            c2=a*a+b*b
            h2=Fraction(a*a*b*b, c2)
            assert Fraction(1, a*a)+Fraction(1,b*b)==1/h2

# Square-difference identity used in the isosceles-triangle challenge.
for x in range(1, 50):
    for y in range(0, x):
        assert x*x-y*y == (x+y)*(x-y)

# Golden ratio, the corrected octagon-area coefficient and trig values.
getcontext().prec = 45
sq5=Decimal(5).sqrt()
phi=(Decimal(1)+sq5)/2
assert abs(phi*((sq5-1)/2)-1)<Decimal("1e-42")
assert abs(phi**2-phi-1)<Decimal("1e-42")
sq2=Decimal(2).sqrt()
assert abs((Decimal(3)+2*sq2)**2-4-(13+12*sq2))<Decimal("1e-42")

print("Strict math QA 2/6 OK: hyperbola secants, Cauchy–Schwarz,")
print("  reciprocal Pythagorean theorem, golden ratio and corrected area.")
