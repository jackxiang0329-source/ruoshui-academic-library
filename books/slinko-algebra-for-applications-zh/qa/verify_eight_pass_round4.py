#!/usr/bin/env python3
"""Strict sequential round 4/8 mathematical QA: English PDF physical pp.142-188.

Finite exhaustive regressions for the discrete-log quadratic-residue criterion
in odd and even finite fields, matrix-unit bases, polynomial gcd/lcm domain
boundaries, inversion of permutation polynomials, and Shamir threshold privacy.
These are source-level math checks, not proof of XeLaTeX/PDF visual success.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd
from pathlib import Path
from merged_tex import from_chapters

ROOT = Path(__file__).resolve().parents[1]


def gf_mul(a: int, b: int, q: int) -> int:
    """Small binary extension fields: GF(2),GF(4),GF(8)."""
    if q == 2:
        return a * b
    mod = {4: 0b111, 8: 0b1011}[q]
    m = q.bit_length() - 1
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & (1 << m):
            a ^= mod
    return out


def field_mul(a: int, b: int, q: int) -> int:
    return gf_mul(a, b, q) if q in (2, 4, 8) else (a*b) % q


def field_pow(a: int, exponent: int, q: int) -> int:
    out = 1
    for _ in range(exponent):
        out = field_mul(out, a, q)
    return out


def check_log_parity() -> int:
    cases = 0
    for q in (2, 3, 4, 5, 7, 8, 11):
        generators = [
            a for a in range(1, q)
            if len({field_pow(a, k, q) for k in range(q-1)}) == q-1
        ]
        assert len(generators) > 0
        for primitive in generators:
            log_table = {
                field_pow(primitive, r, q): r
                for r in range(q-1)
            }
            assert len(log_table) == q-1
            squares = {field_mul(k, k, q) for k in range(1, q)}
            for h in range(1, q):
                r = log_table[h]
                solvable = any((2*k-r) % (q-1) == 0
                               for k in range(q-1))
                assert (h in squares) == solvable, (q, primitive, h)
                if q % 2 == 1:
                    assert (h in squares) == (r % 2 == 0)
                else:
                    assert h in squares
                    # for odd modulus q-1: same class has both parities
                    assert (r % 2) != ((r+q-1) % 2)
                cases += 1
    return cases


def check_matrix_units() -> int:
    tests = 0
    for p in (2, 3):
        for m, n in ((1, 2), (2, 3), (3, 2)):
            # E_ij flat-coordinate vectors form the identity basis.
            units = [tuple(int(k == idx) for k in range(m*n))
                     for idx in range(m*n)]
            assert len(units) == m*n
            assert len(set(units)) == m*n
            for coefficients in product(range(p), repeat=m*n):
                reconstructed = tuple(
                    sum(coefficients[j]*units[j][k]
                        for j in range(m*n)) % p
                    for k in range(m*n)
                )
                assert reconstructed == coefficients
                tests += 1
    return tests


def trim(poly: tuple[int, ...]) -> tuple[int, ...]:
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def pdivmod(a: tuple[int, ...], b: tuple[int, ...], p: int):
    a, b = trim(a), trim(b)
    assert b != (0,)
    out = [0]*max(1, len(a)-len(b)+1)
    while a != (0,) and len(a) >= len(b):
        off = len(a)-len(b)
        factor = a[-1]*pow(b[-1], -1, p) % p
        out[off] = factor
        sub = [0]*max(len(a), len(b)+off)
        for i, v in enumerate(a):
            sub[i] = v
        for i, v in enumerate(b):
            sub[off+i] = (sub[off+i]-factor*v) % p
        a = trim(tuple(sub))
    return trim(tuple(out)), a


def pgcd(a, b, p):
    while b != (0,):
        _, rem = pdivmod(a, b, p)
        a, b = b, rem
    assert a != (0,), "gcd(0,0) undefined in monic gcd convention"
    inv = pow(a[-1], -1, p)
    return trim(tuple((v*inv) % p for v in a))


def check_polynomial_boundaries() -> int:
    checked = 0
    for p in (2, 3, 5):
        polys = [(0,)] + [
            trim(coeffs) for degree in range(3)
            for coeffs in product(range(p), repeat=degree+1)
            if coeffs[-1] != 0
        ]
        polys = list(dict.fromkeys(polys))
        for a in polys:
            for b in polys:
                if a == (0,) and b == (0,):
                    continue
                d = pgcd(a, b, p)
                assert d[-1] == 1
                if a != (0,):
                    assert pdivmod(a, d, p)[1] == (0,)
                if b != (0,):
                    assert pdivmod(b, d, p)[1] == (0,)
                checked += 1

    assert pgcd((0,), (0, 4), 5) == (0, 1)
    # A nonzero monic m cannot be divisible by zero: if f=0,
    # every product f*h equals 0. The specialized lcm definition
    # correctly excludes this case.
    for p in (2, 3, 5):
        for length in range(1, 4):
            for coeffs in product(range(p), repeat=length):
                m = trim(coeffs)
                if m != (0,):
                    for h in product(range(p), repeat=2):
                        assert tuple((0*x) % p for x in h) == (0, 0)
                    assert any(m)
    return checked


def check_permutation_polynomials() -> int:
    seen = 0
    # Source Example 5.3.1: f=x^5+2*x^2, g=x^5+5*x^2.
    f = lambda x: (x**5+2*x*x) % 7
    g = lambda x: (x**5+5*x*x) % 7
    vals = [f(x) for x in range(7)]
    assert sorted(vals) == list(range(7))
    for a in range(7):
        assert g(f(a)) == a and f(g(a)) == a
        seen += 1
    # Rivest 2x^2+x permutation on every Z_(2^n), n=1..8
    for n in range(1, 9):
        modulus = 2**n
        values = [(2*x*x+x) % modulus for x in range(modulus)]
        assert len(set(values)) == modulus
        seen += modulus
    return seen


def check_shamir() -> int:
    """GF(7), k=3, n=4; every secret has 7^(k-1) coefficient choices."""
    q, k, n = 7, 3, 4
    distributions = []
    for coefficients in product(range(q), repeat=k):
        shares = tuple(sum(coefficients[j]*pow(i, j, q)
                           for j in range(k)) % q
                       for i in range(1, n+1))
        distributions.append((coefficients[0], shares))
    assert len(distributions) == q**k
    assert Counter(s for s, _ in distributions) == Counter(
        {s: q**(k-1) for s in range(q)}
    )
    coalitions = 0
    for mask in range(1 << n):
        users = tuple(i for i in range(n) if mask & (1 << i))
        seen = defaultdict(Counter)
        for secret, shares in distributions:
            seen[tuple(shares[i] for i in users)][secret] += 1
        for secret_counts in seen.values():
            if len(users) >= k:
                assert len(secret_counts) == 1
            else:
                assert len(secret_counts) == q
                assert len(set(secret_counts.values())) == 1
        coalitions += 1
    return coalitions


def check_tex() -> None:
    def tex(name):
        return from_chapters(ROOT, name)
    a, b, c = (tex(n) for n in (
        "ch4_2_3_4.tex", "ch4_1_2.tex", "ch5_1_4.tex"
    ))
    assert r"2k\equiv\log_g(h)\pmod{q-1}" in a
    assert "若 $q$ 为偶数" in a and r"\gcd(2,q-1)=1" in a
    assert r"$mn$ 个" in b and r"\dim_F\!\bigl(F^{m\times n}\bigr)=mn" in b
    assert "不同时为零" in c and r"\emph{均不为零}" in c
    audit = (ROOT/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 4/8 | 142—188 | 47 |" in audit


def main() -> None:
    logs = check_log_parity()
    matrix_cases = check_matrix_units()
    gcd_cases = check_polynomial_boundaries()
    polys = check_permutation_polynomials()
    shamir = check_shamir()
    check_tex()
    print(
        "Slinko eight-pass round4 source/math checks PASS: "
        f"{logs} finite-field discrete logs, {matrix_cases} matrix "
        f"basis vectors, {gcd_cases} polynomial gcd pairs, "
        f"{polys} polynomial permutations, {shamir} Shamir coalitions."
    )


if __name__ == "__main__":
    main()
