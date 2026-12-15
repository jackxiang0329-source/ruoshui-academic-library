#!/usr/bin/env python3
"""Independent finite-field mathematical checks for chapter 5, M200--M204.

Standard library only. Exhaustively confirms the unique degree<q polynomial
for each function F_q -> F_q for q=2,3,5; tests canonical compositional inverses,
Bézout normalization over GF(5), zero-polynomial/irreducibility boundaries,
and GF(4) minimal-polynomial divisibility including the zero counterexample.
Also asserts that theorem statements, not just editorial notes, contain the fixes.

Does NOT constitute a full mathematical formal proof or a compiled PDF check.
"""
from itertools import product
from pathlib import Path
from merged_tex import from_chapters

ROOT = Path(__file__).resolve().parents[1]


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a)


def padd(a, b, p):
    return trim(tuple((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b)))) if p == 0 else
                tuple(((a[i] if i < len(a) else 0) +
                       (b[i] if i < len(b) else 0)) % p
                      for i in range(max(len(a), len(b)))))


def pmul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % p
    return trim(c)


def pdivmod(a, b, p):
    a, b = trim(a), trim(b)
    assert b != (0,)
    q = [0] * max(1, len(a) - len(b) + 1)
    while a != (0,) and len(a) >= len(b):
        shift = len(a) - len(b)
        coefficient = a[-1] * pow(b[-1], -1, p) % p
        q[shift] = coefficient
        subtraction = (0,) * shift + tuple((-coefficient*x) % p for x in b)
        a = padd(a, subtraction, p)
    return trim(q), a


def peval(poly, x, p):
    y = 0
    for c in reversed(poly):
        y = (y*x + c) % p
    return y


def pgcd(a, b, p):
    while b != (0,):
        _, r = pdivmod(a, b, p)
        a, b = b, r
    assert a != (0,)
    lc_inv = pow(a[-1], -1, p)
    return trim(tuple(x*lc_inv % p for x in a))


def exact_function_check(p):
    # All p^p degree<p polynomial coefficient tuples give all p^p functions.
    tables = {}
    for coeffs in product(range(p), repeat=p):
        table = tuple(peval(coeffs, x, p) for x in range(p))
        assert table not in tables, (p, table)
        tables[table] = coeffs
    assert len(tables) == p**p

    tested_permutations = 0
    for fvalues, poly in tables.items():
        if len(set(fvalues)) != p:
            continue
        inverse = tuple(fvalues.index(i) for i in range(p))
        g = tables[inverse]
        assert all(peval(g, peval(poly, x, p), p) == x
                   and peval(poly, peval(g, x, p), p) == x
                   for x in range(p))
        assert tuple(peval(g, x, p) for x in range(p)) == inverse
        # g(x) and g(x)+x^p-x give the same inverse function, and
        # are different formal polynomials.
        vanishing = [0]*(p+1)
        vanishing[1] = (-1) % p
        vanishing[-1] = 1
        another = padd(g, vanishing, p)
        assert another != trim(g)
        assert all(peval(another, x, p) == inverse[x] for x in range(p))
        tested_permutations += 1
    assert tested_permutations == {2: 2, 3: 6, 5: 120}[p]
    return len(tables), tested_permutations


def check_gcds():
    # Last nonzero Euclidean remainder may be a non-monic constant.
    q, r = pdivmod((0, 2), (4,), 5)
    assert r == (0,) and q == (0, 3)
    assert pgcd((0, 2), (4,), 5) == (1,)
    assert pmul((0, 3), (4,), 5) == (0, 2)

    checked = 0
    for p in (2, 3):
        polys = [trim(a) for length in range(1, 4)
                 for a in product(range(p), repeat=length)
                 if a[-1] != 0]
        polys = list(dict.fromkeys(polys))
        for a in polys:
            for b in polys:
                d = pgcd(a, b, p)
                assert d[-1] == 1
                assert pdivmod(a, d, p)[1] == (0,)
                assert pdivmod(b, d, p)[1] == (0,)
                # Greatest common divisor is a common Bezout generator.
                checked += 1
    assert checked > 100
    return checked


def gf4mul(a, b):
    out = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                out ^= 1 << (i+j)
    if out & 4:
        out ^= 0b111  # x^2 = x+1 in GF(4)
    return out


def gf4eval(poly, x):
    acc = 0
    for c in reversed(poly):
        acc = gf4mul(acc, x) ^ c
    return acc


def check_minimal_polynomials():
    # All nonzero GF(4) elements are roots of t^(4-1)-1.
    p = 2
    target = (1, 0, 0, 1)
    vanishing_zero = (0, 1)  # minimal polynomial of 0
    assert pdivmod(target, vanishing_zero, p)[1] != (0,)
    minimal = {0: (0, 1), 1: (1, 1), 2: (1, 1, 1), 3: (1, 1, 1)}
    for x, m in minimal.items():
        assert gf4eval(m, x) == 0
        if x:
            assert pdivmod(target, m, p)[1] == (0,)
            for degree in range(1, len(m)-1):
                assert all(gf4eval(tuple(c)+(1,), x) != 0
                           for c in product(range(2), repeat=degree))
    return len(minimal)


def check_sources():
    def read(n):
        return from_chapters(ROOT, n)
    a, b, c, d, e = [read(f) for f in
                      ("ch5_1_1.tex", "ch5_1_3.tex", "ch5_1_4.tex",
                       "ch5_2_2.tex", "ch5_3_1.tex")]
    assert r"\item 若 $f+g\ne0$" in a
    assert "零多项式及非零常数不属于这两类" in b
    assert r"\deg f\ge1" in b
    assert r"\boxed{\gcd(f,g)=\operatorname{lc}(r_s)^{-1}r_s}" in c
    assert "贝祖系数也应随同最后余式一起归一化" in c
    assert r"$a\ne0$，$m(x)$" in d
    assert "唯一一个次数小于 $q$" in e
    assert r"g_1-g_0" in e
    for t in (a, b, c, d, e):
        assert "待修订" not in t and "旧译稿" not in t


def main():
    total = [exact_function_check(p) for p in (2, 3, 5)]
    assert total == [(4, 2), (27, 6), (3125, 120)]
    gcds = check_gcds()
    minpolys = check_minimal_polynomials()
    check_sources()
    print("Slinko chapter 5 polynomial boundaries PASS: 3156 function "
          "tables, 128 permutation inverses, "
          f"{gcds} gcd combinations and {minpolys} GF(4) minimal "
          "polynomials checked.")


if __name__ == "__main__":
    main()
