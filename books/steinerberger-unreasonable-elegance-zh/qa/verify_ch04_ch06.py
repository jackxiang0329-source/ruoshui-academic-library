#!/usr/bin/env python3
"""Source and independent mathematical regressions for chapters 4--6.
Does not substitute for checking all historical quotations, figure comparison,
XeLaTeX compilation or full-book publication QA.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def next_rule(rule: int, current: list[int]) -> list[int]:
    return [(rule >> ((current[i-1] if i else 0) * 4
                      + current[i] * 2
                      + (current[i+1] if i+1 < len(current) else 0))) & 1
            for i in range(len(current))]


def game_of_life(initial: set[tuple[int, int]]) -> set[tuple[int, int]]:
    universe = {(x + dx, y + dy) for x, y in initial
                for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    result = set()
    for x, y in universe:
        neighbors = sum((x + dx, y + dy) in initial
                        for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                        if dx or dy)
        if neighbors == 3 or (neighbors == 2 and (x, y) in initial):
            result.add((x, y))
    return result


def pell(n: int) -> list[int]:
    values = [0, 1]
    for _ in range(2, n + 1):
        values.append(2 * values[-1] + values[-2])
    return values


def verify_math() -> None:
    # Chapter 4: Wolfram elementary automata, one black cell initial condition.
    for rule, bits in [(94, "01011110"), (50, "00110010"),
                       (30, "00011110"), (110, "01101110")]:
        assert "".join(str((rule >> k) & 1) for k in range(7, -1, -1)) == bits
    original = [0] * 31
    original[15] = 1
    for rule in (94, 50, 30, 12, 14, 13, 110):
        step = original.copy()
        for _ in range(25):
            assert len(step) == len(original)
            assert set(step) <= {0, 1}
            step = next_rule(rule, step)
    assert next_rule(94, original)[14:17] == [1, 1, 1]
    assert next_rule(50, original)[14:17] == [1, 0, 1]
    assert next_rule(30, original)[14:17] == [1, 1, 1]
    glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
    moved = glider.copy()
    for _ in range(4):
        moved = game_of_life(moved)
    assert moved == {(x + 1, y + 1) for x, y in glider}

    # Chapter 5: mathematical induction, tiling size, Catalan-like identities.
    for n in range(1, 100):
        assert n <= 2 ** n
        assert sum(2 * k - 1 for k in range(1, n + 1)) == n * n
        assert (4 ** n - 1) % 3 == 0
        assert (2 ** (2 * n) - 1) % 3 == 0
        assert sum(range(1, n + 1)) == n * (n + 1) // 2
        assert sum(k * k for k in range(1, n + 1)) == n * (n + 1) * (2*n + 1) // 6
        assert sum(k ** 3 for k in range(1, n + 1)) == (n*(n+1)//2) ** 2

    # Chapter 6: Pell recurrence, original-print correction and Heron.
    P = pell(15)
    assert P[:10] == [0, 1, 2, 5, 12, 29, 70, 169, 408, 985]
    for n in range(1, 15):
        assert (P[n - 1] + P[n]) ** 2 - 2 * P[n] ** 2 == (-1) ** n
    assert (577 ** 2 - 2 * 408 ** 2) == 1
    assert Fraction(1, 1) + Fraction(1, 3) + Fraction(1, 12) - Fraction(1, 408) == Fraction(577, 408)
    x = Fraction(1, 1)
    values = [x]
    for _ in range(3):
        x = (x + Fraction(2, 1) / x) / 2
        values.append(x)
    assert values == [Fraction(1, 1), Fraction(3, 2),
                      Fraction(17, 12), Fraction(577, 408)]
    x = Fraction(1, 1)
    three = []
    for _ in range(3):
        x = (x + Fraction(3, 1)/x) / 2
        three.append(x)
    assert three == [Fraction(2, 1), Fraction(7, 4), Fraction(97, 56)]
    for n in range(1, 12):
        a = 2 * P[n] * P[n+1]
        b = P[n+1]**2 - P[n]**2
        c = P[n+1]**2 + P[n]**2
        assert a*a + b*b == c*c
        assert abs(a-b) == 1



def verify_hilbert_exercise_graphics() -> None:
    """Verify all five vector curve stages, including no missing or repeated points."""
    data=(ROOT/"figures/ch05-hilbert-levels.tex").read_text(encoding="utf-8")
    paths=re.findall(r"\\draw\[black,line width=[^\]]+\] plot coordinates \{([^}]+)\};",data)
    assert len(paths)==5, f"Expected 5 Hilbert levels, got {len(paths)}"
    for n,line in enumerate(paths,1):
        side=2**n
        coords=[(float(a),float(b)) for a,b in
                re.findall(r"\(([\d.]+),([\d.]+)\)",line)]
        assert len(coords)==side*side,(n,len(coords))
        lattice=[]
        for x,y in coords:
            lx=(x-(n-1)*1.13)*(side-1)
            ly=y*(side-1)
            assert abs(lx-round(lx))<1e-3,(n,x,lx)
            assert abs(ly-round(ly))<1e-3,(n,y,ly)
            lattice.append((round(lx),round(ly)))
        assert len(set(lattice))==side*side
        assert all(0<=x<side and 0<=y<side for x,y in lattice)
        assert all(abs(x-x2)+abs(y-y2)==1
                   for (x,y),(x2,y2) in zip(lattice,lattice[1:]))
    body=(ROOT/"chapters/ch05b.tex").read_text(encoding="utf-8")
    assert r"\input{figures/ch05-hilbert-levels.tex}" in body
    assert "希尔伯特曲线图尚待" not in body


def verify_source() -> None:
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    labels = set()
    refs = set()
    for chapter in range(1, 7):
        name = f"ch{chapter:02d}"
        assert rf"\input{{chapters/{name}.tex}}" in main, name
        if chapter == 5:
            files = [ROOT / "chapters/ch05a.tex", ROOT / "chapters/ch05b.tex"]
            wrapper = (ROOT / "chapters/ch05.tex").read_text(encoding="utf-8")
            assert "ch05a.tex" in wrapper and "ch05b.tex" in wrapper
        else:
            files = [ROOT / f"chapters/{name}.tex"]
        for file in files:
            src = file.read_text(encoding="utf-8")
            labels.update(re.findall(r"\\label\{([^}]+)\}", src))
            refs.update(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", src))
            for inc in re.findall(r"\\input\{([^}]+)\}", src):
                target = ROOT / inc
                assert target.is_file(), f"Missing illustration: {target}"
            begins = re.findall(r"\\begin\{([^}]+)\}", src)
            ends = re.findall(r"\\end\{([^}]+)\}", src)
            assert sorted(begins) == sorted(ends), file
    assert refs <= labels, f"Unresolved references: {sorted(refs - labels)}"
    third = (ROOT / "chapters/ch06.tex").read_text(encoding="utf-8")
    assert r"\frac{99}{70}" in third and r"\frac{239}{169}" in third
    assert "79" in (ROOT / "chapters/ch06.tex").read_text(encoding="utf-8")


if __name__ == "__main__":
    verify_math()
    verify_hilbert_exercise_graphics()
    verify_source()
    print("Steinerberger ch04--06: math, Hilbert illustrations and source structural checks PASS")
