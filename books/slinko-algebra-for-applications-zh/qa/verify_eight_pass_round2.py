#!/usr/bin/env python3
"""Eight-pass whole-book mathematical/source QA: round 2, physical PDF 48-94.

Independent exact arithmetic checks for radix uniqueness, bit length,
Hill cipher and modular linear algebra, RSA across every possible plaintext,
Miller-Rabin and Fermat composite witnesses, permutation convention, and
asymptotic-notation/exercise boundary fixes. No nonstandard dependencies.

This does not replace page-by-page visual inspection of a compiled Chinese PDF.
"""
from __future__ import annotations

from itertools import product
from math import gcd, factorial, isqrt
from pathlib import Path
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]
START, END = 48, 94


def to_digits(n: int, b: int) -> tuple[int, ...]:
    assert n >= 0 and b >= 2
    if n == 0:
        return (0,)
    digits = []
    while n:
        n, rem = divmod(n, b)
        digits.append(rem)
    return tuple(reversed(digits))


def check_radices() -> int:
    checks = 0
    for b in range(2, 17):
        # Every integer has exactly one no-leading-zero canonical digit
        # sequence. Enumerate all lengths 1,2,3 for an independent inverse.
        for length in (1, 2, 3):
            table = {}
            for digits in product(range(b), repeat=length):
                if digits[0] == 0:
                    continue
                number = sum(d * b**i for i, d in enumerate(reversed(digits)))
                assert number not in table
                table[number] = digits
            for n in range(b**(length-1), b**length):
                assert table[n] == to_digits(n, b)
                checks += 1

        assert to_digits(0, b) == (0,)
        assert to_digits(1, b) == (1,)
        assert to_digits(b-1, b) == (b-1,)
        assert to_digits(b, b) == (1, 0)

    assert to_digits(1998, 5) == (3, 0, 4, 4, 3)
    assert to_digits(15011, 2) == tuple(int(x) for x in "11101010100011")
    assert (10**99).bit_length() == 329
    assert (10**100-1).bit_length() == 333
    return checks


def apply(matrix: tuple[tuple[int, int], tuple[int, int]],
          vector: tuple[int, int]) -> tuple[int, int]:
    return tuple(sum(a*b for a, b in zip(row, vector)) % 26
                 for row in matrix)


def check_hill_and_affine() -> int:
    key = ((3, 3), (2, 5))
    inverse = ((15, 17), (20, 9))
    assert apply(key, (7, 4)) == (7, 8)
    assert apply(key, (11, 15)) == (0, 19)
    for vector in product(range(26), repeat=2):
        cipher = apply(key, vector)
        assert apply(inverse, cipher) == vector
    for a in range(26):
        mapping = [((a*x)+5) % 26 for x in range(26)]
        assert (len(set(mapping)) == 26) == (gcd(a, 26) == 1)
    return 26*26


def check_rsa() -> int:
    p, q, e, d = 101, 113, 4203, 3267
    n, phi = p*q, (p-1)*(q-1)
    assert n == 11413 and phi == 11200
    assert gcd(e, phi) == 1 and e*d % phi == 1
    assert pow(805, e, n) == 6134
    assert pow(6134, d, n) == 805
    # All possible messages, including multiples of p and q:
    for message in range(n):
        assert pow(pow(message, e, n), d, n) == message
    return n


def witness_fermat(b: int, n: int) -> bool:
    return gcd(b, n) > 1 or pow(b, n-1, n) != 1


def witness_miller_rabin(b: int, n: int) -> bool:
    assert n >= 4 and 2 <= b < n
    if gcd(b, n) > 1:
        return True
    t, s = n-1, 0
    while t % 2 == 0:
        t //= 2
        s += 1
    x = pow(b, t, n)
    if x == 1:
        return False
    for _ in range(s):
        if x == n-1:
            return False
        x = x*x % n
    return True


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def check_composite_witnesses() -> int:
    for n in range(4, 401):
        if is_prime(n):
            # Soundness: no genuine prime has a composite witness.
            assert all(not witness_fermat(b, n) for b in range(2, n))
            assert all(not witness_miller_rabin(b, n) for b in range(2, n))
        else:
            passing = [
                b for b in range(2, n)
                if not witness_miller_rabin(b, n)
            ]
            assert len(passing)*4 <= (n-2), (n, passing)
    n = 169
    expected = [19, 22, 23, 70, 80, 89, 99, 146, 147, 150, 168]
    inconclusive_fermat = [
        b for b in range(2, n) if not witness_fermat(b, n)
    ]
    inconclusive_strong = [
        b for b in range(2, n) if not witness_miller_rabin(b, n)
    ]
    assert inconclusive_fermat == inconclusive_strong == expected
    assert (n-2) - len(expected) == 156
    # Carmichael 561 passes Fermat for base 7 but not the strong test.
    assert not witness_fermat(7, 561)
    assert witness_miller_rabin(7, 561)
    assert not witness_fermat(2, 294409)
    assert witness_miller_rabin(2, 294409)
    return 397


def check_fibonacci() -> None:
    f = [1, 1]
    for _ in range(120):
        f.append(f[-1]+f[-2])
    assert f[5] == 8 and 8 <= 10*f[0]
    assert f[2] == 2*f[1]  # original strict '<' false at n=2
    for n in range(1, 110):
        assert f[n] <= 2*f[n-1]
        if n >= 3:
            assert f[n] < 2*f[n-1]
        assert f[n+5] > 10*f[n]


def check_permutations() -> None:
    sigma = (2, 4, 5, 6, 1, 8, 3, 7)
    pi = (4, 6, 1, 3, 8, 5, 7, 2)
    left_first = tuple(pi[s-1] for s in sigma)
    right_first = tuple(sigma[p-1] for p in pi)
    assert left_first == (6, 3, 8, 5, 4, 2, 1, 7)
    assert right_first == (6, 8, 2, 5, 7, 1, 3, 4)
    assert tuple(pi.index(i)+1 for i in range(1, 9)) == (
        3, 8, 4, 1, 6, 2, 7, 5
    )
    for p in (sigma, pi, left_first, right_first):
        assert sorted(p) == list(range(1, 9))
    assert factorial(8) == 40320


def check_source() -> None:
    def tex(section: str) -> str:
        return from_chapters(BOOK, section)

    ch15 = tex("ch1_5.tex")
    ch231 = tex("ch2_3_1.tex")
    ch232 = tex("ch2_3_2.tex")
    ch243 = tex("ch2_4_3.tex")
    ch211 = tex("ch2_1_hill.tex")
    ch241 = tex("ch2_4_1.tex")
    ch311 = tex("ch3_1_1.tex")

    assert r"d_n\ne0" in ch15 and "不能直接套用" in ch15
    assert r"$N<b$" in ch15 and r"0\le r<b" in ch15
    assert r"|f(n)|\le Cg(n)" in ch231
    assert r"cg(n)\le|f(n)|\le Cg(n)" in ch231
    assert r"g'(x)" in ch231 and "充分大的" in ch231
    assert r"f_n\le2f_{n-1}" in ch232
    assert "严格不等式错误" in ch232
    assert "2n-2" in ch232
    assert "其余 $156$ 个底数" in ch243
    assert r"b^{n-1}\not\equiv1" in ch243
    assert "157" in ch243 and "158" in ch243  # retained as original error notes
    assert "明文为" in ch211 and "HELP" in ch211
    assert "p\\ne q" in ch241
    assert "先左后右" in ch311

    audit = (BOOK/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 2/8 | 48—94 | 47 |" in audit
    pages = tuple(range(START, END+1))
    assert len(pages) == 47 and pages[0] == 48 and pages[-1] == 94


def main() -> None:
    radix_checks = check_radices()
    blocks = check_hill_and_affine()
    rsa_messages = check_rsa()
    candidate_checks = check_composite_witnesses()
    check_fibonacci()
    check_permutations()
    check_source()
    print(
        "Slinko 8-pass round 2 (physical PDF 48-94): mathematical QA PASS. "
        f"{radix_checks} radix numbers, {blocks} Hill plaintext pairs, "
        f"{rsa_messages} RSA messages, {candidate_checks} candidate n, "
        "GF-like bit bounds, Fibonacci and permutations checked."
    )


if __name__ == "__main__":
    main()
