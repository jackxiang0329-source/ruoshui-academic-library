#!/usr/bin/env python3
"""Sequential full-book audit, round 3: original physical PDF pages 95-141.

Exhaustive checks:
* S_n parity, sign under composition and equal halves (n=1..6)
* modular additive element orders for n=2..100, including the zero element
* perfect interlacing shuffle orders and the 52-card example
* non-singular short Weierstrass E(F_p), p=3,5,7: closure, identities,
  inverses, commutativity, associative law, and the Hasse numerical bound
* characteristic-three short-form point-count existence counterexample
* literal TeX anchors corresponding to the substantive corrections

No third-party Python modules. Tests are finite, not a proof for arbitrary p,
a successful XeLaTeX compilation, or a visual audit of a Chinese PDF.
"""
from __future__ import annotations

from itertools import permutations, product
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]
START, END = 95, 141


def permutation_sign(p: tuple[int, ...]) -> int:
    inversions = sum(1 for i in range(len(p))
                     for j in range(i+1, len(p)) if p[i] > p[j])
    return -1 if inversions % 2 else 1


def compose_left_first(p: tuple[int, ...],
                       q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(q[p[i]-1] for i in range(len(p)))


def check_symmetry() -> int:
    seen = 0
    for n in range(1, 7):
        elements = list(permutations(range(1, n+1)))
        assert len(elements) == factorial(n)
        even = sum(permutation_sign(p) == 1 for p in elements)
        odd = factorial(n)-even
        if n == 1:
            assert (even, odd) == (1, 0)  # original theorem's exception
        else:
            assert even == odd == factorial(n)//2

        # Independent multiplication sign law for every ordered pair through S4.
        if n <= 4:
            for p in elements:
                for q in elements:
                    prod = compose_left_first(p, q)
                    assert permutation_sign(prod) == (
                        permutation_sign(p)*permutation_sign(q))
        seen += len(elements)
    assert seen == 1+2+6+24+120+720
    return seen


def additive_order(i: int, n: int) -> int:
    value = i % n
    for k in range(1, n+1):
        if (k*value) % n == 0:
            return k
    raise AssertionError((i, n))


def check_additive_orders() -> int:
    cases = 0
    for n in range(2, 101):
        for i in range(n):
            assert additive_order(i, n) == n//gcd(i, n)
            cases += 1
    assert additive_order(0, 13) == 1
    assert additive_order(110, 121) == 11
    return cases


def shuffle_order(n: int) -> int:
    modulus = 2*n+1
    p = tuple((2*i) % modulus for i in range(1, 2*n+1))
    assert sorted(p) == list(range(1, 2*n+1))
    for k in range(1, 2*n+1):
        if pow(2, k, modulus) == 1:
            return k
    raise AssertionError(n)


def check_shuffles() -> int:
    assert shuffle_order(4) == 6
    assert shuffle_order(5) == 10
    assert shuffle_order(26) == 52
    for n in range(1, 55):
        order = shuffle_order(n)
        assert all(pow(2, i, 2*n+1) != 1 for i in range(1, order))
        assert pow(2, order, 2*n+1) == 1
    return 54


Point = tuple[int, int] | None


def ec_points(p: int, a: int, b: int) -> tuple[Point, ...]:
    out: list[Point] = [None]
    out.extend((x, y) for x in range(p) for y in range(p)
               if (y*y-x*x*x-a*x-b) % p == 0)
    return tuple(out)


def ec_add(P: Point, Q: Point, p: int, a: int) -> Point:
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1+y2) % p == 0:
        return None
    if P == Q:
        # Characteristic two must be excluded: 2*y1 otherwise vanishes.
        den = (2*y1) % p
        assert den != 0
        slope = (3*x1*x1+a)*pow(den, -1, p) % p
    else:
        den = (x2-x1) % p
        assert den != 0
        slope = (y2-y1)*pow(den, -1, p) % p
    x3 = (slope*slope-x1-x2) % p
    y3 = (slope*(x1-x3)-y1) % p
    return (x3, y3)


def check_elliptic_curves() -> tuple[int, int]:
    groups_checked = 0
    associativity_triples = 0
    counts3 = set()
    for p in (3, 5, 7):
        for a, b in product(range(p), repeat=2):
            if (4*a*a*a+27*b*b) % p == 0:
                continue
            pts = ec_points(p, a, b)
            point_set = set(pts)
            count = len(pts)
            if p == 3:
                counts3.add(count)
                assert a != 0

            assert (count-(p+1))**2 <= 4*p, (p, a, b, count)
            for P in pts:
                assert ec_add(None, P, p, a) == P
                assert ec_add(P, None, p, a) == P
                if P is not None:
                    neg = (P[0], -P[1] % p)
                    assert ec_add(P, neg, p, a) is None
                for Q in pts:
                    R = ec_add(P, Q, p, a)
                    assert R in point_set
                    assert ec_add(Q, P, p, a) == R
                    for T in pts:
                        assert ec_add(R, T, p, a) == ec_add(
                            P, ec_add(Q, T, p, a), p, a
                        ), (p, a, b, P, Q, T)
                        associativity_triples += 1
            groups_checked += 1

    # For p=3 every smooth SHORT model has a!=0. Its rational point
    # count is only 1,4,7, though e.g. N=2 lies within Hasse's bound.
    assert counts3 == {1, 4, 7}, counts3
    assert (2-(3+1))**2 <= 4*3
    return groups_checked, associativity_triples


def check_figures_and_examples() -> None:
    # Independently check the textbook's sample E(F_11): y^2=x^3+7.
    P, Q = (5, 0), (3, 10)
    pts = set(ec_points(11, 0, 7))
    assert len(pts) == 12 and P in pts and Q in pts
    assert ec_add(P, Q, 11, 0) == (6, 5)
    assert ec_add(Q, Q, 11, 0) == (3, 1)
    assert ec_add(P, P, 11, 0) is None

    # E(F_5): y^2=x^3+2, textbook's table contains exactly 6 points.
    pts5 = set(ec_points(5, 0, 2))
    assert pts5 == {None, (2, 0), (3, 2), (3, 3), (4, 1), (4, 4)}

    # A short Weierstrass singularity criterion cannot justify char 2.
    assert (4*1**3+27*1**2) % 2 != 0  # cubic has no repeated roots
    # Yet doubling requires inversion of 2*y=0: the formulas don't work.


def check_sources() -> None:
    def read(n: str) -> str:
        return from_chapters(BOOK, n)
    a = read("ch3_1_5.tex")
    b = read("ch3_1_6.tex")
    c = read("ch3_2_1.tex")
    d = read("ch3_2_2.tex")
    e = read("ch3_3_1.tex")
    f = read("ch3_3_2.tex")
    g = read("ch4_1_1.tex")

    assert r"Order(PermList(lastrow));" in a
    assert "gap> Order(last);" not in a
    assert r"n\ge2" in b and "空乘积" in b
    assert r"n\ge2" in c and "当 $n\ge3$" in c
    assert r"当 $i=0$ 时" in d and r"i\ne0" in d
    assert r"特征不为 $2$" in e
    assert r"4a^3+27b^2\ne0" in e
    assert "在 $\\mathbb Z_3$ 上" in f and "点数只有 $1,4,7$" in f
    assert r"1\ne0" in g and "每个} $a" in g

    audit = (BOOK/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    pages = list(range(START, END+1))
    assert len(pages) == 47 and pages[0] == 95 and pages[-1] == 141
    assert "| 3/8 | 95—141 | 47 |" in audit


def main() -> None:
    perms = check_symmetry()
    modular = check_additive_orders()
    shuffles = check_shuffles()
    curves, triples = check_elliptic_curves()
    check_figures_and_examples()
    check_sources()
    print(
        "Slinko round 3/8 (PDF pages 95-141): PASS; "
        f"{perms} permutations, {modular} additive residue orders, "
        f"{shuffles} perfect shuffle sizes, {curves} elliptic curves "
        f"and {triples} associativity triples enumerated."
    )


if __name__ == "__main__":
    main()
