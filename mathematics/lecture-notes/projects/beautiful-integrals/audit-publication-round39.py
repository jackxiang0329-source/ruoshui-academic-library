"""Exact discrete energy-distance and Wasserstein comparisons."""
from fractions import Fraction as F
from itertools import product
from math import comb

xs = (0, 1, 3, 5)
weights = [tuple(F(x, 4) for x in a) for a in product(range(5), repeat=4) if sum(a) == 4]
def absolute_difference(p, q, nodes):
    return sum(a*b*abs(x-y) for x,a in zip(nodes,p) for y,b in zip(nodes,q))
count = 0
for p,q in product(weights, repeat=2):
    diff = [sum(p[:j+1])-sum(q[:j+1]) for j in range(3)]
    w = sum((xs[j+1]-xs[j])*abs(d) for j,d in enumerate(diff))
    e = 2*sum((xs[j+1]-xs[j])*d*d for j,d in enumerate(diff))
    assert e == 2*absolute_difference(p,q,xs)-absolute_difference(p,p,xs)-absolute_difference(q,q,xs)
    assert F(2,5)*w*w <= e <= 2*w
    assert (e == F(2,5)*w*w) == (len(set(map(abs,diff))) == 1)
    assert (e == 2*w) == all(abs(d) in (0,1) for d in diff)
    count += 4
binomial = 0
for n in range(51):
    m = n+1
    p = [F(comb(m,j),2**n) if j%2 == 0 else F(0) for j in range(m+1)]
    q = [F(comb(m,j),2**n) if j%2 == 1 else F(0) for j in range(m+1)]
    nodes = [F(j,m) for j in range(m+1)]
    e = 2*absolute_difference(p,q,nodes)-absolute_difference(p,p,nodes)-absolute_difference(q,q,nodes)
    assert e == F(2*comb(2*n,n),m*4**n)
    assert sum(abs(sum(p[:j+1])-sum(q[:j+1])) for j in range(m))/m == F(1,m)
    binomial += 2
print(f'I516 exact assertions: {count}; I1000 exact assertions: {binomial}')
