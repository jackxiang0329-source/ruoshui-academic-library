#!/usr/bin/env python3
"""Slinko original-PDF audit, round 7 of 8: physical pages 283--329.

No third-party dependencies. Exact arithmetic and theorem-boundary regressions
for Appendix B, number-theory and crypto exercise solutions, four 15-puzzle
permutations, group orders, and the corrected Fibonacci answer.

Finite checks do not certify the entire Chinese PDF/LaTeX build or a full
rendered-page editorial review.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, lgamma, log, pi
from pathlib import Path
from merged_tex import from_chapters

ROOT = Path(__file__).resolve().parents[1]


def echelon(a):
    """Exact reduced row echelon over Q."""
    a = [[Fraction(v) for v in row] for row in a]
    r = 0
    pivots = []
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][j]
        a[r] = [v / scale for v in a[r]]
        for i in range(len(a)):
            if i != r:
                factor = a[i][j]
                a[i] = [v - factor*w for v, w in zip(a[i], a[r])]
        pivots.append(j)
        r += 1
        if r == len(a):
            break
    return a, pivots


def check_linear_dependency():
    A = [
        [1, -1, 0, 1, -4],
        [0, 2, 2, 2, 0],
        [2, 1, 3, 1, 4],
        [3, 2, 5, 4, 0],
    ]
    R, cols = echelon(A)
    expected = [
        [1, 0, 1, 0, 2],
        [0, 1, 1, 0, 3],
        [0, 0, 0, 1, -3],
        [0, 0, 0, 0, 0],
    ]
    assert R == expected and cols == [0, 1, 3]
    assert all(row[2] == row[0]+row[1] for row in A)
    assert all(row[4] == 2*row[0]+3*row[1]-3*row[3] for row in A)


def determinant(a):
    """Leibniz determinant exact for small integer matrices."""
    if len(a) == 1:
        return a[0][0]
    return sum(((-1)**j) * a[0][j] *
               determinant([row[:j]+row[j+1:] for row in a[1:]])
               for j in range(len(a)))


def check_vandermonde():
    checks = 0
    # Including duplicate points; the determinant must vanish then.
    from itertools import product
    for n in (2, 3, 4):
        for points in product(range(-2, 3), repeat=n):
            matrix = [[z**i for z in points] for i in range(n)]
            det = determinant(matrix)
            prod = 1
            for i in range(n):
                for j in range(i+1, n):
                    prod *= points[j]-points[i]
            assert det == prod, (n, points, det, prod)
            # Variant with powers 1,...,n differs by product of nodes.
            variant = [[z**(i+1) for z in points] for i in range(n)]
            assert determinant(variant) == prod * __import__(
                "math").prod(points)
            checks += 1
    return checks


def check_stirling():
    checked = 0
    for n in range(1, 501):
        # Stable logarithmic ratio and decreasing relative error.
        log_ratio = (lgamma(n+1) -
                     (n+.5)*log(n) + n - .5*log(2*pi))
        assert 0 <= log_ratio < 1/(12*n), (n, log_ratio)
        checked += 1
    return checked


def check_primes_solutions():
    limit = 30000
    prime = [True] * (limit+1)
    prime[0:2] = [False, False]
    for p in range(2, int(limit**.5)+1):
        if prime[p]:
            for k in range(p*p, limit+1, p):
                prime[k] = False
    ps = [i for i in range(limit+1) if prime[i]]
    assert ps[2006] == 17449
    product_first = 1
    first_composite_index = None
    for i, v in enumerate(ps[:10], 1):
        product_first *= v
        plus1 = product_first+1
        if any(plus1 % d == 0 for d in range(2, int(plus1**.5)+1)):
            first_composite_index = i
            assert plus1 == 30031 == 59*509
            break
    assert first_composite_index == 6
    for n in range(0, 22):
        assert (11**(n+2) + 12**(2*n+1)) % 133 == 0
    assert int("1100101", 2) == 101
    assert format(2002, "b") == "11111010010"
    assert 4429 % 26 == 9 and 4429 % 68 != 35
    assert 35 % 26 == 9 and 35 % 68 == 35
    for k in range(-20, 21):
        y = 35 + 884*k
        assert y % 26 == 9 and y % 68 == 35
    return 22


def check_rsa_and_fibonacci():
    assert pow(97, 17, 143) == 15
    f = [1, 1]
    for _ in range(155):
        f.append(f[-1]+f[-2])
    for n in range(1, 150):
        assert f[n] <= 2*f[n-1]
        assert f[n+5] > 10*f[n]
    assert f[2] == 2*f[1]
    assert f[1] < 2*f[0]
    return 149


def parity(p):
    return sum(p[i] > p[j]
               for i in range(len(p))
               for j in range(i+1, len(p))) % 2


def check_puzzle_and_group():
    # Original Chap. 3 exercise 3.1.7(a) pictures, both blanks position 16.
    pair1 = [
        [14,10,13,12,6,11,9,8,7,3,5,1,4,15,2,16],
        [10,14,13,12,6,11,9,8,7,3,5,1,4,15,2,16],
    ]
    # Different pair of diagrams in exercise 3.1.7(b).
    pair2 = [
        [1,3,2,4,6,5,7,8,9,13,15,11,14,10,12,16],
        [13,16,5,3,9,2,7,10,1,15,14,8,12,11,6,4],
    ]
    assert [parity(x) for x in pair1] == [1, 0]
    assert [parity(x) for x in pair2] == [0, 1]
    assert [x.index(16)+1 for x in pair1+pair2] == [16,16,16,2]
    # Only the first three positions have their blank at bottom-right.
    n = 16427202
    assert [n//gcd(i,n) for i in (5,1331,594473)] == [
        16427202, 12342, 7986
    ]
    assert [i for i in range(84) if 84//gcd(i,84) == 7] == [
        12,24,36,48,60,72
    ]
    for j in range(1, 19):
        assert gcd(10*j, 190) == 10
    assert pow(264, 270, 271) == 1
    return 4


def check_source():
    def tex(name):
        return from_chapters(ROOT, name)

    p = tex("ch11_1_2.tex")
    f = tex("ch11_2_3_2.tex")
    q = tex("ch11_3_1_7.tex")
    g = tex("ch9_4_4.tex")
    v = tex("ch10_1.tex")
    assert "gap> FactorsInt(N);" in p
    assert "gap> FactorsInt(n);" not in p
    assert r"f_n\le2f_{n-1}" in f
    assert "f_2=2=2f_1" in f
    assert r"不能将这里的 $\le$ 换成 $<$" in f
    assert "本小节习题1" in q and "习题2的第一幅图" in q
    assert "gap> GF2:=GF(2);;" in g
    assert r"\prod_{j=i+1}^{n}(a_j-a_i)" in v
    audit = (ROOT/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 7/8 | 283—329 | 47 |" in audit
    assert len(range(283, 330)) == 47


def main():
    check_linear_dependency()
    vand = check_vandermonde()
    stir = check_stirling()
    prime = check_primes_solutions()
    fibonacci = check_rsa_and_fibonacci()
    puzzles = check_puzzle_and_group()
    check_source()
    print("Slinko round7 mathematical QA PASS:",
          f"{vand} Vandermonde matrices, {stir} Stirling bounds, "
          f"{prime} congruence examples, {fibonacci} Fibonacci indices, "
          f"{puzzles} 15-puzzle configurations; original-PDF pp. 283-329.")


if __name__ == "__main__":
    main()
