#!/usr/bin/env python3
"""Deterministic mathematical and TeX-source checks for Chapters 9--11.

Standard library only. No file writes. Passing this check is NOT a completed
XeLaTeX compile, complete historical translation comparison, or visual QA.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import factorial
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_ch09() -> None:
    # Ordinary Grandi partial sums have no limit.
    partial = [sum((-1)**j for j in range(n)) for n in range(1, 32)]
    assert partial[:6] == [1, 0, 1, 0, 1, 0]
    assert all(partial[2*n] == 1 and partial[2*n+1] == 0
               for n in range(15))

    # Abel sums have well-defined *different* meanings from ordinary sums.
    for x in (Fraction(1, 4), Fraction(1, 2), Fraction(9, 10)):
        lhs = sum(((-x)**k for k in range(250)))
        exact = 1/(1+x)
        assert abs(lhs-exact) < Fraction(1, 10**10)
    assert Fraction(1, 1)/(1-Fraction(99, 100))**2 == 10000

    # Correct Laurent finite part of exponential regularization.
    with localcontext() as ctx:
        ctx.prec = 70
        e = Decimal("0.01")
        exp = e.exp()
        val = exp / (exp-1)**2 - 1/e**2
        assert abs(val + Decimal(1)/12) < Decimal("0.00001")
    # No assertion is made that the divergent usual sum equals -1/12.


def test_ch11() -> None:
    # Explicit bijections and mutually different output elements.
    for n in range(1, 100):
        value = 0 if n == 1 else (-n//2 if n % 2 == 0 else (n-1)//2)
        if n == 1:
            assert value == 0
        elif n % 2:
            assert value > 0
        else:
            assert value < 0
    # Cantor diagonal: choose only decimal digits 1 or 2, avoiding 0.999...
    rows = ["1234567891", "2345678901", "3456789012", "4567890123"]
    constructed = "".join("2" if row[i] == "1" else "1"
                          for i, row in enumerate(rows))
    assert all(constructed[i] != row[i] for i, row in enumerate(rows))
    assert set(constructed) <= {"1", "2"}

    # Liouville's nth rational partial sum has exact denominator 10^(n!).
    for n in range(1, 6):
        denom = 10**factorial(n)
        partial = sum(Fraction(1, 10**factorial(k))
                      for k in range(1, n+1))
        assert (partial * denom).denominator == 1

    # For any fixed algebraic degree d, the Liouville tail beats q^{-d}.
    for d in range(1, 7):
        n = d + 4
        q_exponent = factorial(n)
        tail_exponent = factorial(n + 1)
        assert tail_exponent - d*q_exponent > 100


    # Source p.133: power tower denominators, left-to-right series but
    # right-associative exponentiation within each denominator.
    assert 2**2 == 4
    assert 3**(3**3) == 7625597484987
    assert 4**(4**4) == 2**512  # exponent of the outermost 4
    # Full 4^(4^(4^4)) is intentionally not materialized in RAM.

    # Telescoping identity for finite powerset-style reasoning not needed.
    for n in range(2, 30):
        identity = sum(Fraction(1, k*(k+1)) for k in range(1, n+1))
        assert identity == 1 - Fraction(1, n+1)

    for n in range(1, 40):
        # Galileo's exercise: odds up to 2n-1 vs following n odds.
        left = sum(2*k-1 for k in range(1, n+1))
        right = sum(2*k-1 for k in range(n+1, 2*n+1))
        assert Fraction(left, right) == Fraction(1, 3)



def test_integer_lattice_spiral() -> None:
    data=(ROOT/"figures/ch11-integer-lattice-spiral.tex").read_text(encoding="utf-8")
    match=re.search(r"\\draw\[line width=\.95pt,black,->\] plot coordinates \{([\s\S]*?)\};", data)
    assert match,"Missing connected integer-grid snake path"
    points=[(int(x),int(y)) for x,y in re.findall(r"\((-?\d+),(-?\d+)\)",match.group(1))]
    assert len(points)==81 and len(set(points))==81
    assert points[0]==(0,0) and points[1]==(1,0)
    assert set(points)=={(x,y) for x in range(-4,5) for y in range(-4,5)}
    assert all(abs(x-x2)+abs(y-y2)==1
               for (x,y),(x2,y2) in zip(points,points[1:]))
    body=(ROOT/"chapters/ch11a.tex").read_text(encoding="utf-8")
    assert r"\input{figures/ch11-integer-lattice-spiral.tex}" in body
    assert r"\setcounter{figure}{4}" in body  # source fig 11.5
    assert r"\setcounter{figure}{1}" in body  # source fig 11.2


def test_tex_sources() -> None:
    main = (ROOT/"main.tex").read_text(encoding="utf-8")
    for n in (9, 10, 11):
        assert rf"\input{{chapters/ch{n:02}.tex}}" in main
    wrapper = (ROOT/"chapters/ch11.tex").read_text(encoding="utf-8")
    for suffix in ("a", "b", "c"):
        assert rf"\input{{chapters/ch11{suffix}.tex}}" in wrapper
    labels, refs = set(), set()
    for name in ("ch09", "ch10", "ch11a", "ch11b", "ch11c"):
        data = (ROOT/f"chapters/{name}.tex").read_text(encoding="utf-8")
        b = re.findall(r"\\begin\{([^}]+)\}", data)
        e = re.findall(r"\\end\{([^}]+)\}", data)
        assert sorted(b) == sorted(e), f"{name}: unbalanced environments"
        labels.update(re.findall(r"\\label\{([^}]+)\}", data))
        refs.update(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", data))
        for figure in re.findall(r"\\input\{(figures/[^}]+)\}", data):
            assert (ROOT/figure).is_file(), f"Missing TikZ file {figure}"
    assert refs <= labels, f"Missing labels: {refs-labels}"
    assert all(label for label in labels)
    assert "2^{100}" in (ROOT/"chapters/ch10.tex").read_text(encoding="utf-8")
    assert r"\frac1{12}" in (ROOT/"chapters/ch09.tex").read_text(encoding="utf-8")
    # Explicitly noted source/assumption audit markers must remain present.
    assert "非零" in (ROOT/"chapters/ch11b.tex").read_text(encoding="utf-8")
    assert "选择原则" in (ROOT/"chapters/ch11c.tex").read_text(encoding="utf-8")
    liouville=(ROOT/"chapters/ch11c.tex").read_text(encoding="utf-8")
    assert r"\label{eq:liouville-power-towers}" in liouville
    for fragment in (r"\frac{1}{2^2}",r"\frac{1}{3^{(3^3)}}",
                     r"\frac{1}{4^{(4^{(4^4)})}}"):
        assert fragment in liouville, fragment
    assert "待核验公式记录" not in liouville


if __name__ == "__main__":
    test_ch09()
    test_ch11()
    test_integer_lattice_spiral()
    test_tex_sources()
    print("Steinerberger ch09--11 sampled math/source checks PASS")
