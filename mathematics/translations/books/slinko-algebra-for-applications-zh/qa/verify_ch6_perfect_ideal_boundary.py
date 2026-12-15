#!/usr/bin/env python3
"""Exact finite-field regressions for Slinko chapter 6, items M195--M198.

For each nondegenerate small matrix H, compare row-span authorisation with
actual recoverability and perfect privacy under all user coalitions. Also
check a three-out-of-four Shamir distribution over GF(5), the secret-row
zero counterexample, the ceil-bit-length boundary, and LaTeX correction
anchors. Uses only Python's standard library.

Finite exhaustive regression is not a substitute for general proofs,
the original PDF's visual verification, or a complete XeLaTeX build.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from merged_tex import from_chapters

ROOT = Path(__file__).resolve().parents[1]


def dot(a: tuple[int, ...], b: tuple[int, ...], p: int) -> int:
    return sum(x * y for x, y in zip(a, b)) % p


def rank(rows: tuple[tuple[int, ...], ...], p: int) -> int:
    if not rows:
        return 0
    a = [list(row) for row in rows]
    ncols = len(a[0])
    r = 0
    for j in range(ncols):
        pivot = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = pow(a[r][j], -1, p)
        a[r] = [(x * inverse) % p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j] % p:
                factor = a[i][j]
                a[i] = [(x - factor * y) % p
                        for x, y in zip(a[i], a[r])]
        r += 1
    return r


def check_matrix(H: tuple[tuple[int, ...], ...], p: int) -> None:
    """An exact distribution-table proof check for EVERY user subset."""
    n = len(H) - 1
    k = len(H[0])
    assert n >= 1 and all(len(row) == k for row in H)
    assert any(H[0]), "h0 must be nonzero for a full F-valued secret"
    ts = tuple(product(range(p), repeat=k))
    distributions = tuple(tuple(dot(row, t, p) for row in H) for t in ts)

    assert Counter(row[0] for row in distributions) == Counter(
        {s: p**(k-1) for s in range(p)}
    ), "Not every secret has equally many parameter choices"

    for mask in range(1 << n):
        users = tuple(i + 1 for i in range(n) if mask & (1 << i))
        their_rows = tuple(H[i] for i in users)
        authorised = rank(their_rows + (H[0],), p) == rank(their_rows, p)
        possible: dict[tuple[int, ...], Counter[int]] = defaultdict(Counter)
        for row in distributions:
            shares = tuple(row[i] for i in users)
            possible[shares][row[0]] += 1

        for shares, secrets in possible.items():
            if authorised:
                assert len(secrets) == 1, (p, H, users, shares, secrets)
            else:
                assert len(secrets) == p, (p, H, users, shares, secrets)
                assert len(set(secrets.values())) == 1, (
                    p, H, users, shares, secrets
                )


def verify_small_matrices() -> int:
    checked = 0
    # Exhaustively verify every nonzero-secret-row matrix in these sizes.
    for p, n, k, expected in ((2, 3, 2, 192), (3, 2, 2, 648)):
        vectors = tuple(product(range(p), repeat=k))
        section_count = 0
        for H in product(vectors, repeat=n + 1):
            if not any(H[0]):
                continue
            check_matrix(H, p)
            checked += 1
            section_count += 1
        assert section_count == expected, (p, section_count)
    assert checked == 840
    return checked


def verify_shamir_and_boundaries() -> None:
    # GF(5) k=3, n=4, and all evaluation points distinct/nonzero.
    p = 5
    H = ((1, 0, 0),) + tuple((1, i, (i*i) % p) for i in (1, 2, 3, 4))
    check_matrix(H, p)
    for users in combinations(range(1, 5), 2):
        assert rank(tuple(H[i] for i in users) + (H[0],), p) == 3
    for users in combinations(range(1, 5), 3):
        assert rank(tuple(H[i] for i in users) + (H[0],), p) == 3
        assert rank(tuple(H[i] for i in users), p) == 3

    # If n>=p and points are taken as 1,...,n, the p-th share is p(0).
    # The intended k=2 threshold property then breaks at singleton {p}.
    degenerate = ((1, 0), (1, 1), (1, 2), (1, 0))  # p=3, users 1,2,3
    assert degenerate[0] == degenerate[3]
    assert rank((degenerate[3], degenerate[0]), 3) == 1
    # But user 3 alone learns the secret: here it is exactly their share.

    # Completely zero secret row permits only s=0, not all of GF(2).
    H0 = ((0, 0), (1, 0), (0, 1))
    assert {dot(H0[0], t, 2) for t in product(range(2), repeat=2)} == {0}

    # Source's original strictness convention fails at q=2^d.
    for cardinality in (2, 4, 8, 16):
        d = (cardinality - 1).bit_length()
        assert cardinality == 2**d
        assert not 2**(d-1) <= cardinality < 2**d
        assert 2**(d-1) < cardinality <= 2**d

    # Fixed-width information ratio=1 does NOT enforce equal alphabets.
    assert (5-1).bit_length() == (6-1).bit_length() == 3
    assert 5 != 6


def verify_source() -> None:
    def source(section: str) -> str:
        return from_chapters(ROOT, section)

    a = source("ch6_2_1.tex")
    b = source("ch6_2_2.tex")
    c = source("ch6_2_3.tex")
    assert r"2^{d-1}<|S_0|\le2^d" in a
    assert r"|S_0|\ge2" in a
    assert "先验概率分布" in a
    assert r"\mathbf h_0\ne\mathbf0" in b
    assert r"\mathbf h_0\mathbf t=s" in b
    assert r"|\mathbf h_i" not in b  # no invented norm for field vectors
    assert r"|S_i|=|S_0|" in c
    assert r"\varphi:S_1\to S_3" in c
    assert r"\mathbf h_i\ne\mathbf0" in c
    assert "双射图像" in c
    assert "旧译稿" not in a + b + c
    assert "待修订" not in a + b + c


def main() -> None:
    tested = verify_small_matrices()
    verify_shamir_and_boundaries()
    verify_source()
    print(f"Slinko chapter 6 secrecy and ideality QA: PASS; {tested} "
          "nondegenerate GF(2)/GF(3) matrices fully checked, GF(5) "
          "(3,4)-Shamir checked; zero-row and bit-width boundaries verified.")


if __name__ == "__main__":
    main()
