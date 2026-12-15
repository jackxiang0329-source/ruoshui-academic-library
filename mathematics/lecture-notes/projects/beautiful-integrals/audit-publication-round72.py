"""Exact finite-node Stieltjes indistinguishability checks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod

checks = 0
nodes = [F(0), F(1,16), F(1,3), F(1), F(4), F(100)]
for n in range(1, 7):
    x = [F(j,n+1) for j in range(n+2)]
    for t in combinations_with_replacement(nodes,n):
        w = [prod(1+s*y for s in t)/prod(y-z for z in x if z!=y) for y in x]
        assert sum(w)==0
        assert all(v*(-1)**(n+1-j)>0 for j,v in enumerate(w))
        b = sum(v for v in w if v>0)
        p = [max(v,0)/b for v in w]
        q = [max(-v,0)/b for v in w]
        assert sum(p)==sum(q)==1
        assert all(a*c==0 for a,c in zip(p,q))
        checks += 4
        for s in t:
            assert sum(a/(1+s*y) for a,y in zip(p,x))==sum(a/(1+s*y) for a,y in zip(q,x))
            checks += 1
        d = F(0)
        w1 = F(0)
        for a,c in zip(p[:-1],q[:-1]):
            d += a-c
            w1 += abs(d)/(n+1)
        assert w1>=F(1,n+1)
        checks += 1
print(f'Finite-node Stieltjes: {checks} exact assertions passed')
