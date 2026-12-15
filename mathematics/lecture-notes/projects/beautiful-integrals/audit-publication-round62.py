"""Exact finite checks for entropy curvature and capped-density stability."""
from fractions import Fraction as F
from itertools import product

entropy=0
for weights in product(range(1,4), repeat=4):
    for r in [F(1,3), F(1,2), F(1), F(2), F(3)]:
        raw=[w*r**i for i,w in enumerate(weights)]
        p=[v/sum(raw) for v in raw]
        m=sum(i*q for i,q in enumerate(p))
        V=sum((i-m)**2*q for i,q in enumerate(p))
        assert 0<m<3 and 0<V<=m*(3-m)
        assert m*(3-m)-V==sum(i*(3-i)*q for i,q in enumerate(p))
        entropy+=2


def integ(l,r,k):
    return (r**(k+1)-l**(k+1))/(k+1)


def norm_gap(cells, heights, bands, M, sign):
    nodes=sorted(set(cells+[v for band in bands for v in band]))
    mass=F(0); gap=F(0)
    for l,r in zip(nodes,nodes[1:]):
        mid=(l+r)/2
        h=next(h for a,b,h in zip(cells,cells[1:],heights) if a<=mid<b)
        ref=M if any(a<=mid<b for a,b in bands) else 0
        mass+=abs(h-ref)*(r-l)
        gap+=sign*(h-ref)*integ(l,r,2)
    return mass,gap


stability=0
for n in (4,6,8):
    cells=[F(i,n) for i in range(n+1)]
    for M in (2,3):
        L=F(1,M)
        for heights in product(range(M+1), repeat=n):
            if sum(heights)!=n: continue
            m=sum(h*integ(a,b,1) for a,b,h in zip(cells,cells[1:],heights))
            assert L/2<=m<=1-L/2
            c=m-L/2; d=c+L
            u=L*(1-L/2-m)/(1-L); v=L-u
            lo,gl=norm_gap(cells,heights,[(c,d)],M,1)
            hi,gh=norm_gap(cells,heights,[(F(0),u),(1-v,F(1))],M,-1)
            assert gl>=L*lo**2/(16*M)
            assert gh>=(1-L)*hi**2/(16*M)
            stability+=3
print(f'Entropy: {entropy}; capped density: {stability}; total: {entropy+stability}')
