#!/usr/bin/env python3
"""Sequential physical-page 236-282 mathematical source QA, pass 6 of 8.

Standard-library only. Tests Reed-Solomon GF(4)/GF(5) enumeration, prefix
coding and weight-class entropy, Fitingof ranking, the finite-field GAP
examples, Gcdex homogeneous vs inhomogeneous identities, and a small
elliptic curve. It is not a full TeX or visual PDF validation.
"""
from collections import Counter
from itertools import product
from math import comb, gcd, log2
from pathlib import Path
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]


def gf4_mul(a, b):
    out = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                out ^= 1 << (i+j)
    if out & 4:
        out ^= 7
    return out


def gf4_add(a, b):
    return a ^ b


def check_rs():
    # q=4 RS(2,3), generator g(x)=x+alpha, alpha=2, beta=3.
    words4 = set()
    for a, b in product(range(4), repeat=2):
        c = (gf4_mul(2, a), gf4_add(a, gf4_mul(2, b)), b)
        words4.add(c)
    assert len(words4) == 16
    assert min(sum(x != 0 for x in w) for w in words4 if w != (0, 0, 0)) == 2
    assert (3, 3, 3) in words4
    # Convert GF(4) basis (1,alpha) to binary coordinates.
    binary = {tuple(bit for x in w for bit in (x&1, (x>>1)&1))
              for w in words4}
    assert len(binary) == 16

    # q=5 RS(2,4), g=x^2+4x+3, all 25 messages.
    words5 = set()
    for a, b in product(range(5), repeat=2):
        word = ((3*a) % 5, (4*a+3*b) % 5, (a+4*b) % 5, b)
        words5.add(word)
    assert len(words5) == 25
    assert min(sum(x != 0 for x in w) for w in words5 if any(w)) == 3
    assert (3, 4, 1, 0) in words5 and (1, 1, 1, 1) in words5
    return 16, 25


def check_weight_partition():
    checked = 0
    for n in range(1, 37):
        # Every binary type class size and per-type information obey the
        # uniform entropy estimate of theorem 8.3.1.
        assert sum(comb(n, k) for k in range(n+1)) == 2**n
        for k in range(n+1):
            p = k/n
            h = (0 if p == 0 else -p*log2(p)) + (
                0 if p == 1 else -(1-p)*log2(1-p)
            )
            i = log2(comb(n, k))
            assert -1e-10 <= n*h-i <= log2(n+1)+1e-10, (n, k)
            # The exact binomial coefficient is at most n**d for
            # integer d=k, but strict inequality is false at k=0 or 1.
            assert comb(n, k) <= n**k
            if k in (0, 1):
                assert comb(n, k) == n**k
            checked += 1
    return checked


def check_fitingof():
    # Lex order and fixed prefix/suffix lengths yield unique decoding.
    checked = 0
    for n in range(1, 9):
        rank_by_word = {}
        for d in range(n+1):
            words = sorted(
                "".join(map(str, x)) for x in product((0, 1), repeat=n)
                if sum(x) == d
            )
            assert len(words) == comb(n, d)
            suffix_bits = (comb(n, d)-1).bit_length()
            for rank, word in enumerate(words):
                token = (d, rank, suffix_bits)
                assert token not in rank_by_word.values()
                rank_by_word[word] = token
                assert words[token[1]] == word
                checked += 1
        assert len(rank_by_word) == 2**n
    return checked


def check_gcdex_and_primes():
    assert -37*108+5*801 == 9
    assert 89*108-12*801 == 0
    assert -8*123456789+987654321 == 9
    assert 109739369*123456789-13717421*987654321 == 0
    assert gcd(108, 801) == 9
    # Every shifted Bezout pair still yields the same gcd.
    for t in range(-100, 101):
        assert (-37+89*t)*108+(5-12*t)*801 == 9
    # The author's while counter<5000 visits 4999 indices.
    assert len(range(1, 5000)) == 4999
    assert len(range(1, 5001)) == 5000
    limit = 50000
    prime = [True]*(limit+1)
    prime[:2] = [False, False]
    for p in range(2, int(limit**.5)+1):
        if prime[p]:
            for x in range(p*p, limit+1, p):
                prime[x] = False
    indices = [i for i, isprime in enumerate(prime) if isprime]
    assert len(indices) >= 5000 and indices[4999] == 48611
    # CRT: two noncoprime, incompatible congruences have no solution.
    assert not any(n % 2 == 0 and n % 2 == 1 for n in range(20))
    assert all(n % 5 == 1 and n % 7 == 2 for n in (16, 51))
    return 201, 5000


def check_elliptic():
    p, a, b = 97, 17, 19
    P = (92, 87)
    assert (P[1]*P[1] - P[0]**3 - a*P[0] - b) % p == 0
    # Reconstruct the 100-point group enumerated in the book.
    points = [(x, y) for x in range(p) for y in range(p)
              if (y*y-x**3-a*x-b) % p == 0]
    assert len(points)+1 == 100
    # Original Random(G) was from GF(5), impossible to yield (92,87);
    # updated code must use H, the curve group over GF(97).
    return len(points)+1


def check_source():
    def file(name):
        return from_chapters(BOOK, name)
    rs = file("ch7_2_2.tex")
    gap = file("ch9_2_1.tex")
    elliptic = file("ch9_4_2.tex")
    assert r"$2\le d\le q-1$" in rs
    assert "gap> while counter <= 5000 do" in gap
    assert "gap> while n > 0 do" in gap
    assert r"89\cdot108-12\cdot801=0" in gap
    assert r"109739369\cdot123456789-13717421\cdot987654321=0" in gap
    assert "两两互素" in gap
    assert "gap> g := Random(H);" in elliptic
    assert "gap> g := Random(G);" not in elliptic
    audit = (BOOK/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 6/8 | 236—282 | 47 |" in audit


def main():
    rs = check_rs()
    entropy = check_weight_partition()
    rank = check_fitingof()
    primes = check_gcdex_and_primes()
    elliptic = check_elliptic()
    check_source()
    print("PASS round 6: RS codewords", rs, "entropy cases", entropy,
          "Fitingof words", rank, "Gcdex shifts/prime index", primes,
          "Elliptic GF(97) points", elliptic)


if __name__ == "__main__":
    main()
