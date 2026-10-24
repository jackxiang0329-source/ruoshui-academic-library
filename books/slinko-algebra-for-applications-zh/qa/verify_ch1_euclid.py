#!/usr/bin/env python3
"""Independent integer-arithmetic checks for Slinko, Chapter 1 §1.2.

Finite tests and exact arithmetic are not substitutes for general proofs.
"""
from math import gcd, lcm


def main() -> None:
    # Source p.16: its printed numerical gcd is wrong.
    a = 2**5 * 3**11 * 11 * 13**3
    b = 3**5 * 11**2 * 13**2 * 17
    assert (a, b) == (136995569568, 84474819)
    assert gcd(a, b) == 3**5 * 11 * 13**2 == 451737
    assert gcd(a, b) * lcm(a, b) == a * b

    # Euclid and extended Euclid, source pp.17 and 20.
    assert gcd(321, 843) == 3
    assert lcm(321, 843) == 90201
    assert -21 * 321 + 8 * 843 == 3

    # CRT, source p.22.
    assert gcd(991, 441) == 1
    assert -89 * 991 + 200 * 441 == 1
    assert 991 * 441 == 437031
    assert -264592 == -437031 + 172439
    assert 172439 % 991 == 5
    assert 172439 % 441 == 8

    # Exercise 6, source p.18: 246^246, not 246246.
    assert 246 == 2 * 3 * 41
    assert 247 == 13 * 19
    assert (246 + 1) ** 3 == 247**3

    def divisor_count(n: int) -> int:
        if n < 1:
            raise ValueError("Positive integer required.")
        result = 1
        factor = 2
        while factor * factor <= n:
            exp = 0
            while n % factor == 0:
                n //= factor
                exp += 1
            if exp:
                result *= exp + 1
            factor += 1
        if n > 1:
            result *= 2
        return result

    assert divisor_count(246**246) == 247**3
    assert divisor_count(divisor_count(246**246)) == 16

    # The Euclidean invariants also hold for pairs with a zero remainder.
    for a in range(1, 80):
        for b in range(1, 80):
            q, r = divmod(a, b)
            assert gcd(a, b) == gcd(b, r)
            assert gcd(a, b) * lcm(a, b) == a * b

    print("Slinko §1.2 exact arithmetic checks passed.")


if __name__ == "__main__":
    main()
