#!/usr/bin/env python3
"""Check the first 17 figures and the numerical examples used in their labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 17
main = (ROOT / "main.tex").read_text(encoding="utf-8")
references = re.findall(r"(?m)^\\ProbFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\ProbFigure.+\}\{([^{}]+)\}$", main)
assert [int(name.split("-")[0]) for name in references] == list(range(1, EXPECTED_COUNT + 1))
assert len(labels) == len(set(labels)) == EXPECTED_COUNT
assert sorted(path.stem for path in (ROOT / "figures").glob("*.tex")) == references
for name in references:
    source = (ROOT / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
    assert source.count(r"\begin{scope}") == source.count(r"\end{scope}"), name
    assert source.count("{") == source.count("}"), name
    assert r"\includegraphics" not in source, name

dice = range(1, 7)
dice_outcomes = list(product(dice, repeat=2))
sum_seven = {(i, j) for i, j in dice_outcomes if i + j == 7}
assert sum_seven == {(i, 7 - i) for i in dice}
assert F(len(sum_seven), len(dice_outcomes)) == F(1, 6)  # 001

# 002: the four membership regions of the Venn diagram.
memberships = list(product((False, True), repeat=2))
assert [a and b for a, b in memberships] == [False, False, False, True]
assert [a or b for a, b in memberships] == [False, True, True, True]

coins = ["".join(word) for word in product("HT", repeat=3)]
assert set(coins) - {word for word in coins if "H" in word} == {"TTT"}
assert F(sum("H" in word for word in coins), len(coins)) == F(7, 8)  # 003
numbers = range(1, 13)
even = {n for n in numbers if n % 2 == 0}
multiples_of_three = {n for n in numbers if n % 3 == 0}
assert even & multiples_of_three == {6, 12}
assert tuple(map(len, (even - multiples_of_three, even & multiples_of_three,
                       multiples_of_three - even))) == (4, 2, 2)
assert F(len(even | multiples_of_three), 12) == F(2, 3)  # 004
draws = list(permutations("ABC", 2))
assert Counter(first for first, _ in draws) == {"A": 2, "B": 2, "C": 2}
assert F(1, len(draws)) == F(1, 6)  # 005
triangle = ((0, 0), (1, 0), (0, 1))
area = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in
               zip(triangle, triangle[1:] + triangle[:1]))) * F(1, 2)
assert area == F(1, 2)  # 006

A = {n for n in dice if n % 2 == 1}
B = {n for n in dice if n >= 4}
assert A & B == {5} and F(len(A & B), len(B)) == F(1, 3)  # 007
urn = "RRRBB"
paths = Counter(urn[i] + urn[j] for i, j in permutations(range(len(urn)), 2))
assert paths == {"RR": 6, "RB": 6, "BR": 6, "BB": 2}
assert F(3, 5) * F(2, 4) == F(paths["RR"], sum(paths.values())) == F(3, 10)  # 008
priors = (F(3, 5), F(2, 5))
likelihoods = (F(1, 5), F(1, 2))
joint = tuple(p * l for p, l in zip(priors, likelihoods))
assert sum(priors) == 1 and joint == (F(3, 25), F(1, 5))
assert sum(joint) == F(8, 25)  # 009
posterior = tuple(p / sum(joint) for p in joint)
assert posterior == (F(3, 8), F(5, 8)) and sum(posterior) == 1  # 010
assert tuple(6 * p for p in (priors[0], posterior[0])) == (F(18, 5), F(9, 4))
cells = list(product(range(10), range(2)))
A = {(i, j) for i, j in cells if i < 6}
B = {(i, j) for i, j in cells if j < 1}
assert F(len(A & B), len(cells)) == F(len(A), len(cells)) * F(len(B), len(cells)) == F(3, 10)  # 011
assert not ({1} & {2}) and F(1, 6) ** 2 == F(1, 36)  # 012

coin_counts = Counter(word.count("H") for word in product("HT", repeat=2))
assert coin_counts == {0: 1, 1: 2, 2: 1}  # 013
assert (1 - F(3, 10), F(3, 10)) == (F(7, 10), F(3, 10))  # 014
binomial = tuple(F(comb(5, k), 32) for k in range(6))
assert binomial == tuple(F(k, 32) for k in (1, 5, 10, 10, 5, 1))
assert sum(binomial) == 1 and [k for k, p in enumerate(binomial) if p == max(binomial)] == [2, 3]  # 015
hypergeom = tuple(F(comb(3, k) * comb(5, 3 - k), comb(8, 3)) for k in range(4))
assert hypergeom == tuple(F(k, 56) for k in (10, 30, 15, 1))
subsets = Counter(sum(i < 3 for i in group) for group in combinations(range(8), 3))
assert tuple(F(subsets[k], sum(subsets.values())) for k in range(4)) == hypergeom  # 016
p = F(1, 3)
geometric = [p * (1 - p) ** (k - 1) for k in range(1, 6)]
assert geometric[:2] == [F(1, 3), F(2, 9)] and 1 - sum(geometric) == F(2, 3) ** 5  # 017
print(f"PASS: {EXPECTED_COUNT} TikZ sources, ordered unique references, and probability checks.")
