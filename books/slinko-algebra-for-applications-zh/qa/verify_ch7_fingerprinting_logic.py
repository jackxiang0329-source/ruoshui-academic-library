#!/usr/bin/env python3
"""Independent finite-alphabet QA for Slinko, section 7.3 fingerprinting.

Checks coordinate envelopes, FP/IPP logic, the source's 15-row printed
example, and an explicit 2-IPP counterexample using disjoint coalitions.
All calculations use raw tuples and Python's itertools, not GAP.

These are finite mathematical regressions, not PDF visual proof or
a certification of every theorem in the book.
"""
from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
from merged_tex import from_chapters

Word = tuple[int, ...]
Code = tuple[Word, ...]
BOOK = Path(__file__).resolve().parents[1]

PRINTED: Code = (
    (1, 1, 1, 1, 1),
    (1, 2, 2, 2, 2),
    (1, 3, 3, 3, 3),
    (1, 4, 4, 4, 4),
    (2, 1, 2, 3, 4),
    (2, 2, 1, 4, 3),
    (2, 3, 1, 4, 2),
    (2, 4, 3, 2, 1),
    (3, 1, 4, 2, 3),
    (3, 2, 3, 1, 4),
    (3, 3, 2, 4, 1),
    (3, 4, 1, 3, 2),
    (3, 4, 1, 3, 2),
    (4, 2, 4, 3, 1),
    (4, 4, 2, 1, 3),
)


def envelope(parents: Code) -> set[Word]:
    if not parents:
        return set()
    n = len(parents[0])
    assert all(len(x) == n for x in parents)
    return set(product(*(set(x[i] for x in parents) for i in range(n))))


def ham(a: Word, b: Word) -> int:
    return sum(x != y for x, y in zip(a, b))


def is_fp(code: Code, w: int) -> bool:
    for t in range(1, min(len(code), w) + 1):
        for parents in combinations(code, t):
            outsiders = set(code) - set(parents)
            if outsiders & envelope(parents):
                return False
    return True


def is_ipp_as_printed(code: Code, w: int) -> bool:
    eligible = set()
    for parents in combinations(code, w):
        eligible.update(envelope(parents))
    families = []
    for t in range(1, min(len(code), w) + 1):
        for parents in combinations(code, t):
            families.append((set(parents), envelope(parents)))
    for y in eligible:
        compatible = [members for members, produced in families if y in produced]
        assert compatible, y
        if not set.intersection(*compatible):
            return False
    return True


def check_source_table() -> None:
    source = from_chapters(BOOK, "ch7_3_3.tex")
    # Every original row survives in the LaTeX table, including the duplicate.
    for k, word in enumerate(PRINTED, start=1):
        label = rf"\mathbf c_{{{k}}}" if k >= 10 else rf"\mathbf c_{k}"
        word_tex = r"\,".join(map(str, word))
        needle = f"{label}=({word_tex})"
        assert needle in source, f"Original row c_{k} differs: {needle}"
    assert r"\mathbf u=(2,1,1,4,3)" in source
    assert r"\operatorname{desc}(\{\mathbf c_1,\mathbf c_6\})" in source
    assert r"\operatorname{desc}(\{\mathbf c_7,\mathbf c_9\})" in source
    assert r"\{\mathbf c_1,\mathbf c_6\}" in source
    assert r"\{\mathbf c_7,\mathbf c_9\}" in source
    assert "仅有十四个不同码字" in source
    assert "最小距离为 $2$" in source
    assert "旧译稿" not in source


def check_intro_examples() -> None:
    # Example 7.3.3: s cannot be produced by two of the six users.
    six: Code = ((0, 1, 2, 3), (1, 2, 3, 0),
                 (2, 3, 0, 1), (3, 0, 1, 2),
                 (0, 0, 0, 0), (1, 1, 1, 1))
    s = (0, 2, 1, 1)
    assert s in envelope((six[1], six[4], six[5]))
    assert all(s not in envelope(pair) for pair in combinations(six, 2))
    assert is_fp(six, 3), "Example 7.3.5 incorrectly claimed 3-FP"

    # The 6-word book exercise has minimum distance four and is 2-FP.
    exercise: Code = ((1, 1, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2),
                      (3, 3, 3, 3, 3, 3), (1, 2, 3, 1, 2, 3),
                      (2, 3, 1, 2, 3, 1), (3, 1, 2, 3, 1, 2))
    dmin = min(ham(a, b) for a, b in combinations(exercise, 2))
    assert dmin == 4, dmin
    assert is_fp(exercise, 2)
    assert not is_ipp_as_printed(six, 2)  # FP need not imply IPP.


def check_false_ipp_example() -> None:
    assert len(PRINTED) == 15
    assert PRINTED[11] == PRINTED[12], "source duplicate c12=c13 changed"
    code = tuple(dict.fromkeys(PRINTED))
    assert len(code) == 14
    assert min(ham(a, b) for a, b in combinations(code, 2)) == 2
    assert ham(PRINTED[5], PRINTED[6]) == 2

    # Directly falsifies author's 2-IPP claim, independently of distance bound.
    u: Word = (2, 1, 1, 4, 3)
    x = (PRINTED[0], PRINTED[5])  # c1, c6
    y = (PRINTED[6], PRINTED[8])  # c7, c9
    assert set(x).isdisjoint(y)
    assert u in envelope(x), "c1,c6 cannot produce u"
    assert u in envelope(y), "c7,c9 cannot produce u"
    assert not is_ipp_as_printed(code, 2)

    # FP is weaker than IPP: the flawed published code is still 2-FP.
    assert is_fp(code, 2)


def main() -> None:
    check_source_table()
    check_intro_examples()
    check_false_ipp_example()
    print("Slinko fingerprinting QA PASS: examples 7.3.3/7.3.5 checked; "
          "exercise's distance and 2-FP checked; printed example 7.3.6 "
          "has 14 distinct words, distance 2, and disjoint 2-parent "
          "coalitions producing u=(2,1,1,4,3), so it is NOT 2-IPP.")


if __name__ == "__main__":
    main()
