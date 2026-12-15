#!/usr/bin/env python3
"""Deterministic sanity tests. These DO NOT certify the mathematical proof."""
from __future__ import annotations

from itertools import combinations_with_replacement
from math import log, inf
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def greedy_window(U: float, B: float, labels: tuple[float, ...]):
    """Proof algorithm for square-window avoidance (all variables in log scale)."""
    assert U > 0 and B >= 1
    current = U
    left = list(labels)
    removals = 0
    while True:
        obstructions = [a for a in left if current / (2 * B) < a <= current]
        if not obstructions:
            return current / 2, removals
        left.remove(obstructions[0])
        current /= 2 * B
        removals += 1
        assert removals <= len(labels)


def intersects(y: float, a: float, B: float) -> bool:
    """Closed [y,2y] intersects half-open [a,Ba)."""
    left = max(y, a)
    return left <= 2 * y and left < B * a


def valuation(n: int, ell: int) -> float:
    if n == 0:
        return inf
    count = 0
    n = abs(n)
    while n % ell == 0:
        count += 1
        n //= ell
    return count


def test_bad_twists():
    for ell in (2, 3, 5, 7):
        for Z in range(1, 51):
            b = 0
            while ell ** (b + 1) <= Z:
                b += 1
            for s in range(-20, 81):
                bad = [j for j in range(1, Z + 1) if valuation(s - j, ell) > b]
                assert len(bad) <= 1, (ell, Z, s, bad)


def test_common_window():
    labels = (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 4.0, 8.0)
    for U in (1.0, 2.0, 5.0, 8.0, 20.0):
        for B in (1.0, 1.5, 2.0, 3.0, 10.0):
            for R in range(4):
                for subset in combinations_with_replacement(labels, R):
                    y, removals = greedy_window(U, B, subset)
                    J = 2 * (2 * B) ** R
                    assert y + 1e-12 >= U / J
                    assert 2 * y <= U + 1e-12
                    assert removals <= R
                    assert not any(intersects(y, a, B) for a in subset), (U, B, subset, y)


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def test_chebyshev():
    running = 0.0
    for n in range(1, 601):
        if prime(n):
            running += log(n)
        assert running <= n * log(4) + 1e-10


def test_exponent_notation():
    # A finite-parameter witness to the *notational* distinction,
    # not a replacement for the asymptotic theorem in chapter 28.
    import math

    eps = 0.5
    x = 1_000_000.0
    C, K = 2.0, 3.0
    logs = [
        math.log(math.log(2.0) + C) + x ** (4 * eps / 5),
        math.log(K) + 8 * x ** (eps / 4),
        2 * C * x ** (eps / 4),
    ]
    vmax = max(logs)
    log_total = vmax + math.log(sum(math.exp(z - vmax) for z in logs))
    correct_target_log = x ** eps / 2
    incorrect_target_log = x ** (eps / 2)
    assert log_total < correct_target_log, (log_total, correct_target_log)
    assert log_total > incorrect_target_log, (log_total, incorrect_target_log)


def test_crt_pair():
    """Finite consistency test only; it does not produce required primes."""
    from math import gcd

    for z in range(2, 61):
        pz = 1
        for p in range(3, z + 1):
            if prime(p):
                pz *= p
        for q in range(3, 120):
            if prime(q) and q % 8 == 3:
                Q = q * pz
                b = (7 + 16 * ((-8 * pow(16, -1, Q)) % Q)) % (16 * Q)
                assert b % 16 == 7
                assert b % Q == Q - 1
                assert gcd(b, 16 * Q) == 1
                assert (b + 1) % q == 0
                assert all((b + 1) % p == 0 for p in range(3, z + 1) if prime(p))


def test_threehalf_transport():
    # Check in log-space: the genuine scales can exceed floating-point range.
    import math

    for eps in (0.01, 0.1):
        a = 2 + 8 * eps
        for c in (1, 2, 32):
            logk = math.log(c) / a
            logW = max(math.log(2), 3 * logk, 400 * logk)
            logZ = logk + logW
            for logx in (logZ, 1.25 * logZ, 1.5 * logZ):
                logy = logx - logk
                assert logW - 1e-10 <= logy <= 2 * logW + 1e-10
                e = math.ceil(a * logy / math.log(2))
                logvalue = math.log(c) + e * math.log(2)
                assert a * logx <= logvalue + 1e-10
                assert logvalue <= a * logx + math.log(2) + 1e-10
                assert 401 * logy >= 400 * logx - 1e-10


def test_smoothed_identity():
    # Synthetic finite coefficients; checks algebraic cancellation, not L-functions.
    for Z in (10, 25, 40):
        a = {n: ((n * 13) % 17 - 8) / (n + 1) for n in range(1, Z + 1)}
        for y in (2.0, 3.5, float(Z) - 0.25, float(Z)):
            for derivative_ratio in (-1.25, 0.0, 2.75):
                S = sum(a[n] * min(1.0, y / n) for n in range(1, Z + 1))
                T = -derivative_ratio - sum(a[n] / n for n in range(1, Z + 1))
                G = sum(a[n] * (y / n - 1) for n in range(1, Z + 1) if n <= y) + y * derivative_ratio
                assert abs(G - (-S - y * T)) < 1e-9


def test_prime_injection():
    from math import gcd

    F0 = 8
    conductors = (1, 3, 4, 5, 7, 8)
    prime_candidates = tuple(p for p in range(F0 + 1, 61) if prime(p))
    # For distinct large primes, all f*p from f<=F0 are disjoint.
    for i, p in enumerate(prime_candidates):
        for q in prime_candidates[i + 1:]:
            assert set(f * p for f in conductors).isdisjoint(set(f * q for f in conductors))
        assert all(gcd(f, p) == 1 for f in conductors)


def static_tex_inputs():
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    paths = re.findall(r"\\input\{([^}]+)\}", main)
    assert len(paths) >= 68, paths
    for path in paths:
        file = ROOT / (path + ".tex")
        assert file.is_file(), path
        src = file.read_text(encoding="utf-8")
        assert "\\chapter{" in src, path
        assert "核验边界" in src or "\\begin{auditnote}" in src, path


if __name__ == "__main__":
    test_bad_twists()
    test_common_window()
    test_chebyshev()
    test_exponent_notation()
    test_crt_pair()
    test_threehalf_transport()
    test_smoothed_identity()
    test_prime_injection()
    static_tex_inputs()
    print("Finite-parameter sanity checks passed; no proof or PDF certification implied.")
