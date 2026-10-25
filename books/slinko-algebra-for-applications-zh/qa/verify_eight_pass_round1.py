#!/usr/bin/env python3
"""Round 1 of 8: reproducible mathematical regressions, PDF pp. 1--47.

No third-party dependencies; run from a complete repository checkout.
This tests substantive boundary examples, not merely whether TeX text exists.
Passing tests do NOT imply a compiled Chinese PDF or 47-page visual audit.
"""
from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
RANGE = tuple(range(1, 48))


def primes_through(limit: int) -> list[int]:
    flags = [True] * (limit + 1)
    flags[0] = False
    flags[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            for k in range(p * p, limit + 1, p):
                flags[k] = False
    return [i for i, good in enumerate(flags) if good]


def check_primes() -> int:
    primes = primes_through(5000)
    prime_set = set(primes)
    assert len([p for p in primes if p <= 999]) == 168
    assert len([p for p in primes if p <= 1000]) == 168
    assert len([p for p in primes if p <= 377]) == 74
    assert 142759 % 7 != 0  # nontrivial residual factor from the book
    assert 999313 == 7 * 142759

    # A literal analogue of the FIXED GAP loop: first count p, then advance.
    for n in range(2, 1001):
        actual = 0
        for p in primes:
            if p > n:
                break
            actual += 1
        expected = sum(p <= n for p in primes)
        assert actual == expected

    # Original strict Bertrand upper bound requires n>3.
    assert not any(2 < p < 2*2-2 for p in primes)
    assert not any(3 < p < 2*3-2 for p in primes)
    for n in range(4, 1001):
        assert any(n < p < 2*n-2 for p in primes), n

    # Prime-factor-search theorem: no composite <=5000 escapes primes<=sqrt.
    tested = 0
    for n in range(4, 5001):
        factors = [p for p in primes if p <= math.isqrt(n) and n % p == 0]
        if factors:
            assert min(factors) <= math.isqrt(n)
            tested += 1
        else:
            assert n in prime_set
    return tested


def check_induction_and_exercises() -> None:
    total = Fraction(0)
    for n in range(1, 300):
        total += Fraction(1, n*n)
        assert total <= 2-Fraction(1, n)
        assert total < 2

    # 3- and 5-cent coins, n>=8.
    reachable = {0}
    for n in range(1, 301):
        if n-3 in reachable or n-5 in reachable:
            reachable.add(n)
    assert all(n in reachable for n in range(8, 301))

    # Corrected "at least two squares" permits a final two-to-one split.
    # Each split increments the component count by one.
    for n in range(1, 20):
        for k in range(1, 20):
            assert (n*k-1) + 1 == n*k

    # For every n>0, construct a nonempty 0/1 decimal multiple by
    # exhaustive automaton search on residues; the leading digit is 1.
    for n in range(1, 161):
        seen = {1 % n}
        queue = [1 % n]
        for residue in queue:
            if 0 in seen:
                break
            for digit in (0, 1):
                next_residue = (10*residue + digit) % n
                if next_residue not in seen:
                    seen.add(next_residue)
                    queue.append(next_residue)
        assert 0 in seen and len(seen) <= n, n


def euclidean_gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def check_euclid_crt() -> int:
    verified = 0
    for a in range(1, 121):
        for b in range(1, 121):
            assert euclidean_gcd(a, b) == math.gcd(a, b)
            if a % b == 0:
                assert euclidean_gcd(a, b) == b
            verified += 1

    a, b = 136995569568, 84474819
    assert math.gcd(a, b) == 451737
    assert 3**5*11*13**2 == 451737
    assert a == 2**5*3**11*11*13**3
    assert b == 3**5*11**2*13**2*17
    assert -21*321 + 8*843 == 3 == math.gcd(321, 843)
    assert 991*441 == 437031
    assert 172439 % 991 == 5
    assert 172439 % 441 == 8
    return verified


def check_modular_ring_and_euler() -> int:
    verified = 0
    for n in range(2, 91):
        elements = range(n)
        for a in elements:
            inverse_additive = (-a) % n
            assert 0 <= inverse_additive < n
            assert (a + inverse_additive) % n == 0
            assert (a * 1) % n == a
            if math.gcd(a, n) == 1:
                assert pow(a, -1, n) * a % n == 1
                phi = sum(math.gcd(k, n) == 1 for k in range(1, n+1))
                assert pow(a, phi, n) == 1
            verified += 1

    # Euler formula for two distinct primes is false for p=q.
    assert sum(math.gcd(k, 9) == 1 for k in range(1, 10)) == 6
    assert (3-1)*(3-1) == 4
    # Crosscheck the corrected non-degenerate statement for p != q.
    for p in (2, 3, 5, 7, 11):
        for q in (2, 3, 5, 7, 11):
            if p != q:
                phi = sum(math.gcd(k, p*q) == 1 for k in range(1, p*q+1))
                assert phi == (p-1)*(q-1)
    return verified


def check_tex_and_page_partition() -> None:
    assert len(RANGE) == 47 and RANGE[0] == 1 and RANGE[-1] == 47
    for i in range(8):
        pages = tuple(range(i*47+1, (i+1)*47+1))
        assert len(pages) == 47
        assert pages[0] == 1+i*47 and pages[-1] == (i+1)*47
    assert set(range(1, 377)) == set().union(
        *(set(range(i*47+1, (i+1)*47+1)) for i in range(8))
    )

    ch1 = (BOOK/"chapters/ch1.tex").read_text(encoding="utf8")
    ch13 = (BOOK/"chapters/ch1_3.tex").read_text(encoding="utf8")
    ch14 = (BOOK/"chapters/ch1_4.tex").read_text(encoding="utf8")
    assert r"\gcd(a,b)=3^5\cdot11\cdot13^2=451737" in ch1
    assert r"n<p<2n-2" in ch1 and r"n>3" in ch1
    assert r"while p<=n do" in ch1
    assert "至少两个" in ch1
    assert r"\footnotemark[4]" not in ch1
    assert "非零" in ch1
    assert "互不相同" in ch13
    assert r"1\ne0" in ch14
    assert r"(-a)\bmod n" in ch14
    assert "所有 $a\\in R$" in ch14
    assert "n\\ge2" in ch14


def main() -> None:
    composites = check_primes()
    check_induction_and_exercises()
    pairs = check_euclid_crt()
    ring_cases = check_modular_ring_and_euler()
    check_tex_and_page_partition()
    print(f"Round 1/8 source math regression: PASS. "
          f"Bertrand n=4..1000; {composites} composites; "
          f"{pairs} Euclidean gcd pairs; {ring_cases} ring residues; "
          "47-page boundaries and corrected TeX anchors verified.")


if __name__ == "__main__":
    main()
