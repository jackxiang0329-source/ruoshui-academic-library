#!/usr/bin/env python3
"""Finite mathematical checks for Slinko chapter 8, source and translation.

- Kraft and prefix words, including the nine-length construction.
- Huffman merge-cost equals a *separate* full-binary-tree exhaustive optimum.
- Fitingof rank/unrank and exact fixed-field-prefix encoding on small alphabets.
- Chapter 8 strict-inequality endpoint and non-lossless zero-padding examples.

This does not replace proof of general n, a TeX build, or visual PDF inspection.
Python standard library only, so suitable for a cold CI checkout.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from merged_tex import from_chapters
import heapq

BOOK = Path(__file__).resolve().parents[1]


def is_prefix(words: tuple[str, ...]) -> bool:
    return all(not (a.startswith(b) or b.startswith(a))
               for a, b in combinations(words, 2))


@lru_cache(maxsize=None)
def full_depth_profiles(n: int) -> frozenset[tuple[int, ...]]:
    """Every unordered leaf-depth multiset of full binary trees on n leaves."""
    assert n >= 1
    if n == 1:
        return frozenset({(0,)})
    all_profiles = set()
    for k in range(1, n):
        for left in full_depth_profiles(k):
            for right in full_depth_profiles(n-k):
                all_profiles.add(tuple(sorted(d + 1 for d in left + right)))
    return frozenset(all_profiles)


def huffman_merge_cost(weights: tuple[int, ...]) -> int:
    heap = list(weights)
    heapq.heapify(heap)
    result = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        result += a + b
        heapq.heappush(heap, a + b)
    return result


def exhaustive_tree_optimum(weights: tuple[int, ...]) -> int:
    """Independent exhaustive full-tree optimum with optimal leaf labeling."""
    descending = sorted(weights, reverse=True)
    return min(sum(w * depth for w, depth in
                   zip(descending, profile))
               for profile in full_depth_profiles(len(weights)))


def lex_rank(bits: str) -> int:
    n = len(bits)
    positions = [i + 1 for i, symbol in enumerate(bits) if symbol == "1"]
    d = len(positions)
    return sum(comb(n - pos, d - i) for i, pos in enumerate(positions))


def lex_unrank(n: int, d: int, ordinal: int) -> str:
    """Greedy combinatorial number system inverse of formula (8.14)."""
    assert 0 <= d <= n and 0 <= ordinal < comb(n, d)
    if d == 0:
        return "0" * n
    result = ["0"] * n
    upper = n
    for degree in range(d, 0, -1):
        eligible = [j for j in range(upper)
                    if comb(j, degree) <= ordinal]
        assert eligible
        j = max(eligible)
        result[n - j - 1] = "1"
        ordinal -= comb(j, degree)
        upper = j
    assert ordinal == 0
    assert result.count("1") == d
    return "".join(result)


def bit_width(count: int) -> int:
    """Minimum fixed width to label count possibilities (allow width zero)."""
    assert count >= 1
    return (count - 1).bit_length()


def fitingof_encode(bits: str) -> str:
    n, d = len(bits), bits.count("1")
    return (format(d, f"0{bit_width(n+1)}b")
            + format(lex_rank(bits), f"0{bit_width(comb(n,d))}b")
            if bit_width(comb(n,d)) else format(d, f"0{bit_width(n+1)}b"))


def fitingof_decode(n: int, encoded: str) -> str:
    width = bit_width(n + 1)
    assert len(encoded) >= width
    d = int(encoded[:width], 2)
    assert 0 <= d <= n
    suffix_width = bit_width(comb(n, d))
    assert len(encoded) == width + suffix_width
    ordinal = int(encoded[width:], 2) if suffix_width else 0
    return lex_unrank(n, d, ordinal)


def check_math() -> None:
    # Exact Kraft sums (not floating-point roundoff).
    codes = ("11", "100", "101", "011", "010",
             "001", "0001", "00001", "00000")
    assert len(codes) == 9
    assert is_prefix(codes)
    assert sorted(map(len, codes)) == [2,3,3,3,3,3,4,5,5]
    assert sum((Fraction(1, 2**len(c)) for c in codes),
               Fraction(0)) == Fraction(1)

    # Check independent full-binary-tree enumeration against Huffman.
    tested = 0
    for n in range(2, 7):
        for weights in product(range(1, 5), repeat=n):
            assert huffman_merge_cost(weights) == \
                exhaustive_tree_optimum(weights), weights
            tested += 1
    example = (40, 25, 12, 10, 8, 5)
    assert huffman_merge_cost(example) == \
        exhaustive_tree_optimum(example) == 230
    assert huffman_merge_cost((26,24,14,13,12,11)) == 250
    # Zero-probability leaves can be removed: full optimal tree still exists.
    assert huffman_merge_cost((0,0,1,9)) == \
        exhaustive_tree_optimum((0,0,1,9)) == 11

    # Correct endpoint: d=0 and d=1 yield equality, not strict "<".
    for n in range(1, 18):
        for d in range(n + 1):
            assert comb(n, d) <= n**d
            if d <= 1:
                assert comb(n, d) == n**d
            else:
                assert comb(n, d) < n**d

    # A padded file's block sequence cannot determine the original length.
    pad_zero = lambda w, n: w + "0" * (-len(w) % n)
    assert pad_zero("0", 4) == pad_zero("00", 4) == "0000"

    # Exhaustive lexicographic indexing and codeword round-trip, n<=7.
    checked = 0
    for n in range(1, 8):
        all_codewords = []
        for d in range(n + 1):
            words = ["".join(t) for t in product("01", repeat=n)
                     if t.count("1") == d]
            assert len(words) == comb(n, d)
            for ordinal, bits in enumerate(words):
                assert lex_rank(bits) == ordinal
                assert lex_unrank(n, d, ordinal) == bits
                encoded = fitingof_encode(bits)
                assert len(encoded) == bit_width(n+1) + bit_width(comb(n,d))
                assert fitingof_decode(n, encoded) == bits
                all_codewords.append(encoded)
                checked += 1
        assert len(set(all_codewords)) == 2**n
        assert is_prefix(tuple(all_codewords))
    assert checked == sum(2**n for n in range(1, 8)) == 254
    assert fitingof_encode("0000000100000101000100000000000") \
        == "00100010010110110011"

    print(f"Chapter 8 mathematics QA: PASS; {tested} Huffman cases "
          f"checked against independent full-tree optima; {checked} "
          "Fitingof encodings round-tripped; Kraft/padding endpoints checked.")


def check_sources() -> None:
    def read(ch: str) -> str:
        return from_chapters(BOOK, ch)

    a = read("ch8_2_2.tex")
    assert r"\le d\log_2n" in a
    assert r"\binom n1=n" in a
    assert "信息量很小" in a
    b = read("ch8_2_1.tex")
    assert "无损恢复原消息" in b
    assert r"\texttt{0000}" in b
    c = read("ch8_1_3.tex")
    assert r"\operatorname{AB}(T)" in c
    assert r"\operatorname{AB}(T')+p_x+p_y" in c
    assert "合并最小的两个概率" in c
    for src in (a, b, c):
        assert "旧译稿" not in src and "待修订" not in src


if __name__ == "__main__":
    check_math()
    check_sources()
