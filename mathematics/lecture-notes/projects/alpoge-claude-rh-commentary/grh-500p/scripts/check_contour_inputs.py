#!/usr/bin/env python3
"""Finite sanity checks for chapters 42--47; never a proof or GRH verification."""
from __future__ import annotations

import math


def prime_divisors(n: int) -> list[int]:
    ans = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return ans


def test_euler_correction():
    sigma = 19 / 20
    for m in range(3, 1000):
        term = sum(math.log(p) / (p ** sigma - 1)
                   for p in prime_divisors(m))
        assert term <= 2 * math.log(m) + 1e-12


def select_midpoint(left: float, right: float, obstacles: list[float]):
    r = len(obstacles)
    points = [left + (j + 0.5) * (right - left) / (r + 1)
              for j in range(r + 1)]
    point = max(points, key=lambda p: min((abs(p - a) for a in obstacles), default=math.inf))
    return point, (right - left) / (2 * (r + 1))


def test_enlarged_obstacles():
    kappa = 1 / 20
    T = 30.0
    # Include a zero outside the vertical candidate strip, close to its endpoint,
    # and a zero just outside [T,T+1] but within distance 1 of the contour.
    zeros = [
        (1 - kappa - 1e-7, T - 0.25),
        (1 - 3 * kappa / 4 + 1e-7, T + 1.5),
        (1 - kappa + kappa / 8, T + 0.4),
        (0.75, -T - 1.2),
        (0.6, 0.0),
    ]
    re_obstacles = [beta for beta, gamma in zeros if abs(gamma) <= T + 2]
    im_obstacles = [abs(gamma) for beta, gamma in zeros if T - 1 <= abs(gamma) <= T + 2]
    sigma, dv = select_midpoint(1 - kappa, 1 - 3 * kappa / 4, re_obstacles)
    height, dh = select_midpoint(T, T + 1, im_obstacles)
    assert all(abs(sigma - beta) + 1e-10 >= dv for beta in re_obstacles)
    assert all(abs(height - gamma) + 1e-10 >= dh for gamma in im_obstacles)
    assert 1 - kappa <= sigma <= 1 - 3 * kappa / 4
    assert T <= height <= T + 1


def test_far_regime_in_logs():
    kappa, D, ca, lam = 1 / 20, 5, 0.01, 500
    C0 = max(5, (26 * D + 20) / kappa)
    L = C0 * lam * math.log(lam + 2) + 10
    assert ca * math.sqrt(L) < lam
    # m is never materialized: all checks use logarithms of huge quantities.
    log_upper_mT = math.log(2) + 13 * lam
    log_poly_term = D * log_upper_mT - kappa * L / 2
    assert log_poly_term <= D * math.log(2) - 10 * lam
    Hbound = 14 * lam
    log_second_term = math.log(L + math.log(2)) + 2 * math.log(Hbound) - 12 * lam
    assert log_second_term < -8 * lam + math.log(196 * (1 + ca ** -2))


def test_abel_relative_scaling():
    # If D=A*eta/phi*E and M>=eta*X/(2phi log X),
    # the first relative error term must be 10*A*E, independent of phi/eta.
    for phi, eta, A, E in ((8, 0.5, 3, 0.001), (120, 1e-5, 7, 0.01)):
        D = A * eta * E / phi
        ratio = 10 * phi * D / eta
        assert abs(ratio - 10 * A * E) < 1e-12


if __name__ == "__main__":
    test_euler_correction()
    test_enlarged_obstacles()
    test_far_regime_in_logs()
    test_abel_relative_scaling()
    print("Finite checks passed. No TeX compile, Lean check, or GRH claim.")
