#!/usr/bin/env python3
"""Exact regression checks for Slinko round 2/6 (original pp.51--112).

Only checks explicit arithmetic examples; general mathematics and PDF
visual fidelity still require independent, source-by-source review.
"""
from math import gcd, isqrt


def order_mod(a: int, n: int) -> int:
    assert gcd(a, n) == 1
    x = 1
    for i in range(1, n + 1):
        x = (x * a) % n
        if x == 1:
            return i
    raise AssertionError("No order found")


def miller_rabin_pass(n: int, b: int) -> bool:
    if gcd(b, n) != 1:
        return False
    t = n - 1
    s = 0
    while t % 2 == 0:
        t //= 2
        s += 1
    x = pow(b, t, n)
    if x == 1:
        return True
    for _ in range(s):
        if x == n - 1:
            return True
        x = x*x % n
    return False


def check() -> None:
    # RSA, original p.65; verify worked example and RSA inversion.
    p, q, e, d, m = 101, 113, 4203, 3267, 805
    n, phi = p*q, (p-1)*(q-1)
    assert n == 11413 and phi == 11200
    assert gcd(e, phi) == 1 and e*d % phi == 1
    assert pow(m, e, n) == 6134
    assert pow(6134, d, n) == m
    for a in (0, 1, 101, 113, 805, 11412):
        assert pow(pow(a, e, n), d, n) == a

    # Pseudoprimality, original pp.70-72: the source's claimed counts
    # of 157/158 witnesses for n=169 are inconsistent with its own
    # list of 11 failed bases. Exactly 156 bases expose compositeness.
    n = 169
    fermat_liars = [
        b for b in range(2, n)
        if gcd(b, n) == 1 and pow(b, n-1, n) == 1
    ]
    expected = [19, 22, 23, 70, 80, 89, 99, 146, 147, 150, 168]
    assert fermat_liars == expected
    assert 167 - len(fermat_liars) == 156
    strong_liars = [b for b in range(2, n) if miller_rabin_pass(n, b)]
    assert strong_liars == expected

    # Group examples (orders in groups modulo n).
    assert order_mod(2, 17) == 8
    assert order_mod(2, 13) == 12
    assert order_mod(2, 53) == 52
    assert order_mod(2, 5) == 4
    assert 121 // gcd(121, 110) == 11
    assert gcd(0, 121) == 121

    # Disjoint cycle structures in S_12 (source's p.87 example).
    sigma = [0, 4, 3, 2, 11, 8, 9, 5, 6, 7, 10, 1, 12]
    def cycle(start):
        out = []
        k = start
        while k not in out:
            out.append(k)
            k = sigma[k]
        assert k == start
        return out
    assert cycle(1) == [1, 4, 11]
    assert cycle(2) == [2, 3]
    assert cycle(5) == [5, 8, 6, 9, 7]

    # Complexity example: fast exponentiation 29 = 16+8+4+1.
    assert (29).bit_length() == 5
    assert 4 + 3 == 7

    print("Slinko round 2/6: selected arithmetic regression checks passed")


if __name__ == "__main__":
    check()
