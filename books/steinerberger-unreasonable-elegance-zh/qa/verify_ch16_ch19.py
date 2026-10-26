#!/usr/bin/env python3
"""Chapter 16–19 and entire-book backmatter source-level regression.

Run on a GitHub checkout, read-only, standard-library only.
Passing this script does NOT certify historical quotation fidelity,
physical figures, full mathematical proof QA, XeLaTeX or published PDF.
"""
from fractions import Fraction
from itertools import permutations
from math import sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def verify_probability() -> None:
    xs = tuple(range(1, 7))
    expectation = Fraction(sum(xs), 6)
    variance = sum((Fraction(x) - expectation)**2 for x in xs) / 6
    assert expectation == Fraction(7, 2)
    assert variance == Fraction(35, 12)
    assert Fraction(18*2, 37) == Fraction(36, 37)
    assert 1000000*(1-Fraction(36, 37)) == Fraction(1000000, 37)
    assert Fraction(1, 2) * 1 + Fraction(1, 4) * 2 == 1
    for n in range(1, 30):
        # St Petersburg: first heads on n-th toss pays 2**(n-1).
        truncated = sum(Fraction(2**(k-1), 2**k) for k in range(1, n+1))
        assert truncated == Fraction(n, 2)
    for n, k in ((10, 6), (20, 12)):
        from math import comb
        p = Fraction(comb(n, k), 2**n)
        assert 0 < p < 1
    # Dice LLN: Var(average n=1000) = (35/12)/1000.
    assert variance / 1000 == Fraction(35, 12000)
    # Check twenty-sided die concentration in exercise 16.12.
    mean20 = Fraction(21, 2)
    var20 = Fraction(20**2 - 1, 12)
    assert mean20 == Fraction(21, 2)
    assert var20 == Fraction(133, 4)
    cheb20 = var20 / (1000 * Fraction(5, 2)**2)
    assert cheb20 == Fraction(133, 25000)


def verify_transport() -> None:
    X = tuple(map(Fraction, ("0.26", "0.38", "0.46", "0.64", "0.89")))
    Y = tuple(map(Fraction, ("0", "0.12", "0.2", "0.32", "0.87")))
    def cost(xs, ys, perm):
        return sum(abs(xs[i]-ys[perm[i]]) for i in range(len(xs)))
    ordered = cost(X, Y, tuple(range(5)))
    assert ordered == Fraction(28, 25)   # 1.12
    assert min(cost(X,Y,p) for p in permutations(range(5))) == ordered
    alternative = (0, 2, 3, 1, 4)
    assert cost(X, Y, alternative) == ordered
    xx = tuple(map(Fraction, ("0", "0.3", "0.7", "1")))
    yy = tuple(map(Fraction, ("0.1", "0.65", "0.9", "1")))
    assert min(cost(xx,yy,p) for p in permutations(range(4))) == Fraction(13,20)


def verify_game_theory() -> None:
    # The Nash cake problem has one exact optimizer x=4/7.
    x = Fraction(4, 7)
    ann, bob = float(x)**(2/3), sqrt(1-float(x))
    assert abs(ann-0.688) < 0.002
    assert abs(bob-0.654) < 0.002
    assert (abs(2/(3*float(x)) - 1/(2*(1-float(x)))) < 1e-12)
    for v in range(1, 1000):
        t = v/1000
        assert t**(2/3)*sqrt(1-t) <= ann*bob+1e-12
    # Both payoff tables retain opposite numerical semantics:
    # prisoner years are costs; carbon table numbers are utilities.
    prison = (((2,2),(0,3)),((3,0),(1,1)))
    assert prison[0][0][0] < prison[1][0][0]  # C better than D given C
    assert prison[0][1][0] < prison[1][1][0]  # C better than D given D
    # Allais example: no fixed expected-utility model can prefer A and C.
    assert Fraction(2500*33 + 2400*66,100) == 2409
    assert Fraction(2500*33, 100) > Fraction(2400*34, 100)


def verify_source_coverage() -> None:
    main = (ROOT/"main.tex").read_text(encoding="utf-8")
    assert r"\backmatter" in main
    assert r"\usepackage{multicol}" in main
    for n in range(1, 20):
        assert rf"\input{{chapters/ch{n:02d}.tex}}" in main, n
        assert (ROOT/f"chapters/ch{n:02d}.tex").is_file(), n
    for name in ("acknowledgment", "references", "index"):
        assert rf"\input{{backmatter/{name}.tex}}" in main
        assert (ROOT/f"backmatter/{name}.tex").is_file()
    wrappers = {
        "ch16": ("ch16a", "ch16b", "ch16c"),
        "ch18": ("ch18a", "ch18b"),
    }
    for wrapper, dependencies in wrappers.items():
        s=(ROOT/f"chapters/{wrapper}.tex").read_text(encoding="utf-8")
        for dependency in dependencies:
            assert rf"\input{{chapters/{dependency}.tex}}" in s
    labels, refs = set(), set()
    exercise_counts = {"ch16c":7, "ch17":6, "ch18b":7}
    for name in ("ch16a","ch16b","ch16c","ch17","ch18a","ch18b","ch19"):
        data = (ROOT/f"chapters/{name}.tex").read_text(encoding="utf-8")
        stack = []
        for mat in re.finditer(r"\\(begin|end)\{([^}]+)\}", data):
            typ, env = mat.groups()
            if typ == "begin":
                stack.append(env)
            else:
                assert stack and stack[-1] == env, (name,env,stack)
                stack.pop()
        assert not stack,(name,stack)
        for lab in re.findall(r"\\label\{([^}]+)\}", data):
            assert lab not in labels, (name,lab)
            labels.add(lab)
        refs.update(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", data))
        if name in exercise_counts:
            sec = data.split(r"\section{练习}", 1)
            assert len(sec)==2,name
            assert len(re.findall(r"\\item\b",sec[1]))==exercise_counts[name]
    assert refs <= labels,refs-labels
    bib=(ROOT/"backmatter/references.tex").read_text(encoding="utf-8")
    bibitems=re.findall(r"\\bibitem\{ref-(\d{3})\}",bib)
    assert bibitems==[f"{i:03d}" for i in range(1,311)],len(bibitems)
    idx=(ROOT/"backmatter/index.tex").read_text(encoding="utf-8")
    assert len(re.findall(r"\\noindent\\hangindent=1em",idx))==394
    assert "原书页码" in idx and "英文原书" in idx
    assert "作者" not in bib[:200] or "原版" in bib
    ack=(ROOT/"backmatter/acknowledgment.tex").read_text(encoding="utf-8")
    assert r"\chapter*{致谢}" in ack


if __name__ == "__main__":
    verify_probability()
    verify_transport()
    verify_game_theory()
    verify_source_coverage()
    print("Steinerberger ch16–19 maths + original bibliography/index metadata: PASS")
