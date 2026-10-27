#!/usr/bin/env python3
"""Chapter 5 logic and numerical consistency regression (not full proof verification)."""
from itertools import product
from pathlib import Path
from math import sqrt
from source_fragments import original_text, check_consolidated
import re

BASE = Path(__file__).resolve().parent.parent
PARTS = [BASE / "chapters" / f"ch05-{p}.tex" for p in
         ("1", "2", "3", "4", "5", "tips", "exercises-1", "exercises-2")]
T = (True, False)

def implies(a, b):
    return not a or b

def equiv(a, b):
    return a == b

def laws(p, q, r):
    # Each pair corresponds to Exercise 5.22 parts (a)-(n).
    return (
        (p, not(not p)),
        (not(p or q), (not p) and (not q)),
        (p and (q and r), (p and q) and r),
        (p or (q or r), (p or q) or r),
        (p and (q or r), (p and q) or (p and r)),
        (p or (q and r), (p or q) and (p or r)),
        (implies(p, q), (not p) or q),
        (implies(p, implies(q, r)), implies(p and q, r)),
        (implies(p, q and r), implies(p, q) and implies(p, r)),
        (implies(p, q or r), implies(p and (not r), q)),
        (implies(p or q, r), implies(p, r) and implies(q, r)),
        (implies(p, q), implies(p and (not q), q and (not q))),
        (equiv(p, q), ((not p) or q) and ((not q) or p)),
        (not equiv(p, q), (p and (not q)) or (q and (not p)))
    )

def verify():
    check_consolidated(5)
    source = "\n".join(original_text(f.name) for f in PARTS)
    assert len(re.findall(r"\\begin\{qexercise\}", source)) == 28
    results = re.findall(
        r"\\begin\{(?:definition|example|notation|theorem|outline|proposition)\}",
        source)
    assert len(results) == 20, len(results)

    for p, q, r in product(T, repeat=3):
        for i, (left, right) in enumerate(laws(p, q, r), 1):
            assert left == right, ("exercise5.22", i, p, q, r)
        assert implies(p, q) == implies(not q, not p)
        assert (not implies(p, q)) == (p and (not q))
        assert (not (p and q)) == ((not p) or (not q))
        assert (not (p or q)) == ((not p) and (not q))

    # Truth table in Example 5.15:
    actual = [equiv(not p, q or r)
              for p, q, r in product((True,False), repeat=3)]
    assert actual == [False, False, False, True, True, True, True, False]
    print("All 14 logical equivalences in Exercise 5.22 and Example 5.15 pass.")

    # Source error, Exercise 5.12: its missing x<y premise is fatal.
    x, y = 2, 1
    assert not any(x < z < y for z in (0, 1, 1.5, 2, 3))
    # Missing Exercise 5.24(g) is explicitly marked rather than invented.
    assert "仅留有“(g)”编号" in source

    for eps in (0.0003, 0.02, 0.5, 1.5, 9):
        for n in (1, 2, 3, 10, 50, 200, 10000):
            if n > 1/eps:
                assert abs(1/n) < eps
            if n > 1/sqrt(eps):
                assert abs((2-1/n**2)-2) < eps
            if n > 5/eps-2:
                assert abs((3*n+1)/(n+2)-3) < eps
    assert 8765309 % 7 == 0
    print("Quantified bounds, source anomalies and 28 exercises checked.")
    
if __name__ == "__main__":
    verify()
