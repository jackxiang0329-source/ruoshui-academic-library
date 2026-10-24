#!/usr/bin/env python3
"""Slinko 2020 second edition: exact numerical audits for translation round 1/6.

Checks selected expressions on original printed pp.23--51 (PDF 37--64).
This is a regression safety net, not a substitute for proof verification.
"""
from math import gcd, isqrt
from itertools import permutations


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def euler_phi(n: int) -> int:
    assert n >= 1
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def code(text: str) -> list[int]:
    return [ord(c) - 65 for c in text if c.isalpha()]


def chars(xs) -> str:
    return "".join(chr(x % 26 + 65) for x in xs)


def det(a):
    n = len(a)
    s = 0
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        term = 1
        for i in range(n):
            term *= a[i][perm[i]]
        s += (-1 if inversions % 2 else 1) * term
    return s


def main() -> None:
    # §1.3.1: Fermat and example 1.3.1.
    assert pow(328, 2013, 7) == 6
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        assert is_prime(p)
        for a in range(1, p):
            assert pow(a, p - 1, p) == 1
    # Exercise 5: independent finite spot-check, not proof for every n.
    assert all((2**(n+4) + 3**(3*n+2)) % 25 == 0 for n in range(1, 40))

    # §1.3.2: source pp.26--29; exercise 2 bases are 72, 47, 28.
    assert euler_phi(1) == 1
    assert euler_phi(20) == 8
    assert euler_phi(264) == 80
    assert euler_phi(269) == 268
    assert pow(3, 2007, 10) == 7
    assert all((pow(72, 2*n+2, 25) - pow(47, 2*n, 25)
                + pow(28, 2*n-1, 25)) % 25 == 0 for n in range(1, 51))
    # A genuine source ambiguity: phi(n) alone does not identify the semiprime.
    assert is_prime(11) and is_prime(330859)
    assert is_prime(67) and is_prime(50131)
    assert (11 - 1)*(330859 - 1) == 3308580
    assert (67 - 1)*(50131 - 1) == 3308580
    assert 11*330859 != 67*50131
    assert euler_phi(9) == 6 != (3 - 1)*(3 - 1)

    # §1.4: invertibility, zero divisors and modular Hill arithmetic.
    assert (11 * 19) % 26 == 1
    assert (11 * 14 + 5) % 26 == 3
    assert sorted(x for x in range(11) if pow(x, 102, 11) == 4) == [2, 9]
    assert 4 * 5 % 10 == 0
    for n in range(2, 35):
        for a in range(1, n):
            assert (gcd(a, n) == 1) == any((a * b) % n == 1 for b in range(n))

    # §1.5: number systems and source's correction 15111 -> 15011.
    assert int("30443", 5) == 1998
    assert int("10010110", 2) == 150
    assert int("11101010100011", 2) == 15011
    assert 15011 .bit_length() == 14
    assert (10**99).bit_length() == 329
    assert (10**100).bit_length() == 333
    assert 7*1 == 7

    # §2.1.1: alphabet table and worked one-time pad.
    plain = code("BUY TELECOM SHARES")
    key = code("BESTWITCHCRAFTIS")
    assert len(plain) == len(key) == 16
    one_time_cipher = chars((x + k) % 26 for x, k in zip(plain, key))
    assert one_time_cipher == "CYQMATXEVOJHFKMK"
    assert chars((x - k) % 26 for x, k in zip(code(one_time_cipher), key)) == "BUYTELECOMSHARES"

    # §2.1.2: affine cryptosystem with key (3,5).
    assert chars((3 * x + 5) % 26 for x in plain) == "INZKRMRLVPHAFERH"

    # §2.1.3: Hill example matrices and the raster-only ciphertexts.
    K = [[3, 3], [2, 5]]
    inverse = [[15, 17], [20, 9]]
    assert det(K) % 26 == 9
    assert (9 * 3) % 26 == 1
    for i in range(2):
        for j in range(2):
            assert sum(K[i][k] * inverse[k][j] for k in range(2)) % 26 == (i == j)

    help_numeric = code("HELP")
    encrypted = []
    for j in range(0, len(help_numeric), 2):
        encrypted.extend(sum(K[i][k]*help_numeric[j+k] for k in range(2)) % 26 for i in range(2))
    assert chars(encrypted) == "HIAT"
    restored = []
    for j in range(0, len(encrypted), 2):
        restored.extend(sum(inverse[i][k]*encrypted[j+k] for k in range(2)) % 26 for i in range(2))
    assert chars(restored) == "HELP"
    assert len("NWOLBOTEPEHKICNSHR") == 18
    assert len("WGVUUTGEPVRIMFTXMXMHCYTNGYMJJE") % 5 == 0
    assert len("EZKEWHLQQISDJYJCTYEUBYKFBWPBBE") % 5 == 0

    print("Slinko round 1/6: exact arithmetic samples pass; full mathematical audit remains open.")


if __name__ == "__main__":
    main()
