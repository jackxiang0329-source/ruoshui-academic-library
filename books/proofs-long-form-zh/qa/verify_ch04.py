#!/usr/bin/env python3
"""Chapter 4 reproducible math spot-check, not a formal proof or PDF visual review."""
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import re

BOOK = Path(__file__).resolve().parent.parent
SOURCES = [BOOK / "chapters" / f"ch04-{suffix}.tex"
           for suffix in ("1", "2", "3", "4", "tips", "exercises")]

def fermat_number(n):
    return 2 ** (2 ** n) + 1

def verify_mantel_small():
    for n in (2, 3):
        vertices = 2 * n
        all_edges = list(combinations(range(vertices), 2))
        triangles = [frozenset(combinations(t, 2))
                     for t in combinations(range(vertices), 3)]
        tested = 0
        for chosen in combinations(all_edges, n*n + 1):
            edge_set = set(chosen)
            assert any(tri <= edge_set for tri in triangles), (n, chosen)
            tested += 1
        print(f"Mantel n={n}: checked {tested} simple graphs")

def verify():
    for path in SOURCES:
        assert path.is_file(), path
    text = "\n".join(path.read_text(encoding="utf-8") for path in SOURCES)
    assert len(re.findall(r"\\begin\{qexercise\}", text)) == 31
    results = re.findall(
        r"\\begin\{(?:principle|note|proposition|theorem|lemma|fakeprop)\}",
        text)
    assert len(results) == 16, len(results)
    assert len(re.findall(r"\\begin\{fakeprop\}", text)) == 2

    for n in range(1, 17):
        assert sum(range(1, n+1)) == n*(n+1)//2
        assert sum(range(1, n+1))+sum(range(1, n+2)) == (n+1)**2
        odd_product = 1
        for i in range(1, 2*n, 2):
            odd_product *= i
        assert odd_product == factorial(2*n)//(2**n*factorial(n))
    for n in range(0, 11):
        assert sum(comb(n, k) for k in range(n+1)) == 2**n
        assert sum(2**i for i in range(n+1)) == 2**(n+1)-1

    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        for a in range(-100, 101):
            assert pow(a, p, p) == a % p

    for n in range(0, 5):
        product_f = 1
        for j in range(n+1):
            product_f *= fermat_number(j)
        assert product_f == fermat_number(n+1)-2
    assert fermat_number(1) != fermat_number(2) - 2
    print("Original Exercise 4.8 index error independently detected")

    for n in range(1, 9):
        harmonic = sum(1/i for i in range(1, 2**n + 1))
        assert harmonic + 1e-12 >= 1 + n/2

    verify_mantel_small()
    print("Chapter 4: 31 exercises, 16 numbered results; arithmetic checks passed")

if __name__ == "__main__":
    verify()
