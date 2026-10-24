#!/usr/bin/env python3
"""Exact-arithmetic regression for translated Slinko, chapter 7 and chapter 8.

This verifies selected examples and documented source errata, not all statements,
proofs, tables, typography, original-page coverage or PDF build success.
"""
from itertools import combinations
from math import comb, ceil, log2


def gf2_mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def gf2_rem(f, m):
    while f and f.bit_length() >= m.bit_length():
        f ^= m << (f.bit_length() - m.bit_length())
    return f


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def min_binary_weight(rows):
    basis = [int(s, 2) for s in rows]
    best = len(rows[0])
    for mask in range(1, 1 << len(basis)):
        code = 0
        for j, v in enumerate(basis):
            if (mask >> j) & 1:
                code ^= v
        best = min(best, code.bit_count())
    return best


def gf4mul(a, b):
    return gf2_rem(gf2_mul(a, b), 0b111)


def rank_binary(rows):
    a = [int(s, 2) for s in rows]
    rank = 0
    for bit in reversed(range(len(rows[0]))):
        pivot = next((i for i in range(rank, len(a)) if (a[i] >> bit) & 1), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for j in range(len(a)):
            if j != rank and ((a[j] >> bit) & 1):
                a[j] ^= a[rank]
        rank += 1
    return rank


def lex_rank(word):
    places = [i + 1 for i, ch in enumerate(word) if ch == "1"]
    n, d = len(word), len(places)
    return sum(comb(n - pos, d - j) for j, pos in enumerate(places))


def check():
    # §7.1 Hamming balls and generator/parity-check constraints.
    assert sum(comb(7, i) for i in range(2)) == 8
    assert 16 * 8 == 128
    assert sum(comb(15, i) for i in range(3)) == 121
    H = ("0001111", "0110011", "1010101")
    G = ("1000011", "0100101", "0010110", "0001111")
    assert all(sum(int(a) * int(b) for a, b in zip(h, g)) % 2 == 0
               for h in H for g in G)
    assert rank_binary(G) == 4
    # A parity-check zero column hides a single-bit error.
    assert rank_binary(("100", "010")) == 2

    # §7.1 Golay (12,24), full row data as in the translated source.
    golay = (
      "100000000000111011100010",
      "010000000000101101110001",
      "001000000000110110111000",
      "000100000000101011011100",
      "000010000000100101101110",
      "000001000000100010110111",
      "000000100000110001011011",
      "000000010000111000101101",
      "000000001000111100010110",
      "000000000100101110001011",
      "000000000010110111000101",
      "000000000001011111111111",
    )
    assert len(golay) == 12 and all(len(row) == 24 for row in golay)
    assert rank_binary(golay) == 12
    assert min_binary_weight(golay) == 8

    # §7.1 BCH example g(t) of (7,15), and min distance 5.
    g = (1 << 8) | (1 << 7) | (1 << 6) | (1 << 4) | 1
    polynomial_rows = tuple(format(g << j, "015b") for j in range(7))
    assert all(len(row) == 15 for row in polynomial_rows)
    assert min_binary_weight(polynomial_rows) == 5

    # §7.2 GF(4) Reed-Solomon code: no repeated source row.
    all_codewords = {
      (gf4mul(a, 2), a ^ gf4mul(b, 2), b)
      for a in range(4) for b in range(4)
    }
    assert len(all_codewords) == 16

    # §7.3 source example 7.3.6 is not a code of distance 4 as printed.
    source_rows = (
      "11111", "12222", "13333", "14444", "21234",
      "22143", "23142", "24321", "31423", "32314",
      "33241", "34132", "34132", "42431", "44213",
    )
    assert source_rows[11] == source_rows[12]
    distinct = set(source_rows)
    assert len(distinct) == 14
    assert min(hamming(a, b) for a, b in combinations(distinct, 2)) == 2

    # §8.1 prefix and Huffman lengths.
    prefix = ("0", "11", "101", "100")
    assert all(not a.startswith(b) for a, b in combinations(prefix, 2))
    assert sum(2 ** (-len(w)) for w in prefix) == 1
    assert (40 + 25 * 2 + (12 + 10 + 8 + 5) * 4) * 1000 == 230000

    # §8.2 Fitingof lexicographic ranking and reversibility.
    assert lex_rank("101011") == 6
    assert lex_rank("1101100") == 30
    x = "0000000100000101000100000000000"
    assert len(x) == 31 and x.count("1") == 4 and lex_rank(x) == 9651
    prefix_bits = format(4, "05b")
    suffix_bits = format(9651, "015b")
    assert prefix_bits + suffix_bits == "00100010010110110011"
    assert len(prefix_bits + suffix_bits) == 20
    assert ceil(log2(comb(31, 4))) == 15

    # §8.3 uniformly valid finite-size entropy bound, including endpoints.
    for n in (1, 2, 5, 10, 20, 100):
        for k in range(n + 1):
            p = k / n
            ent = (-p * log2(p) if p else 0) - (
                (1-p) * log2(1-p) if p < 1 else 0
            )
            actual = log2(comb(n, k))
            assert n * ent - log2(n + 1) - 1e-9 <= actual <= n * ent + 1e-9
    print("Round 5/6: selected coding and compression arithmetic checks PASSED")


if __name__ == "__main__":
    check()
