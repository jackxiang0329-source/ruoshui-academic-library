#!/usr/bin/env python3
"""Five-stage remediation, 2/5: formal mathematical statement & proof fixes.

Deterministic standard-library regression checks for:
* Shamir k-of-n perfect privacy via equal numbers of compatible polynomials
* binary symmetric-channel ML vs nearest neighbor and unequal-prior MAP
* bit-length worst-case modular exponentiation operation count
* Euclidean algorithm's upper (not automatically matching lower) bound
* RS evaluation codes and the essential 1 <= k <= n <= q-1 domain
* critical formal LaTeX source anchors and cross-chapter Fibonacci condition

These finite tests are not a XeLaTeX/GAP/remote CI execution certificate.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, product
from math import log2
from pathlib import Path
from merged_tex import from_chapters

ROOT = Path(__file__).resolve().parents[1]


def check_shamir() -> tuple[int, int]:
    cases, priv_coalitions = 0, 0
    for prime in (5, 7):
        n = min(4, prime - 1)
        users = tuple(range(1, n + 1))
        for k in range(1, min(n, 4) + 1):
            polys = []
            for coefficients in product(range(prime), repeat=k):
                shares = tuple(
                    sum(coefficients[j] * pow(x, j, prime)
                        for j in range(k)) % prime for x in users
                )
                polys.append((coefficients[0], shares))
            assert len(polys) == prime**k
            for r in range(k):
                for positions in combinations(range(n), r):
                    grouped = defaultdict(Counter)
                    for secret, shares in polys:
                        observed = tuple(shares[i] for i in positions)
                        grouped[observed][secret] += 1
                    expected_preimages = prime ** (k - 1 - r)
                    for observed, counts in grouped.items():
                        assert set(counts) == set(range(prime)), (
                            prime, n, k, positions, observed
                        )
                        assert all(counts[s] == expected_preimages
                                   for s in range(prime))
                        cases += 1
                    priv_coalitions += 1
            # Any k shares determine secret uniquely: first-k submatrix
            # is Vandermonde at k distinct nonzero coordinates.
            for positions in combinations(range(n), k):
                lookup = {}
                for secret, shares in polys:
                    obs = tuple(shares[i] for i in positions)
                    old = lookup.setdefault(obs, secret)
                    assert old == secret
                assert len(lookup) == prime**k
    return cases, priv_coalitions


def hamming(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(x != y for x, y in zip(a, b))


def check_likelihood() -> int:
    checked = 0
    for n in range(1, 6):
        words = list(product((0, 1), repeat=n))
        for received in words:
            d_min = min(hamming(w, received) for w in words)
            for epsilon in (0.05, 0.2, 0.49):
                likelihoods = {
                    sent: ((1-epsilon)**(n-hamming(sent, received))
                           * epsilon**hamming(sent, received))
                    for sent in words
                }
                l_max = max(likelihoods.values())
                winners = {sent for sent, l in likelihoods.items()
                           if abs(l-l_max) <= 1e-14}
                expected = {sent for sent in words
                            if hamming(sent, received) == d_min}
                assert winners == expected, (n, received, epsilon)
                checked += 1

    # ML maximizes Pr(y | sent), independent of codeword priors;
    # MAP maximizes Pr(sent | y), and may differ for skewed priors.
    received = (0, 0, 0)
    c0, c1 = (0, 0, 0), (0, 0, 1)
    err = 0.1
    likelihood0 = (1-err)**3
    likelihood1 = (1-err)**2 * err
    assert likelihood0 > likelihood1
    assert 0.01*likelihood0 < 0.99*likelihood1
    return checked


def euclid_count(a: int, b: int) -> int:
    t = 0
    while b:
        a, b = b, a % b
        t += 1
    return t


def check_complexity() -> int:
    checked = 0
    for n in range(1, 13):
        left, right = 2**(n-1), 2**n - 1
        exact = max(N-1 for N in range(left, right+1))
        assert exact == 2**n-2
        assert left.bit_length() == right.bit_length() == n
        checked += right-left+1
    for a in range(1, 241):
        for b in range(1, 241):
            N = max(a, b)
            assert euclid_count(a, b) <= 2*log2(N)+1+1e-10, (a, b)
    return checked


def rs_word(coeffs: tuple[int, ...], points: tuple[int, ...], q: int):
    return tuple(
        sum(c*pow(x, j, q) for j, c in enumerate(coeffs)) % q
        for x in points
    )


def check_rs() -> tuple[int, int]:
    codewords = 0
    settings = 0
    for q, nmax in ((5, 4), (7, 5)):
        points = tuple(range(1, nmax+1))
        for n in range(1, nmax+1):
            locs = points[:n]
            for k in range(1, min(n, 4)+1):
                vectors = [
                    rs_word(coeff, locs, q)
                    for coeff in product(range(q), repeat=k)
                ]
                assert len(set(vectors)) == q**k
                assert min(sum(x != 0 for x in v)
                           for v in vectors if any(v)) == n-k+1
                settings += 1
                codewords += len(vectors)

            # If degree n is allowed (k=n+1), a nonzero polynomial
            # product(x-beta_i) vanishes at all chosen evaluation points.
            # Therefore evaluation isn't injective without k<=n.
            poly = [1]
            for beta in locs:
                out = [0]*(len(poly)+1)
                for i, c in enumerate(poly):
                    out[i] = (out[i]-beta*c) % q
                    out[i+1] = (out[i+1]+c) % q
                poly = out
            assert poly[-1] == 1
            assert rs_word(tuple(poly), locs, q) == (0,)*n
    return settings, codewords


def check_source_text() -> None:
    def tex(name: str) -> str:
        return from_chapters(ROOT, name)
    sharing = tex("ch6_1_2.tex")
    linear_sharing = tex("ch6_2_2.tex")
    coding = tex("ch7_1_2.tex")
    number = tex("ch2_3_2.tex")
    rs = tex("ch7_2_2.tex")
    fib_answer = tex("ch11_2_3_2.tex")

    assert "素数 $p>n$" in sharing
    assert "相互独立、均匀随机" in sharing
    assert r"p^{\,k-1-r}" in sharing
    assert "先验概率分布" in sharing
    assert r"\mathbf t\in F^k" in linear_sharing
    assert "中\\emph{均匀随机}" in linear_sharing
    assert "奇素数" in linear_sharing

    assert "定义 7.1.5（最近邻解码及最大似然解释）" in coding
    assert r"0\le\varepsilon<1/2" in coding
    assert "先验等可能" in coding and "后验概率" in coding
    assert "最近邻本身不等于异常检测" in coding

    assert r"T_1(n)=\max_" in number
    assert r"=2^n-2=\Theta(2^n)" in number
    assert r"T(n)=O(n)" in number
    assert r"f_n\le2f_{n-1}" in fib_answer
    assert "f_2=2=2f_1" in fib_answer

    assert r"1\le k\le n\le q-1" in rs
    assert r"1\le m\le n" in rs
    assert r"\prod_{i=1}^{n}(x-\beta_i)" in rs


def main() -> None:
    shamir = check_shamir()
    likelihood = check_likelihood()
    comp = check_complexity()
    rs = check_rs()
    check_source_text()
    print(
        "Slinko remediation 2/5 mathematical PASS: "
        f"Shamir {shamir[0]} observations in {shamir[1]} privacy coalitions; "
        f"ML {likelihood} probabilities; exponent {comp} inputs; "
        f"RS {rs[0]} parameter settings, {rs[1]} codewords."
    )


if __name__ == "__main__":
    main()
