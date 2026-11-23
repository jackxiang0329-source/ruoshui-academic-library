#!/usr/bin/env python3
"""Finite log-space regression checks for chapters 48--51. NOT a proof."""
from __future__ import annotations

import math


def check_log_scale():
    for m in (8, 13, 97, 10**3, 10**5):
        ell = math.log(m * (m**12 + 3))
        base = math.log(m)
        assert 13*base <= ell <= 14*base
        for eta in (0.1, 0.001, 1e-15):
            delta = eta / base
            assert delta * ell**3 <= 14 * eta * ell**2 + 1e-8


def check_two_regimes():
    # Explicitly TEST the two elementary exponent absorptions;
    # actual zero density and DH statements are NOT tested.
    c1, c2, a0 = 0.25, 0.7, 0.3
    B = math.ceil(6 + 4 * math.log(14 / c1) / math.log(2))
    c = min(a0 / 4, c2 * B * math.log(2) / 8)
    for m in (8, 97, 1000, 10**5):
        ell = math.log(m * (m**12 + 3))
        u = max(
            25,
            24 + 2 * (11 + B) * math.log(ell) / a0,
            24 + 4 / c2,
            24 + 88 / (B*c2),
        ) + 10
        for eta in (1.0, ell**(-B) * 2, ell**(-B) / 2, 1e-200):
            H = -math.log(eta)
            a = a0 if eta >= ell**(-B) else c2 * H / 2
            if eta < ell**(-B):
                assert 14 * eta * ell**2 < c1
                assert (u - 24) * c2 / 4 >= 1
            # Compare after dividing both sides by the same C_W,
            # so no guessed input constant is involved.
            upper_log = 11 * math.log(ell) - a * (u - 24)
            target_log = math.log(eta) + 24*c - c*u
            assert upper_log <= target_log + 1e-9, (
                m, eta, upper_log, target_log
            )


def check_shifted_bins():
    # A fractional gap cannot be silently rounded down to 0.
    a, u = 0.2, 150
    exact_first = math.exp(-a * u)
    wrong_rounded_first = math.exp(0)
    assert exact_first < wrong_rounded_first
    # Geometric-layer algebra in log-space.
    for u in (25, 30, 150):
        for a in (0.1, 1.2, 4.6):
            series = sum(math.exp(-(u-24) * (a+j)) for j in range(100))
            formula = math.exp(-(u-24)*a) / (1-math.exp(-(u-24)))
            assert abs(series-formula) <= 1e-11 * max(1, formula)


def check_siegel_scale():
    for m in (8, 11, 100, 1000):
        d = 0.125
        eta = min(1.0, d*math.log(m)/m)
        c_eta = min(1.0, d*math.log(8))
        assert eta >= c_eta/m


if __name__ == "__main__":
    check_log_scale()
    check_two_regimes()
    check_shifted_bins()
    check_siegel_scale()
    print("Finite log-scale regression passed; no RH, zero-density or DH proof.")
