"""Exact checks of unconditional CRPS variance with independent observations."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

samples = list(combinations_with_replacement(range(3), 3))
checks = 0
for xs, ys in product(samples, repeat=2):
    C = [F(sum(x<=t for x in xs),3) for t in range(2)]
    G = [F(sum(y<=t for y in ys),3) for t in range(2)]
    K = [[min(a,b)-a*b for b in C] for a in C]
    L = [[min(a,b)-a*b for b in G] for a in G]
    vr = sum(k*k for row in K for k in row)
    vg = sum(K[i][j]*(L[i][j]+(C[i]-G[i])*(C[j]-G[j]))
             for i,j in product(range(2),repeat=2))
    h = lambda x,z,y: F(abs(x-y)+abs(z-y)-abs(x-z),2)
    theta = lambda y: sum(h(x,z,y) for x,z in product(xs,repeat=2))/9
    mean = sum(map(theta,ys))/3
    vt = sum((theta(y)-mean)**2 for y in ys)/3
    vgs = []
    for y in ys:
        g = [sum(h(x,z,y) for z in xs)/3-theta(y) for x in xs]
        vgs.append(sum(v*v for v in g)/3)
    assert vg == sum(vgs)/3
    checks += 1
    if xs == ys:
        assert vg == vr
        checks += 1
    for n in (2,3,4):
        vals = [sum(h(x,z,y) for i,x in enumerate(s) for z in s[i+1:])/comb(n,2)
                for y in ys for s in product(xs,repeat=n)]
        assert sum(vals)/len(vals) == mean
        assert sum((v-mean)**2 for v in vals)/len(vals) == vt+4*vg/n+2*vr/(n*(n-1))
        checks += 2
# Uniform model: integrate theta(y)=y^2-y+1/3 and V_g exactly.
c = [F(1,3), F(-1), F(1)]
mean = sum(v/(i+1) for i,v in enumerate(c))
vt = sum(v*w/(i+j+1) for i,v in enumerate(c) for j,w in enumerate(c))-mean**2
vg = F(1,45)-(F(1,3)-F(1,2)+F(1,5))/3
assert mean == F(1,6) and vt == F(1,180)
assert vg == F(1,90)
checks += 2
print(f'Unconditional CRPS: {checks} exact assertions passed')
