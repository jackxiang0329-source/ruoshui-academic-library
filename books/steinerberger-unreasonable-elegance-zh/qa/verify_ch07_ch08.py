#!/usr/bin/env python3
"""Exact/numeric regression and source structure for Chapters 7--8.

This verifies specific equations and stable source references, not every
historical quotation, diagram's original-page parity, or complete XeLaTeX PDF.
No local working file is created or modified by this script.
"""
from fractions import Fraction
from math import floor, pi, sqrt
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def verify_dirichlet() -> None:
    # Fraction-based exact implementation for a sample of rational x (incl. negatives).
    for x in (Fraction(-5, 7), Fraction(-1, 3), Fraction(0),
              Fraction(17, 13), Fraction(2)):
        for n in range(1, 31):
            exists = False
            for q in range(1, n + 1):
                # q*x is rational: both neighboring integers cover the closest choice.
                scaled = q*x
                p = scaled.numerator // scaled.denominator
                for candidate in (p, p + 1):
                    error = abs(x - Fraction(candidate, q))
                    if error < Fraction(1, n*q):
                        exists = True
                        break
                if exists:
                    break
            assert exists, (x, n)

    # For sqrt(2), the lower bound and Pell approximants are well supported.
    for q in range(1, 1500):
        p = round(q*sqrt(2))
        assert abs(sqrt(2) - p/q) > 1/(10*q*q)
    P = [0, 1]
    for n in range(2, 14):
        P.append(2*P[-1] + P[-2])
    for n in range(1, 13):
        p, q = P[n-1]+P[n], P[n]
        assert (p*p - 2*q*q) == (-1)**n
        assert abs(p/q-sqrt(2)) <= 1/(2*q*q) + 1e-13


def verify_series() -> None:
    assert Fraction(1, 1) / (1 - Fraction(1, 3)) == Fraction(3, 2)
    assert Fraction(2, 1) * Fraction(3, 2) == Fraction(3, 1)
    assert Fraction(2, 1)*Fraction(3, 2)*Fraction(5, 4) == Fraction(15, 4)

    # Finite telescoping identities (strict unboundedness is needed for limit 1/a1).
    for n in range(2, 50):
        a = [Fraction(k) for k in range(1, n+2)]
        partial = sum((a[k]-a[k-1])/(a[k-1]*a[k]) for k in range(1, len(a)))
        assert partial == 1/a[0]-1/a[-1]
    bounded = [Fraction(2)-Fraction(1, k) for k in range(1, 100)]
    partial = sum((bounded[k]-bounded[k-1])/(bounded[k-1]*bounded[k])
                  for k in range(1, len(bounded)))
    assert partial < Fraction(1, 1)  # source's unqualified limit would be false

    assert sum(Fraction(n, 2**n) for n in range(1, 80)) > Fraction(199, 100)
    assert abs(sum(1/(n*n) for n in range(1, 10001))-pi*pi/6) < 0.00011
    zeta3 = sum(1/(n**3) for n in range(1, 20001))
    apery = 2.5*sum(((-1)**(k-1)) /
                    (k**3 * float(_comb(2*k, k))) for k in range(1, 20))
    assert abs(zeta3-apery) < 2e-9
    assert sum(Fraction(1, n*(n+2)) for n in range(1, 4000)) < Fraction(3, 4)


def _comb(n: int, k: int) -> int:
    from math import comb
    return comb(n, k)



def verify_geometric_series_fig81() -> None:
    figure=(ROOT/"figures/ch08-geometric-halves.tex").read_text(encoding="utf-8")
    # Full rectangle [0,4]x[0,2], area=8; the right half has
    # dyadic horizontal subdivisions.
    assert r"(0,0) rectangle (4,2)" in figure
    expected=[(2,0,2,2),(2,1,4,1),(2,1.5,4,1.5),
              (2,1.75,4,1.75),(2,1.875,4,1.875)]
    for x1,y1,x2,y2 in expected:
        key=f"({x1},{y1})--({x2},{y2})"
        assert key in figure,key
    for n in (2,4,8,16):
        assert rf"\frac1{{{n}}}" in figure or rf"\frac1{n}" in figure
    assert sum(Fraction(1,2**k) for k in range(1,10))==Fraction(511,512)
    body=(ROOT/"chapters/ch08a.tex").read_text(encoding="utf-8")
    assert r"\input{figures/ch08-geometric-halves.tex}" in body


def verify_source() -> None:
    main = (ROOT/"main.tex").read_text(encoding="utf-8")
    for chapter in (7, 8):
        assert rf"\input{{chapters/ch{chapter:02d}.tex}}" in main
    labels, references = set(), set()
    for filename in ("ch07a.tex", "ch07b.tex", "ch08a.tex",
                     "ch08b.tex", "ch08c.tex"):
        source = (ROOT/"chapters"/filename).read_text(encoding="utf-8")
        begin = re.findall(r"\\begin\{([^}]+)\}", source)
        end = re.findall(r"\\end\{([^}]+)\}", source)
        assert sorted(begin) == sorted(end), filename
        labels |= set(re.findall(r"\\label\{([^}]+)\}", source))
        references |= set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", source))
        for figure in re.findall(r"\\input\{(figures/[^}]+)\}", source):
            assert (ROOT/figure).is_file(), figure
    assert not (references-labels), f"Unresolved cross references: {references-labels}"
    chapter8 = (ROOT/"chapters/ch08a.tex").read_text(encoding="utf-8")
    assert r"\frac32" in chapter8 and "4/3" in chapter8
    chapter7 = (ROOT/"chapters/ch07a.tex").read_text(encoding="utf-8")
    assert r"\mathbb Z" in chapter7


if __name__ == "__main__":
    verify_dirichlet()
    verify_series()
    verify_geometric_series_fig81()
    verify_source()
    print("Steinerberger Chapters 7--8 mathematics and source regression PASS")
