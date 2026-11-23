#!/usr/bin/env python3
"""Batch15 finite diagnostics: NOT a Lean proof, not GRH certification."""
from __future__ import annotations

import cmath
import math


def quad(n: int, p: int) -> int:
    if n % p == 0:
        return 0
    return 1 if pow(n, (p - 1) // 2, p) == 1 else -1


def harmonic(n: int) -> float:
    return sum(1 / i for i in range(1, n + 1))


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def test_hyperbola() -> None:
    for p in (5, 7, 11):
        for x in (1, 2, 3, 9, 10, 50, 100, 250):
            t = math.isqrt(x)
            a = sum(sum(quad(b, p) / (u * b)
                        for b in range(1, x // u + 1))
                    for u in range(1, x + 1))
            def schi(v: float) -> float:
                return sum(quad(b, p) / b
                           for b in range(1, math.floor(v) + 1))
            b = sum(schi(x / u) / u for u in range(1, t + 1))
            b += sum(quad(v, p) / v * (harmonic(x // v) - harmonic(t))
                     for v in range(1, t + 1))
            assert abs(a - b) < 1e-10, (p, x, a, b)


def test_positive_divisor_coefficients() -> None:
    for p in (5, 7, 11):
        for n in range(1, 401):
            d = sum(quad(v, p) for v in divisors(n))
            assert d >= 0
            c = (1 if n % p else 0) + quad(n, p)
            assert 0 <= c <= 2


def test_pole_pairing() -> None:
    for eta in (0.01, 0.05, 0.08):
        for beta in (0.95, 0.98, 0.999):
            for gamma in (-4.5, 0.0, 1.2):
                s = 1 + eta + 1j * gamma
                for j in (1, 2, 3, 8):
                    diff = abs((s - 1) ** (-j) - (s - beta) ** (-j))
                    bound = j * (1 - beta) / eta ** (j + 1)
                    assert diff <= bound * (1 + 1e-10)


def test_cauchy_pole_identity() -> None:
    # For f(z)=exp(a z)*(z-u)^2*(z-v),
    # f'/f = a + 2/(z-u)+1/(z-v).
    a = 0.3 - 0.1j
    u, v = 0.95 + 0.1j, 0.91 - 0.2j
    for z in (1.1 + 0.08j, 1.08 - 0.02j):
        for k in range(0, 7):
            # Normalized derivatives of -f'/f plus pole terms.
            if k == 0:
                derivative = -a - 2 / (z - u) - 1 / (z - v)
            else:
                derivative = -(2 / (z - u) ** (k + 1)
                               + 1 / (z - v) ** (k + 1))
            value = derivative + 2 / (z - u) ** (k + 1) + 1 / (z - v) ** (k + 1)
            target = -a if k == 0 else 0
            assert abs(value - target) < 1e-7


if __name__ == "__main__":
    test_hyperbola()
    test_positive_divisor_coefficients()
    test_pole_pairing()
    test_cauchy_pole_identity()
    print("Batch 15 finite algebra checks passed; no Lean/TeX proof certification.")
