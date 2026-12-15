#!/usr/bin/env python3
"""Finite regression only: Gram, Mobius, special principal detector.
No L-function zero verification, Lean proof, or XeLaTeX compile."""
from __future__ import annotations

import cmath
import math


def mobius(n: int) -> int:
    p, parity, m = 2, 0, n
    while p * p <= m:
        if m % p == 0:
            parity += 1
            m //= p
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        parity += 1
    return -1 if parity % 2 else 1


def chi5(n: int) -> int:
    return {0: 0, 1: 1, 2: -1, 3: -1, 4: 1}[n % 5]


def test_truncated_mobius() -> None:
    for chi in (chi5, lambda n: 1):
        for W, N in ((3, 8), (4, 16), (7, 32)):
            z = 1.27 + 0.43j
            P = sum(chi(n) * n ** (-z) for n in range(1, N + 1))
            MW = sum(mobius(d) * chi(d) * d ** (-z) for d in range(1, W + 1))
            tail = 0j
            for n in range(W + 1, W * N + 1):
                coeff = sum(mobius(d) for d in range(1, W + 1)
                            if n % d == 0 and n // d <= N)
                tail += coeff * chi(n) * n ** (-z)
            assert abs(P * MW - (1 + tail)) < 1e-10
            if N & (N - 1) == 0:
                blocks = []
                V = W
                while V < W * N:
                    blocks.append(sum(
                        sum(mobius(d) for d in range(1, W + 1)
                            if n % d == 0 and n // d <= N)
                        * chi(n) * n ** (-z)
                        for n in range(V + 1, 2 * V + 1)))
                    V *= 2
                assert abs(tail - sum(blocks)) < 1e-10


def test_complex_gram() -> None:
    for V in (5, 11, 23):
        indices = list(range(V + 1, 2 * V + 1))
        vectors = [[cmath.exp(1j * (i + 1) * n / 17) / (n ** (0.1 + i / 20))
                    for n in indices] for i in range(6)]
        b = [cmath.exp(1j * n / 11) / (1 + n) for n in indices]
        gram = [[sum(x * y.conjugate() for x, y in zip(vectors[i], vectors[j]))
                 for j in range(6)] for i in range(6)]
        delta = max(sum(abs(x) for x in row) for row in gram)
        left = sum(abs(sum(x * y for x, y in zip(v, b))) ** 2 for v in vectors)
        right = delta * sum(abs(x) ** 2 for x in b)
        assert left <= right + 1e-9


def test_divisor_square() -> None:
    def d(n: int) -> int:
        return sum(n % k == 0 for k in range(1, n + 1))
    running = 0
    for x in range(1, 181):
        running += d(x) ** 2
        assert running <= x * (1 + math.log(x)) ** 3 + 1e-8


def test_principal_working_character() -> None:
    # A principal character mod 8 is NOT the constant 1 detector.
    principal_mod8 = lambda n: 1 if n % 2 else 0
    assert principal_mod8(2) == 0 and (lambda n: 1)(2) == 1

    def chi_minus4(n: int) -> int:
        return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
    def chi_2(n: int) -> int:
        return 0 if n % 2 == 0 else (1 if n % 8 in (1, 7) else -1)
    for n in range(1, 100):
        if math.gcd(n, 8) == 1:
            assert (1 + chi_minus4(n)) * (1 + chi_2(n)) >= 0


def test_density_exponents() -> None:
    for x in (512, 1024, 100000):
        j = 8 * (math.floor(math.log2(x)) + 1)
        log_n = j * math.log(2)
        assert 8 * math.log(x) - 1e-8 <= log_n <= math.log(256) + 8 * math.log(x) + 1e-8
        # max block is V = W*N; 2V <= X^12 in the used range
        assert math.log(2) + 3 * math.log(x) + log_n <= 12 * math.log(x) + 1e-8


if __name__ == "__main__":
    test_truncated_mobius()
    test_complex_gram()
    test_divisor_square()
    test_principal_working_character()
    test_density_exponents()
    print("Finite density/Gram regression passed; not a zero-density or GRH proof.")
