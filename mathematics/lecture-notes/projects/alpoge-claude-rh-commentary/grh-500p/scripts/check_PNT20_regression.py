#!/usr/bin/env python3
"""Batch20 finite regression for PNT near/glue/Abel/prime relative/sharp kernel.

Diagnostic only. NOT a proof, a Lean kernel replay, or a XeLaTeX build.
All constants are tested from source-aligned equations.
"""
from __future__ import annotations
import cmath
import math


def check_near_range() -> int:
    cases = 0
    for c in (0.08, 0.4, 2.0):
        for cZ in (0.001, 0.02, 0.05):
            cA = min(c / 4, cZ)
            d = min(c / 2, 0.4)
            assert 2 * cA + d <= c + 1e-12
            assert 2 * cA + d <= 0.5 + 1e-12
            for M in (8.0, 16.0, 128.0):
                for sy in (math.log(M) / cA, 1.2 * math.log(M) / cA):
                    assert 2 * math.log(M) - c * sy <= -d * sy + 1e-10
                    assert 2 * math.log(M) - sy / 2 <= -d * sy + 1e-10
                    cases += 1
    return cases


def check_glue() -> int:
    count = 0
    for c, cp, cA in ((0.3, 0.01, 0.01), (1, 1, 0.05)):
        d = min(c, cp)
        for ell in (2.1, 3.3, 5.7):
            for L in (2, 30, 100, 2000):
                s = math.sqrt(L)
                n = ell <= cA * s
                lhs = math.exp(-c * s) if n else math.exp(-cp * L / ell)
                rhs = math.exp(-d * s) + math.exp(-d * L / ell)
                assert lhs <= rhs + 1e-12
                count += 1
    return count


def check_sharp_kernel() -> int:
    cases = 0
    for rho in (0.51 + 0.01j, 0.7 + 3.0j, 0.99 + 0.5j,
                0.95 + 40j, 0.6 - 10j):
        for delta in (0.001, 0.02, 0.1, 0.5):
            kern = (1 + delta) / delta * (
                cmath.exp((rho - 1) * math.log1p(delta)) - 1
            ) / (rho - 1) - 1
            # Near delta=0 numerical cancellation; use slack.
            assert abs(kern) <= 2 * delta * abs(rho) + 1e-9
            for y in (2.0, 10.0):
                principal = y * ((1 + delta) / delta * math.log1p(delta) - 1)
                assert abs(principal) <= delta * y + 1e-10
                cases += 1
    return cases


def check_pi_exponents() -> int:
    cases = 0
    for c in (0.01, 0.1, 0.4, 2):
        d = min(c / 2, c*c / 2)
        for ell in (2, 3.5, 5):
            for L in (16*ell, 20*ell, 50*ell):
                for u in (L/2, 0.75*L, L):
                    left = math.exp(-c*u/ell) + math.exp(-c*math.sqrt(u))
                    right = math.exp(-d*L/ell) + math.exp(-math.sqrt(d*L))
                    assert left <= right + 1e-12
                    cases += 1
    return cases


def check_pi_small_terms_log() -> int:
    cases=0
    for d in (0, 0.001, 0.2, 3):
        for ell in (2, 4, 12):
            for L in (16*ell, 25*ell, 40*ell):
                # extreme eta=c_eta * e^-ell, phi=e^ell
                # cancel c_eta in logarithms.
                lhs = math.log(44) + L/2 + math.log(L)
                rhs = math.log(2816) + 2*d - math.sqrt(d*L) + L - 2*ell - math.log(L)
                assert lhs <= rhs + 1e-10
                cases += 1
    return cases


if __name__ == "__main__":
    count = sum((
        check_near_range(),
        check_glue(),
        check_sharp_kernel(),
        check_pi_exponents(),
        check_pi_small_terms_log()
    ))
    print(f"Batch20 {count} finite numerical checks passed.")
    print("Finite tests are NOT a substitute for a written proof / Lean replay.")
