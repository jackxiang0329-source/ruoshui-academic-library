#!/usr/bin/env python3
"""Reproducible exact/numeric checks for Steinerberger Chinese draft, Chapters 1--3.
Only standard library; this script never modifies user files or writes outputs.
A passing script does not imply full mathematical/textual QA of the book.
"""
from math import comb, exp, factorial, isqrt, lgamma, log, pi, sqrt


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def accelerated_collatz(n):
    """Return all terms, starting with n and ending with the first 1."""
    assert n >= 1
    out = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        out.append(n)
    return out


def ulam_first(n):
    values = [1, 2]
    for _ in range(n - len(values)):
        candidate = values[-1] + 1
        while sum(x + y == candidate for i, x in enumerate(values)
                  for y in values[i + 1:]) != 1:
            candidate += 1
        values.append(candidate)
    return values[:n]


def reverse_digits(n):
    return int(str(n)[::-1])


def test_book():
    # Chapter 1: compare the exact four-segment barrier's stated length.
    length = sqrt(2) + sqrt(3 / 2)
    assert 2.63 < length < 2.64

    # Chapter 2: exact binomial identities, Wilson, Catalan and Brocard samples.
    for n in range(2, 51):
        assert ((factorial(n - 1) + 1) % n == 0) == is_prime(n)
        for k in range(1, n):
            assert comb(n, k) == comb(n - 1, k - 1) + comb(n - 1, k)
            assert comb(n, k) == comb(n, n - k)
    for n in range(1, 26):
        assert comb(2 * n, n) // (n + 1) == (
            comb(2 * n, n) - comb(2 * n, n + 1)
        )
    assert [n for n in range(1, 21)
            if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1] == [4, 5, 7]
    assert [comb(a, b) for a, b in [
        (3003, 1), (78, 2), (15, 5), (14, 6),
        (14, 8), (15, 10), (78, 76), (3003, 3002)
    ]] == [3003] * 8
    assert abs(exp(.5 * log(1000) + lgamma(2001)
                   - 2 * lgamma(1001) - 1000 * log(4))
               - 1 / sqrt(pi)) < 0.0001

    # Chapter 3: 196 first iterates, Ulam sequence, Collatz exact counts.
    seq = [196]
    for _ in range(7):
        seq.append(seq[-1] + reverse_digits(seq[-1]))
    assert seq == [196, 887, 1675, 7436, 13783, 52514, 94039, 187088]
    assert ulam_first(18) == [
        1, 2, 3, 4, 6, 8, 11, 13, 16, 18, 26, 28,
        36, 38, 47, 48, 53, 57
    ]
    c27 = accelerated_collatz(27)
    assert len(c27) == 71 and max(c27) == 4616
    big = 10**100 + 1
    assert len(str(big)) == 101  # original says 100 digits; typographic slip
    cbig = accelerated_collatz(big)
    assert len(cbig) == 1462  # 1462 terms, equivalent to 1461 changes
    assert len(cbig) - 1 == 1461
    cnear = accelerated_collatz(10**100 + 27)
    assert max(cnear) / max(cbig) > 100
    print("Steinerberger ch01--03: numerical and exact sample checks PASS")


if __name__ == "__main__":
    test_book()
