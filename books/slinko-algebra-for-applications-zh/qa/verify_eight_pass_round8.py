#!/usr/bin/env python3
"""Slinko eight-pass audit, round 8/8: original English PDF pp.330--376.

Independent finite arithmetic: GF(5) elliptic group, mod-95701 elliptic
ElGamal 12-item decryption, seven large-integer ElGamal blocks,
GF(3) error-correcting matrices, GF(9) polynomial arithmetic, six ternary
fingerprint words, Huffman and Fitingof compression, and literature/index
coverage. Standard Python library only.

This checks source/math regressions. It is NOT a Chinese PDF visual, XeLaTeX,
GAP-executable, GitHub Actions or clean-rebuild acceptance certificate.
"""
from __future__ import annotations
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import re
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]


def ec_points(p, a, b):
    pts = [None]
    pts.extend((x, y) for x in range(p) for y in range(p)
               if (y*y-x*x*x-a*x-b) % p == 0)
    return pts


def ec_add(P, Q, p, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    X, Y = Q
    if x == X and (y+Y) % p == 0:
        return None
    if P == Q:
        den = 2*y % p
        num = 3*x*x+a
    else:
        den = (X-x) % p
        num = Y-y
    slope = num*pow(den, -1, p) % p
    z = (slope*slope-x-X) % p
    w = (slope*(x-z)-y) % p
    return z, w


def ec_mul(k, P, p, a):
    R = None
    while k:
        if k & 1:
            R = ec_add(R, P, p, a)
        P = ec_add(P, P, p, a)
        k >>= 1
    return R


def check_ec5():
    p, a, b = 5, 0, 2
    pts = ec_points(p, a, b)
    assert set(pts) == {None, (2,0), (3,2), (3,3), (4,1), (4,4)}
    for P in pts:
        for Q in pts:
            assert ec_add(P, Q, p, a) in pts
    assert ec_mul(6, (4, 1), p, a) is None
    assert all(ec_mul(k, (4, 1), p, a) is not None for k in range(1, 6))
    return len(pts)


def check_elliptic_elgamal():
    # Parse published display data rather than retype 36 elliptic points.
    src = (BOOK/"chapters/ch11_3_4_2.tex").read_text(encoding="utf8")
    p, a, b = 95701, 0, 12345
    point_pat = r"M\[(\d+)\]:=EllipticCurvePoint\(FamilyObj\(P\),\[(\d+),(\d+)\]\)"
    raw = re.findall(point_pat, src)
    assert len(raw) == 12
    messages = [None]*12
    for idx, x, y in raw:
        messages[int(idx)-1] = (int(x), int(y))
    assert all(x is not None for x in messages)

    Q = (88134, 77186)
    published = (27015, 92968)
    assert ec_mul(373, Q, p, a) == published

    # Capture the 12 ciphertext pairs from the original GAP result.
    beg = src.index("gap> C;\n")
    end = src.index(r"\end{verbatim}", beg)
    ciphertext = re.findall(
        r"\[\s*\(\s*(\d+),\s*(\d+)\s*\),\s*"
        r"\(\s*(\d+),\s*(\d+)\s*\)\s*\]",
        src[beg:end],
    )
    assert len(ciphertext) == 12, len(ciphertext)
    tested = 0
    for msg, raw_four in zip(messages, ciphertext):
        C1 = (int(raw_four[0]), int(raw_four[1]))
        C2 = (int(raw_four[2]), int(raw_four[3]))
        for P in (msg, C1, C2):
            assert (P[1]**2-P[0]**3-b) % p == 0
        neg_shared = ec_mul(373, C1, p, a)
        neg_shared = (neg_shared[0], (-neg_shared[1]) % p)
        assert ec_add(C2, neg_shared, p, a) == msg
        tested += 1
    assert "gap> p:=95701;;" in src
    assert "gap> G:=EllipticCurveGroup(0,12345,p);" in src
    assert "gap> M1:=[];;" in src
    return tested


def check_elgamal_mod():
    path = BOOK/"chapters/ch11_4_3.tex"
    src = path.read_text(encoding="utf8")
    start = src.index("gap> c:=[")
    end = src.index("];;", start)
    pairs = re.findall(r"\[\s*(\d+),\s*(\d+)\s*\]",src[start:end])
    assert len(pairs) == 7, pairs
    expect = [
        19244117112225192941, 16191522142944411631,
        22224125164116222533, 15282944412628192319,
        30193215411522152315, 24302941141124131541,
        16252841182531282943,
    ]
    p, key = 123456789987654353003, 5191
    for (a, b), expected in zip(pairs, expect):
        a, b = int(a), int(b)
        assert gcd(a, p) == 1
        got = b*pow(pow(a, key, p), -1, p) % p
        assert got == expected
    assert "PowerMod(c[i][1],-kB,p)" in src
    return len(pairs)


def check_ternary_fingerprint():
    C = [
        (1,)*6, (2,)*6, (3,)*6,
        (1,2,3,1,2,3), (2,3,1,2,3,1), (3,1,2,3,1,2),
    ]
    lengths = [
        sum(x != y for x, y in zip(a, b))
        for a, b in combinations(C, 2)
    ]
    assert len(lengths) == 15 and min(lengths) == 4
    assert lengths.count(4) == 9 and lengths.count(6) == 6
    # RS example fingerprint code dimension four over GF(17).
    assert 17**4 == 83521 and 13 > 16*(1-1/4)
    return len(lengths)


def check_ternary_code():
    H = [
        (1,2,1,2,1,1),
        (1,2,1,0,2,2),
        (2,1,0,1,0,1),
    ]
    cols = [tuple(row[i] for row in H) for i in range(6)]
    assert all(any(col) for col in cols)
    assert len({tuple(t*x%3 for x in col)
                for col in cols for t in (1,2)}) == 12
    G = [
        (1,0,0,2,2,2),
        (0,1,0,1,1,1),
        (0,0,1,2,0,1),
    ]
    assert all(sum(h[i]*g[i] for i in range(6)) % 3 == 0
               for h in H for g in G)
    y = (0,2,2,2,2,2)
    syndrome = tuple(sum(h[i]*y[i] for i in range(6)) % 3 for h in H)
    assert syndrome == tuple(2*x%3 for x in cols[2])
    return 12


def check_compression():
    assert 3/4+1/4 == 1
    for lens in ([2,3,3,3,3,3,4,5,5], [2,2,3,3,3,3]):
        assert sum(2.0**(-v) for v in lens) == 1.0
    assert 28*2**(-6)+72*2**(-7) == 1.0
    assert (28*6+72*7)/100 == 6.72
    mean = 2*(.26+.24)+3*(.14+.13+.12+.11)
    assert abs(mean-2.5) < 1e-12
    # Weight-two length-15 vector positions 7, 13.
    binary = ''.join('1' if i in (7,13) else '0'
                     for i in range(1,16))
    assert binary == "000000100000100"
    assert comb(15-7,2)+comb(15-13,1) == 30
    assert 35+4+3+1 == 43
    return 6


def check_source_coverage():
    def tex(name):
        return from_chapters(BOOK, name)
    assert "必须合并" in tex("ch11_8_1_3.tex")
    assert "PowerMod(c[i][1],-kB,p)" in tex("ch11_4_3.tex")
    refs = tex("ch11_references.tex")
    # Original bibliography: 26 numbered literature entries.
    assert refs.count(r"\item ") == 26
    index = tex("index_zh.tex")
    for section in (
        "number", "crypto", "group_curve", "field_poly", "sharing",
        "code", "fingerprint", "compression", "appendix",
    ):
        assert f"chapters/index_zh_{section}.tex" in index
    index_count = sum(tex(f"index_zh_{section}.tex").count(r"\SIndex{")
                      for section in (
                          "number","crypto","group_curve","field_poly",
                          "sharing","code","fingerprint","compression",
                          "appendix"
                      ))
    assert index_count >= 250, index_count
    audit = (BOOK/"qa/EIGHT_PASS_AUDIT.md").read_text(encoding="utf8")
    assert "| 8/8 | 330—376 | 47 |" in audit
    return index_count


def main():
    assert check_ec5() == 6
    assert check_elliptic_elgamal() == 12
    assert check_elgamal_mod() == 7
    assert check_ternary_fingerprint() == 15
    assert check_ternary_code() == 12
    assert check_compression() == 6
    idx = check_source_coverage()
    print("Slinko round8 math/source QA PASS: GF5 elliptic group, "
          "12 elliptic ciphertexts, 7 modular ElGamal blocks, "
          "15 ternary fingerprint pairs, 12 nonzero GF3 syndromes, "
          f"prefix/Huffman/Fitingof and {idx} Chinese index entries")


if __name__ == "__main__":
    main()
