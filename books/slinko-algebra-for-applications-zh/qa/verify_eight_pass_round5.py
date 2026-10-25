#!/usr/bin/env python3
"""EIGHT_PASS_AUDIT round 5: original English PDF physical pages 189--235.

Exact finite regressions for:
 - binary/nonbinary syndrome single-error conditions (incl. zero-column counterexamples)
 - Hamming (4,7) perfect 1-error decoding, 16 disjoint radius-one spheres
 - ternary (10,13) one-error code, complete 26 nonzero syndromes
 - Golay (12,24) all 4096 generator combinations and weight enumerator
 - BCH (7,15) all 128 generator codewords, rank-eight parity check, d_min=5
 - four-party vector-linear secret-sharing all-or-nothing subspace example
 - n=3 Shamir scalar linear counterexample to the original n>2 exercise.
No external modules. Finite computation does not replace a proof for all codes,
actual CI execution, XeLaTeX build, or real translated PDF visual inspection.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
from pathlib import Path
import re

BOOK = Path(__file__).resolve().parents[1]


def rank(rows: list[tuple[int, ...]], p: int, width: int) -> int:
    A = [[int(v) % p for v in row] for row in rows]
    r = 0
    for j in range(width):
        pivot = next((i for i in range(r, len(A)) if A[i][j]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        inv = pow(A[r][j], -1, p)
        A[r] = [(x*inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][j]:
                factor = A[i][j]
                A[i] = [(x-factor*y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r


def check_binary_syndromes() -> None:
    # Distinct columns alone are not enough if one is zero.
    zero_column_example = [(0, 1)]
    assert zero_column_example[0][0] != zero_column_example[0][1]
    assert zero_column_example[0][0] == 0  # undetected error at first position
    H = (
        (0, 0, 0, 1, 1, 1, 1),
        (0, 1, 1, 0, 0, 1, 1),
        (1, 0, 1, 0, 1, 0, 1),
    )
    cols = [tuple(row[j] for row in H) for j in range(7)]
    assert len(set(cols)) == 7
    assert set(cols) == set(product(range(2), repeat=3)) - {(0, 0, 0)}

    G = (
        (1, 0, 0, 0, 0, 1, 1),
        (0, 1, 0, 0, 1, 0, 1),
        (0, 0, 1, 0, 1, 1, 0),
        (0, 0, 0, 1, 1, 1, 1),
    )
    codewords = set()
    coverage = {}
    for data in product(range(2), repeat=4):
        c = tuple(sum(data[i]*G[i][j] for i in range(4)) % 2
                  for j in range(7))
        assert all(sum(H[i][j]*c[j] for j in range(7)) % 2 == 0
                   for i in range(3))
        codewords.add(c)
        for error in [(0,)*7] + [
            tuple(int(j == t) for j in range(7)) for t in range(7)
        ]:
            received = tuple(c[j] ^ error[j] for j in range(7))
            assert received not in coverage
            coverage[received] = c
    assert len(codewords) == 16 and len(coverage) == 2**7
    assert min(sum(a != b for a, b in zip(x, y))
               for x in codewords for y in codewords if x != y) == 3


def check_ternary_syndromes() -> None:
    # This 3x13 H has one representative from each projective line in F_3^3.
    H = (
        (0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 2, 2, 2),
        (1, 0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2),
    )
    cols = [tuple(row[j] for row in H) for j in range(13)]
    syndromes = {}
    for pos, col in enumerate(cols):
        assert col != (0, 0, 0)
        for value in (1, 2):
            s = tuple((value*x) % 3 for x in col)
            assert s not in syndromes
            syndromes[s] = (pos, value)
    assert len(syndromes) == 26
    assert set(syndromes) == set(product(range(3), repeat=3)) - {(0,0,0)}
    assert tuple((2*x) % 3 for x in cols[6]) == (2, 0, 1)

    # A single zero column is a vacuously pairwise-nonproportional
    # set of columns, yet can't even detect a lone nonzero error.
    singleton_H = ((0,),)
    assert singleton_H[0][0] == 0


def generator_span(rows: list[int]) -> Counter[int]:
    words = []
    for mask in range(1 << len(rows)):
        val = 0
        for j, row in enumerate(rows):
            if mask & (1 << j):
                val ^= row
        words.append(val)
    assert len(set(words)) == len(words)
    return Counter(word.bit_count() for word in words)


def check_golay() -> int:
    text = (BOOK/"chapters/ch7_1_4.tex").read_text(encoding="utf8")
    start = text.index(r"\statement{例 7.1.14}")
    stop = text.index(r"\end{tabular}", start)
    matrix_text = text[start:stop]
    # LaTeX table uses 24 binary digits followed by \\ for rows 1-11;
    # the last row contains 24 digits followed immediately by \end{tabular}.
    digits = re.findall(r"(?<![01])([01]{24})(?![01])", matrix_text)
    assert len(digits) == 12, len(digits)
    assert all(row[:12] == ("0"*i+"1"+"0"*(11-i))
               for i, row in enumerate(digits))
    weights = generator_span([int(word, 2) for word in digits])
    assert weights == Counter({0:1, 8:759, 12:2576, 16:759, 24:1}), weights
    return sum(weights.values())


def check_bch() -> int:
    text = (BOOK/"chapters/ch7_1_8.tex").read_text(encoding="utf8")
    start = text.index(r"\statement{例 7.1.19}")
    part = text[start:]
    matrix = re.search(r"H=\s*\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}",
                       part, re.DOTALL)
    assert matrix, "BCH parity-check matrix missing"
    H = [
        tuple(int(v.strip()) for v in line.split("&"))
        for line in matrix.group(1).split(r"\\")
        if line.strip()
    ]
    assert len(H) == 8 and all(len(row) == 15 for row in H)
    assert rank(H, 2, 15) == 8
    powers = (0, 4, 6, 7, 8)  # g(t)=1+t^4+t^6+t^7+t^8
    generators = [
        tuple(int((j-i) in powers) for j in range(15))
        for i in range(7)
    ]
    for g in generators:
        assert all(sum(x*y for x, y in zip(row, g)) % 2 == 0
                   for row in H)
    weight_counts = generator_span([
        sum(int(g[j]) << j for j in range(15)) for g in generators
    ])
    assert sum(weight_counts.values()) == 128
    assert min(k for k in weight_counts if k) == 5
    assert weight_counts == Counter(
        {0:1, 5:18, 6:30, 7:15, 8:15, 9:30, 10:18, 15:1}
    )
    return 128


def check_vector_sharing() -> int:
    # Original §6.2.3, Example 6.2.8; columns of displayed H_i^T,
    # hence each block below is a list of the ROWS of H_i.
    blocks = [
        [(1,0,0,0,0,0), (0,1,0,0,0,0)],
        [(0,0,1,0,0,0), (0,0,0,1,0,0)],
        [(1,0,1,0,0,0), (0,1,0,1,0,0), (0,0,0,0,1,0)],
        [(0,0,0,0,0,1), (0,0,0,1,0,0), (1,0,0,0,1,0)],
        [(0,0,0,0,1,0), (0,1,0,0,0,1)]
    ]
    # The actual source H_3^T has first column e_6, second column e_4,
    # third column e_1+e_5, as transposed above.
    wanted = {frozenset((1,2)), frozenset((2,3)), frozenset((3,4))}
    subsets_checked = 0
    for p in (2, 3, 5):
        minimal = set()
        for mask in range(16):
            users = frozenset(i+1 for i in range(4)
                              if mask & (1 << i))
            rows = [row for i in users for row in blocks[i]]
            r = rank(rows, p, 6)
            with_secret = rank(rows+blocks[0], p, 6)
            intersection = 2+r-with_secret
            assert intersection in (0, 2), (p, users, intersection)
            authorised = intersection == 2
            assert authorised == any(edge <= users for edge in wanted)
            if authorised and not any(
                (edge <= users and edge != users) for edge in wanted
            ):
                minimal.add(users)
            subsets_checked += 1
        assert minimal == wanted
    return subsets_checked


def check_scalar_threshold_exception() -> None:
    # For n=3, minimal authorised coalitions in original exercise 9
    # are {1,2},{1,3},{2,3}: Shamir (2,3) is scalar linear.
    # p=5, evaluation at 1,2,3; each single user's share
    # has equal multiplicity for every secret.
    records = []
    for secret, slope in product(range(5), repeat=2):
        records.append((secret, tuple((secret+i*slope) % 5
                                      for i in (1,2,3))))
    for i in range(3):
        for share in range(5):
            assert all(sum(int(s == secret and shares[i] == share)
                           for s, shares in records) == 1
                       for secret in range(5))
    for i,j in ((0,1), (0,2), (1,2)):
        pairs = {(shares[i], shares[j]): s for s, shares in records}
        assert len(pairs) == 25


def check_sources() -> None:
    def tex(name):
        return (BOOK/"chapters"/name).read_text(encoding="utf8")
    binary = tex("ch7_1_5.tex")
    ternary = tex("ch7_2_1.tex")
    hamming = tex("ch7_1_6.tex")
    secret = tex("ch6_2_2.tex")
    assert "每列均非零，并且任意两列不同" in binary
    assert r"$\mathbf h_i\ne\mathbf0$" in ternary
    assert "不同两列" in ternary
    assert r"整数 $k\ge2$" in hamming
    assert r"\item 设整数 $n\ge4$" in secret
    audit = (BOOK/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 5/8 | 189—235 | 47 |" in audit


def main() -> None:
    check_binary_syndromes()
    check_ternary_syndromes()
    golay = check_golay()
    bch = check_bch()
    groups = check_vector_sharing()
    check_scalar_threshold_exception()
    check_sources()
    print("Slinko 5/8 QA PASS: full (4,7) Hamming balls, "
          "26 nonzero GF(3) syndromes, "
          f"{golay} Golay codewords, {bch} BCH codewords, "
          f"{groups} vector-sharing coalitions, GF(5) scalar Shamir n=3.")


if __name__ == "__main__":
    main()
