#!/usr/bin/env python3
"""Batch 18 finite diagnostic only. It is NOT a proof, Lean run, or TeX build."""
from __future__ import annotations
import cmath
import math


def check_power_cube() -> None:
    for j in range(0, 301):
        assert (j + 1) ** 3 <= 8 ** j


def check_turan_exponential() -> None:
    for C in (1.0, 0.5, 1600.0):
        D = math.log(max(C, 1.0))
        for a in (1, 2, 3):
            for n in range(1, 12):
                for m in range(0, 22):
                    left_log = -a*m-a*n*D
                    right_log = a*n*math.log(n/(C*(m+n)))
                    assert left_log <= right_log + 1e-9


def check_disc_and_split() -> None:
    for eta in (0.01, 0.05):
        for w in (2*eta+0j, eta+1j*eta, 3*eta+2j*eta):
            u = eta/w
            assert abs(u)**2 <= u.real + 1e-12
        R = 16*math.exp(2)
        eps = 1/R
        u = [0.5+0j, 0.025+0j, 0.001+0j, 0.4+0j]
        S = sum(v.real for v in u)
        near = [v for v in u if abs(v)>=eps]
        n = len(near)
        assert n*eps**2 <= S
        for m in (1, 2, 7):
            for j in range(m+1, m+n+1):
                # A deliberately elementary real-positive sample.
                lower = 2**(-j)*(n/(1600*(m+n)))**n
                rhs = abs(sum(v**j for v in u)) + eps**(j-2)*S
                assert lower <= rhs + 1e-15
                far = [v for v in u if abs(v)<eps]
                assert abs(sum(v**j for v in far)) <= eps**(j-2)*S + 1e-15


def check_log_bounds() -> None:
    for M in (1, 3, 20, 1000, 10**6, 10**12):
        assert math.log(3*M)**2 <= 32*math.sqrt(M)+1e-10
    a, CT = 1, 1600.0
    R = 16*math.exp(a+1)
    eps = 1/R
    D = math.log(max(CT, 1))
    theta = 1/(2*math.log(R))
    kappa = theta*eps**2/(a*(D+1))
    assert 0 < kappa <= theta
    assert 25*(1/(25*R)) == eps
    log_E0 = a*D/eps**2  # log E0 is ~10^5, E0 itself will overflow.
    assert math.isfinite(log_E0) and log_E0 > 10000


if __name__ == "__main__":
    check_power_cube()
    check_turan_exponential()
    check_disc_and_split()
    check_log_bounds()
    print("Batch18 finite and logarithmic regressions passed. NOT proof/Lean/XeLaTeX certification.")
