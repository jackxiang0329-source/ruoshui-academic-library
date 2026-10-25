#!/usr/bin/env python3
"""Chapter 12–15 source and sampled exact mathematics checks.

Standard library; read-only. Pass = local formulas and source structure checked.
It does not certify the Springer illustrations, translated quotations, or XeLaTeX.
"""
from fractions import Fraction
from math import comb, factorial, isclose, pi, sin, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_monte_carlo() -> None:
    assert Fraction(comb(10, 6), 2**10) == Fraction(105, 512)
    assert abs(793*4/1000 - 3.172) < 1e-12
    assert Fraction(2*5*3408, 2*3*1808) == Fraction(355, 113)
    # Five Monte Carlo samples are not a 100% coverage confidence interval.
    n1 = (199, 223, 210, 194, 187)
    n2 = (1959, 1963, 1995, 2032, 2035)
    n3 = (19485, 19531, 19680, 19716, 19784)
    assert (min(n1), max(n1)) == (187, 223)
    assert (min(n2), max(n2)) == (1959, 2035)
    assert (min(n3), max(n3)) == (19485, 19784)


def test_chaos() -> None:
    def d(x):
        return 2*x if x <= 0.5 else 2*x-1

    def f(x):
        return 4*x*(1-x)

    def h(y):
        return sin(2*pi*y)**2

    # The source-defined endpoint x=1/2 contradicts d(x)={2x} there.
    assert d(0.5) == 1
    assert (2*0.5) % 1 == 0

    # f(h(y))=h(d(y)) is a valid *semiconjugacy* but not a conjugacy:
    # h(0)=h(0.5), so h is not injective.
    assert isclose(h(0), h(0.5), abs_tol=1e-25)
    for i in range(1001):
        y = i/1000
        assert isclose(f(h(y)), h(d(y)), rel_tol=1e-11, abs_tol=1e-11)

    # 3/4 is an unstable fixed point (derivative -2), not stable.
    assert f(0.75) == 0.75
    assert 4-8*0.75 == -2
    # k-th shift can separate very close exact rationals.
    x, y = Fraction(1, 7), Fraction(1, 7)+Fraction(1, 2**20)
    assert abs(x-y) == Fraction(1, 2**20)


def test_franklin() -> None:
    tex = (ROOT/"figures/ch15-franklin-magic-square.tex").read_text(encoding="utf-8")
    body = tex.split(r"\begin{tabular}{*{16}{r}}", 1)[1]
    body = body.split(r"\end{tabular}", 1)[0]
    matrix = [
        [int(x) for x in re.findall(r"\d+", row)]
        for row in body.split(r"\\") if row.strip()
    ]
    assert len(matrix) == 16
    assert all(len(row) == 16 for row in matrix)
    assert sorted(sum(matrix, [])) == list(range(1, 257))
    assert all(sum(row) == 2056 for row in matrix)
    assert all(sum(matrix[i][j] for i in range(16)) == 2056 for j in range(16))
    for i in range(13):
        for j in range(13):
            assert sum(matrix[a][b] for a in range(i, i+4)
                       for b in range(j, j+4)) == 2056


def test_napoleon() -> None:
    # TikZ ch15-napoleon.tex uses exactly these symbolic coordinates.
    r3 = sqrt(3)
    A, B, C = (0., 0.), (4., 0.), (1.4, 2.7)
    P = (2., -2*r3)
    Q = (2.7+1.35*r3, 1.35+1.3*r3)
    R = (.7-1.35*r3, 1.35+.7*r3)

    def bary(t):
        return (sum(x for x, y in t)/3, sum(y for x, y in t)/3)

    def length(U, V):
        return ((U[0]-V[0])**2+(U[1]-V[1])**2)**.5

    for tri in ((A,B,P), (B,C,Q), (C,A,R)):
        a,b,c=tri
        assert isclose(length(a,b),length(b,c),abs_tol=1e-12)
        assert isclose(length(b,c),length(c,a),abs_tol=1e-12)

    U,V,W = [bary(t) for t in ((A,B,P),(B,C,Q),(C,A,R))]
    assert isclose(length(U,V),length(V,W),abs_tol=1e-12)
    assert isclose(length(V,W),length(W,U),abs_tol=1e-12)


def test_tex_sources() -> None:
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    for ch in (12,13,14,15):
        assert rf"\input{{chapters/ch{ch:02d}.tex}}" in main
    for name in ("ch13a","ch15a","ch15b"):
        assert (ROOT/f"chapters/{name}.tex").exists()
    assert r"\input{chapters/ch13a.tex}" in (ROOT/"chapters/ch13.tex").read_text(encoding="utf-8")
    w=(ROOT/"chapters/ch15.tex").read_text(encoding="utf-8")
    for suffix in ("a","b"):
        assert rf"\input{{chapters/ch15{suffix}.tex}}" in w

    labels, refs = set(), set()
    for name in ("ch12","ch13a","ch14","ch15a","ch15b"):
        s=(ROOT/f"chapters/{name}.tex").read_text(encoding="utf-8")
        stack=[]
        for m in re.finditer(r"\\(begin|end)\{([^}]+)\}",s):
            mode,env=m.groups()
            if mode=="begin":
                stack.append(env)
            else:
                assert stack and stack[-1]==env, (name,env,stack)
                stack.pop()
        assert not stack,(name,stack)
        for x in re.findall(r"\\label\{([^}]+)\}",s):
            assert x not in labels,(name,x)
            labels.add(x)
        refs.update(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",s))
        for f in re.findall(r"\\input\{(figures/[^}]+)\}",s):
            assert (ROOT/f).is_file(),(name,f)
    assert refs <= labels,refs-labels
    for name,num in (("ch12",6),("ch13a",8),("ch14",2),("ch15b",3)):
        data=(ROOT/f"chapters/{name}.tex").read_text(encoding="utf-8")
        last=data.split(r"\section{练习}",1)
        assert len(last)==2,name
        assert len(re.findall(r"\\item\b",last[-1]))==num,(name,num)


if __name__=="__main__":
    test_monte_carlo()
    test_chaos()
    test_franklin()
    test_napoleon()
    test_tex_sources()
    print("Steinerberger ch12-15 exact sampled math and source checks PASS")
