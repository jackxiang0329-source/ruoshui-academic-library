#!/usr/bin/env python3
"""Exact finite geometry regression checks for strict QA 4/6 (chapters 13–16).

A valid exact-cover witness is a finite constructive certificate for the
indicated dissections, not a proof of arbitrary shapes or visual equivalence.
"""
from fractions import Fraction as F
from functools import lru_cache

def exact_cover(universe, patterns):
    universe = frozenset(universe)
    opts = {x: [] for x in universe}
    for pat in set(map(frozenset, patterns)):
        if pat <= universe:
            for x in pat:
                opts[x].append(pat)
    @lru_cache(None)
    def search(rem):
        if not rem:
            return ()
        x = min(rem, key=lambda z: sum(p <= rem for p in opts[z]))
        for pat in opts[x]:
            if pat <= rem:
                result = search(rem - pat)
                if result is not None:
                    return (pat,) + result
        return None
    witness = search(universe)
    assert witness is not None
    assert all(len(p) == 3 for p in witness)
    assert len(set().union(*witness)) == len(universe)
    assert sum(len(p) for p in witness) == len(universe)
    return witness

# 13.3: k^2 small L trominoes cover scaled L (2k)^2 minus k^2.
for k in (3, 4, 5):
    N = 2*k
    target = {(r,c) for r in range(N) for c in range(N)
              if not (r >= k and c >= k)}
    choices = []
    for r in range(N-1):
        for c in range(N-1):
            square = {(r,c),(r+1,c),(r,c+1),(r+1,c+1)}
            for missing in square:
                choices.append(square - {missing})
    witness = exact_cover(target, choices)
    assert len(witness) == k*k

# 13.4: triangles in an enlarged three-unit-triangle trapezoid.
# A triangular lattice point (i,j) has physical coordinates
# (i+j/2, sqrt(3)*j/2); each small trapezoid consists of 3 triangles.
def up(i,j):
    return frozenset(((i,j),(i+1,j),(i,j+1)))
def down(i,j):
    return frozenset(((i+1,j),(i,j+1),(i+1,j+1)))
def turn(p):
    i,j = p
    return (-j,i+j)
def mirror(p):
    i,j = p
    return (i+j,-j)

base = (up(0,0), down(0,0), up(1,0))
orientations = set()
for reflected in (False, True):
    for rotations in range(6):
        pieces = []
        for t in base:
            points = [mirror(p) if reflected else p for p in t]
            for _ in range(rotations):
                points = [turn(p) for p in points]
            pieces.append(tuple(sorted(points)))
        min_i = min(i for t in pieces for i,j in t)
        min_j = min(j for t in pieces for i,j in t)
        orientations.add(tuple(sorted(tuple(sorted((i-min_i,j-min_j)
                                    for i,j in t)) for t in pieces)))

for k in (2,3,4,5):
    tris = set()
    for j in range(k):
        for i in range(2*k-j):
            tris.add(tuple(sorted(up(i,j))))
        for i in range(2*k-j-1):
            tris.add(tuple(sorted(down(i,j))))
    candidates = []
    for orientation in orientations:
        for a in range(-3,2*k+3):
            for b in range(-3,k+3):
                pat = frozenset(tuple(sorted((i+a,j+b) for i,j in t))
                                for t in orientation)
                if pat <= tris:
                    candidates.append(pat)
    witness = exact_cover(tris, candidates)
    assert len(tris) == 3*k*k and len(witness) == k*k

# 13.2: "Smart Alec" false square has unequal sides despite equal area.
assert F(12,7)*F(7,4) == 3 and F(7,4)-F(12,7) == F(1,28)

# 15.5: sum of triangular numbers with indices 2^k-1.
T = lambda n: n*(n+1)//2
for n in range(1,35):
    assert sum(T(2**k-1) for k in range(1,n+1)) * 3 == T(2**(n+1)-2)

# 15.4: Fibonacci recurrence for powers of the golden ratio, as pairs
# phi^n = A_n phi + B_n with phi^2 = phi + 1.
a,b = (0,1),(1,0)
for n in range(1,40):
    c = (a[0]+b[0],a[1]+b[1])
    # c corresponds to phi^(n+1), using phi^n+phi^(n-1).
    assert c == (b[0]+b[1],b[0])
    a,b=b,c

# 16.2(b): explicit 4x4 and 5x5 straight tromino certificates.
samples = [
    ["*AAA","BBBE","CCCE","DDDE"],
    ["HDGGG","HDFFF","HD*BE","CCCBE","AAABE"],
]
for board in samples:
    n = len(board)
    assert all(len(row) == n for row in board)
    symbols = {c for row in board for c in row if c != "*"}
    assert sum(row.count("*") for row in board) == 1
    for sym in symbols:
        pts = [(r,c) for r in range(n) for c in range(n)
               if board[r][c] == sym]
        assert len(pts) == 3
        assert (len({r for r,c in pts}) == 1
                and sorted(c for r,c in pts) == list(range(min(c for r,c in pts),min(c for r,c in pts)+3))) \
             or (len({c for r,c in pts}) == 1
                and sorted(r for r,c in pts) == list(range(min(r for r,c in pts),min(r for r,c in pts)+3)))

# Color counts for all proposed exceptional-hole classes.
for n in range(4,35):
    if n % 3 == 0:
        continue
    target_color = 0 if n % 3 == 1 else 1
    target_color_diff = 0
    good = {(r,c) for r in range(n) for c in range(n)
            if (r+c)%3 == target_color and (r-c)%3 == target_color_diff}
    congruence = 0 if n%3 == 1 else 2
    assert good == {(r,c) for r in range(n) for c in range(n)
                    if r%3 == congruence and c%3 == congruence}
    for fn in (lambda r,c:(r+c)%3,lambda r,c:(r-c)%3):
        counts = [sum(fn(r,c)==v for r in range(n) for c in range(n))
                  for v in range(3)]
        assert max(counts)-min(counts) == 1

print("Strict math QA 4/6 OK: 13.3/13.4 exact covers, 13.2 sides,")
print("  15.4/15.5 recurrences and 16.2(b) coloring/base certificates.")
