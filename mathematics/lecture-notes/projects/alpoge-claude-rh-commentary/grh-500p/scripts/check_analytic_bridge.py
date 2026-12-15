#!/usr/bin/env python3
"""Finite numerical diagnostics for GRH chapters 38--42; NOT mathematical proof."""
from __future__ import annotations

import cmath
import math


def check_desmoothing() -> None:
    for y in (2.5, 4.0, 12.1, 40.0):
        for h in (0.01, 0.1, 0.35, 0.5):
            upper = (1 + h) * y
            def a(n: int) -> complex:
                return cmath.exp(1j * 0.23 * n) * math.log(n)

            def Smoothed(v: float) -> complex:
                return sum(a(n) * (v / n - 1)
                           for n in range(2, 100) if n <= v)

            D = y * upper / (upper - y) * (
                Smoothed(upper) / upper - Smoothed(y) / y)
            psi = sum(a(n) for n in range(2, 100) if n <= y)
            assert abs(D - psi) <= (h * y + 1) * math.log(2 * y) + 1e-8


def check_zero_kernel() -> None:
    for rho in (0.51 + 0.3j, 0.75 + 6.0j, 0.999 + 0.0j, 0.9999 + 0.0001j):
        for y in (2.0, 10.0, 100.0):
            for h in (0.05, 0.15, 0.4):
                u = (1 + h) * y
                def F(v: float) -> complex:
                    return v ** (rho - 1) / (rho * (rho - 1))
                diff = y * u / (u - y) * (F(u) - F(y)) - y ** rho / rho
                assert abs(diff) <= 2 * h * y ** rho.real + 1e-6


def is_prime(n: int) -> bool:
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def check_prime_power_removal() -> None:
    for X in (16, 25, 50, 100, 200, 500):
        for m in (3, 5, 8, 11):
            for b in range(1, m):
                if math.gcd(b, m) != 1:
                    continue
                pi = sum(1 for p in range(2, X + 1)
                         if is_prime(p) and p % m == b)
                weighted = 0.0
                for p in range(2, X + 1):
                    if not is_prime(p):
                        continue
                    k, power = 1, p
                    while power <= X:
                        if power % m == b:
                            weighted += 1 / k
                        k += 1
                        power *= p
                assert -1e-8 <= weighted - pi <= 2 * math.sqrt(X) * math.log(X) + 1e-8


if __name__ == "__main__":
    check_desmoothing()
    check_zero_kernel()
    check_prime_power_removal()
    print("Finite diagnostics passed. They do not certify formulas for all parameters or RH/GRH.")
