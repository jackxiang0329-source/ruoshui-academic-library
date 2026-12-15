"""Exact checks: CRPS averages sharing the same forecast ensemble."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

samples = list(combinations_with_replacement(range(3), 3))
def avg(values):
    values = list(values)
    return sum(values, F(0))/len(values)
def var(values):
    values = list(values)
    return avg(v*v for v in values)-avg(values)**2
checks = 0
for xs, ys in product(samples, repeat=2):
    C = [F(sum(x<=t for x in xs),3) for t in range(2)]
    G = [F(sum(y<=t for y in ys),3) for t in range(2)]
    K = [[min(a,b)-a*b for b in C] for a in C]
    L = [[min(a,b)-a*b for b in G] for a in G]
    R = sum(k*k for row in K for k in row)
    A = sum(K[i][j]*(C[i]-G[i])*(C[j]-G[j]) for i,j in product(range(2),repeat=2))
    B = sum(K[i][j]*L[i][j] for i,j in product(range(2),repeat=2))
    h = lambda x,z,y: F(abs(x-y)+abs(z-y)-abs(x-z),2)
    T = var(avg(h(x,z,y) for x,z in product(xs,repeat=2)) for y in ys)
    assert A>=0 and B>=0
    checks += 1
    if xs==ys:
        assert A==0 and B==R
        checks += 1
    for n in (2,3,4):
        rows = [[sum(h(x,z,y) for i,x in enumerate(s) for z in s[i+1:])/comb(n,2) for y in ys] for s in product(xs,repeat=n)]
        shared = var(avg(row) for row in rows)
        conditional = avg(var(row) for row in rows)
        assert shared == 4*A/n+2*R/(n*(n-1))
        assert conditional == T+4*B/n
        checks += 2
        for m in (1,2,3):
            vals = [avg(row[j] for j in idx) for row in rows for idx in product(range(3),repeat=m)]
            assert var(vals)==shared+conditional/m
            checks += 1
print(f'Shared-ensemble CRPS: {checks} exact assertions passed')
