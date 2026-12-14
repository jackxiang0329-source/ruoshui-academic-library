"""Exact discrete checks for monotone transport and convex-order stability."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations

samples = list(combinations_with_replacement(range(4), 4))
transport = 0
for xs in samples:
    for ys in samples:
        optimal = Counter(zip(xs, ys))
        for perm in set(permutations(ys)):
            joint = Counter(zip(xs, perm))
            for r in (2, 3, 4):
                cost = sum(abs(x-y)**r for x,y in zip(xs, perm))
                base = sum(abs(x-y)**r for x,y in zip(xs, ys))
                assert cost >= base
                assert (cost == base) == (joint == optimal)
                transport += 2

convex = pairs = 0
for xs in samples:
    for ys in samples:
        if sum(xs) != sum(ys):
            continue
        D = [sum(max(y-t,0) for y in ys)-sum(max(x-t,0) for x in xs) for t in range(4)]
        H = [sum(xs[:i])-sum(ys[:i]) for i in range(5)]
        assert (min(D)>=0) == (min(H)>=0)
        convex += 1
        if min(D)<0:
            continue
        pairs += 1
        variance_gap = F(sum(y*y-x*x for x,y in zip(xs,ys)),4)
        W1 = F(sum(abs(x-y) for x,y in zip(xs,ys)),4)
        W2sq = F(sum((x-y)**2 for x,y in zip(xs,ys)),4)
        cross = F(sum(x*(y-x) for x,y in zip(xs,ys)),4)
        assert cross == F(sum(H[i]*(xs[i]-xs[i-1]) for i in range(1,4)),4)
        assert W1**2 <= W2sq <= variance_gap
        assert variance_gap-W2sq == 2*cross
        assert (W2sq == variance_gap) == (cross == 0)
        convex += 4
for d in (1,2,3,4):
    xs=(d,d,d,d); ys=(0,0,2*d,2*d)
    assert F(sum(abs(x-y) for x,y in zip(xs,ys)),4)**2 == F(sum(y*y-x*x for x,y in zip(xs,ys)),4)
    convex += 1
print(f'Transport: {transport}; convex order: {convex}; ordered pairs: {pairs}; total: {transport+convex}')
