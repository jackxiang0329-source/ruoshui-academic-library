#!/usr/bin/env python3
"""Finite tests for batch 14. Diagnostics only: NOT Turan/Lean/GRH proof."""
from __future__ import annotations

import cmath
import math


def mobius(n: int) -> int:
    x, p, parity = n, 2, 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity += 1
            if x % p == 0:
                return 0
        p += 1
    if x > 1:
        parity += 1
    return -1 if parity & 1 else 1


def check_lean_parameters() -> None:
    for q in (6, 7, 8, 511, 512, 513, 2048, 10000):
        j = 8 * (q.bit_length())
        n = 2**j
        y = q**3
        assert q**8 <= n <= 256 * q**8
        assert y <= n
        if q >= 512:
            assert 2 * y * n <= q**12


def check_mco_pairs() -> None:
    for y in (2, 4, 7):
        for n in (7, 16):
            for x in range(1, y * n + 1):
                pair_sum = sum(mobius(d) for d in range(1, y + 1)
                               for h in range(1, n + 1) if d * h == x)
                divisor_sum = sum(mobius(d) for d in range(1, min(x, y) + 1)
                                  if x % d == 0 and x // d <= n)
                assert pair_sum == divisor_sum


def check_finite_turan_samples() -> None:
    for n in range(1, 17):
        for m in (0, 1, 2, 5, 13, 50):
            for decay in (0.0, 0.25, 0.8):
                z = [cmath.exp(2j * math.pi * t / n)
                     * (1 if t == 0 else (1 - decay))
                     for t in range(n)]
                maximum = max(abs(sum(w**k for w in z))
                              for k in range(m + 1, m + n + 1))
                lower_bound = (n / (1600 * (m + n))) ** n
                assert maximum + 1e-13 >= lower_bound


def chi_quartic_mod5(x: int) -> complex:
    residue = x % 5
    if residue == 0:
        return 0j
    ind = {1: 0, 2: 1, 4: 2, 3: 3}[residue]
    return (1j) ** ind


def chi_quadratic_mod5(x: int) -> int:
    return {0: 0, 1: 1, 2: -1, 3: -1, 4: 1}[x % 5]


def check_positive_dominant_finite_sums() -> None:
    for sigma in (1.05, 1.4, 2.0):
        for gamma in (-1.2, 0.0, 0.73):
            for k in (0, 1, 3):
                lhs = 0j
                rhs = 0.0
                quad4 = 0.0
                for x in range(2, 401):
                    # Von Mangoldt for a diagnostic finite sum.
                    von = 0.0
                    for prime in range(2, x + 1):
                        if x % prime == 0:
                            power = prime
                            while power < x:
                                power *= prime
                            if power == x:
                                von = math.log(prime)
                                break
                    if not von:
                        continue
                    weight = von * math.log(x) ** k / (x ** sigma)
                    a = chi_quadratic_mod5(x)
                    b = chi_quartic_mod5(x) * cmath.exp(-1j * gamma * math.log(x))
                    principal = 1 if x % 5 else 0
                    rhs += weight * (principal + a)
                    lhs += weight * b * (1 + a)
                    quad4 += weight * (principal + a + b.real * (1 + a))
                assert abs(lhs) <= rhs + 1e-10
                assert quad4 >= -1e-10


if __name__ == "__main__":
    check_lean_parameters()
    check_mco_pairs()
    check_finite_turan_samples()
    check_positive_dominant_finite_sums()
    print("Batch14 finite regression passed; NOT TeX/Lean or mathematical proof verification.")
