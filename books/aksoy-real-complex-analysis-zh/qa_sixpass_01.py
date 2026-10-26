#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Six-pass QC / pass 1: repeatable checks of printed pp1--66.

Run: python3 qa_sixpass_01.py
Only checks concrete identities/counterexamples. It does NOT certify every proof.
"""
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(20261024)

# Theorem 9, uniform proof with negative as well as positive endpoints.
for _ in range(1000):
    a, b = sorted([rng.uniform(-30, 30), rng.uniform(-30, 30)])
    q = int(1 / (b-a)) + 2
    p = int((q*a)//1) + 1
    assert a < p/q < b, (a, b, p, q)
print("PASS: 1000 rational-density interval instances")

# Exercise 10 on original p37: arbitrary bounded real sets, four-corner rule.
for _ in range(400):
    A = set(rng.sample(range(-30, 31), rng.randint(1, 15)))
    B = set(rng.sample(range(-30, 31), rng.randint(1, 15)))
    vals = [a*b for a, b in product(A, B)]
    corners = [min(A)*min(B), min(A)*max(B),
               max(A)*min(B), max(A)*max(B)]
    assert min(vals) == min(corners) and max(vals) == max(corners)
assert max(a*b for a, b in product([-2, -1], [-2, -1])) == 4
print("PASS: 400 signed four-corner sup/inf tests and original counterexample")

# Finite field Z5, original p27.
units = {x: next(y for y in range(1, 5) if x*y % 5 == 1)
         for x in range(1, 5)}
assert units == {1: 1, 2: 3, 3: 2, 4: 4}
print("PASS: Z5 inverse table")

# Definition of convergent sequence, Example 21, printed p40:
# x_n = (2n+3)/(n+5), |x_n-2| = 7/(n+5).
# eps=1/10: N=65 does NOT satisfy strict inequality; N=66 does.
assert Fraction(7, 66+5) < Fraction(1, 10)
assert Fraction(7, 65+5) == Fraction(1, 10)
print("PASS: epsilon-N strict threshold for Example 21")

# Original p55, telescoping series.
for n in range(1, 300):
    assert Fraction(1, n*(n+1)) == Fraction(1, n) - Fraction(1, n+1)
print("PASS: 299 telescoping-series identity tests")

# Theorem 21, Cauchy condensation:
# sum_{n<2^{k+1}} a_n <= sum_{j=0}^k 2^j a_{2^j}
# for nonnegative decreasing a_n=n^{-p}.
for exponent in (1, 2, 3):
    for k in range(1, 8):
        a = lambda n: 1 / n**exponent
        partial_sum = sum(a(i) for i in range(1, 2**(k+1)))
        condensed = sum(2**j*a(2**j) for j in range(0, k+1))
        assert partial_sum <= condensed + 1e-12, (exponent, k)
print("PASS: 21 Cauchy-condensation upper block inequalities")

# p29, parity of integer squares.
assert all(n*n % 2 == n % 2 for n in range(1, 500))
print("PASS: 499 integer-square parity tests")
print("PASS: six-pass QC 1/6 arithmetic regression checks complete")
