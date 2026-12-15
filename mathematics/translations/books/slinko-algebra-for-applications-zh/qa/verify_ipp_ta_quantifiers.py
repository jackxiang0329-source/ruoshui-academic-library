#!/usr/bin/env python3
"""Independent finite-code regressions for Sect. 7.3.3, TA/IPP quantifiers.

The textbook's stated TA definition checks coalitions of EXACTLY w parents;
the IPP definition checks coalitions of AT MOST w parents. An inference from
the first to the second requires a cardinality argument. Brute-force tiny
examples deliberately test both the counterexample and the strict-distance
sufficient condition. No external packages or GAP are required.

These finite tests cannot certify arbitrary coding-theory theorems or the
fidelity of an English source edition.
"""
from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
from merged_tex import from_chapters

Word = tuple[int, ...]
Code = tuple[Word, ...]


def desc(parents: Code) -> set[Word]:
    """Coordinate-wise descendant envelope of nonempty parent coalition."""
    assert parents
    n = len(parents[0])
    assert all(len(p) == n for p in parents)
    return set(product(*(set(p[i] for p in parents) for i in range(n))))


def dist(x: Word, y: Word) -> int:
    return sum(a != b for a, b in zip(x, y))


def ta_exact(code: Code, w: int) -> bool:
    """Use EXACTLY w parent words, matching the Chinese draft definition."""
    for parents in combinations(code, w):
        outsiders = set(code) - set(parents)
        for y in desc(parents):
            if not any(all(dist(y, x) < dist(y, z) for z in outsiders)
                       for x in parents):
                return False
    return True


def ipp_at_most(code: Code, w: int) -> bool:
    """Exact published definition: only y in desc_w(C) are tested.

    When |C| < w, desc_w(C) is empty and this property is vacuous.
    Families of possible parents still include all sizes 1,...,w.
    """
    relevant: set[Word] = set()
    for parents in combinations(code, w):
        relevant.update(desc(parents))
    groups = []
    for t in range(1, min(w, len(code)) + 1):
        for parents in combinations(code, t):
            groups.append((set(parents), desc(parents)))
    for y in relevant:
        families = [parents for parents, ys in groups if y in ys]
        assert families
        if not set.intersection(*families):
            return False
    return True


def fp_at_most(code: Code, w: int) -> bool:
    """A coalition cannot generate a valid outsider's complete codeword."""
    for t in range(1, min(w, len(code)) + 1):
        for parents in combinations(code, t):
            envelope = desc(parents)
            if any(z in envelope for z in code if z not in parents):
                return False
    return True


def main() -> None:
    # A mathematical counterexample to the unqualified statement.
    code: Code = ((0, 0), (0, 1), (1, 0))
    assert len(code) == 3
    assert ta_exact(code, 3), "w-TA is vacuous here: C minus X is empty"
    assert (0, 0) in desc((code[0],))
    assert (0, 0) in desc((code[1], code[2]))
    assert not ipp_at_most(code, 3), "disjoint parents yield the same word"

    # The source's Proposition 7.3.1 needs w <= |C|: otherwise desc_w
    # contains no words, so IPP holds vacuously while FP may fail.
    assert ipp_at_most(code, 4), "IPP is vacuous when w > number of codewords"
    assert not fp_at_most(code, 4), "coalition (01,10) can frame 00"

    # A strictly separated q-ary code does have w-IPP. Exhaustively inspect
    # every q=3, n=2, |C|=2 or 3 example that meets the w=2 bound.
    q, n, w = 3, 2, 2
    universe = tuple(product(range(q), repeat=n))
    examined = 0
    for m in (2, 3):
        for candidate in combinations(universe, m):
            minimum = min(dist(x, y) for x, y in combinations(candidate, 2))
            if minimum * w * w <= n * (w * w - 1):
                continue
            examined += 1
            assert ta_exact(candidate, w), candidate
            assert ipp_at_most(candidate, w), candidate
    assert examined == 24, f"unexpected enumeration size: {examined}"

    # The book's Reed--Solomon exercise is dimension 4, length 16, q=17.
    assert 17**4 == 83521
    assert 16 - 4 + 1 == 13
    assert 13 * 2**2 > 16 * (2**2 - 1)

    # Prevent the corrected quantifier argument from being silently dropped.
    book = Path(__file__).resolve().parents[1]
    src = from_chapters(book, "ch7_3_3.tex")
    assert r"\statement{命题 7.3.1} 设 $1\le w\le |C|$" in src
    assert r"\operatorname{desc}_w(C)" in src
    assert r"\statement{定理 7.3.2}" in src
    assert r"若 $|C|>w$" in src
    assert r"\mathbf z\notin X'" in src
    assert r"\operatorname{desc}(X')" in src
    assert r"1\le t=|X|\le w" in src
    assert r"\frac{tn}{w^2}\le\frac nw" in src
    assert r"不是 $3$-IPP 码" in src
    assert "旧译稿" not in src and "待修订" not in src

    print("Slinko 7.3.3 TA/IPP quantifier QA: PASS; "
          "TA/IPP and IPP/FP counterexamples confirmed; 24 strict-distance codes examined; "
          "Reed--Solomon parameters verified.")


if __name__ == "__main__":
    main()
