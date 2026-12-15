"""Finite exact regression for 135, 153 and 154; not a general proof."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

count = 0
def check(ok):
    global count
    assert ok, count
    count += 1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a): return dot(a,a)

# Unit-circle rational triples, with all three vertex directions tested.
pts = [(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-5,6)]+[(F(-1),F(0))]
for a,b,c in permutations(pts,3):
    if norm(add(b,c)) == 0: continue
    u = scale(1/norm(add(b,c)),add(b,c))
    n = scale(F(1,2),add(add(a,b),c))
    check((u==a)==(n==a))
    check(norm(u)==norm(sub(u,b))==norm(sub(u,c)))
    if n!=a:
        check(cross(mul(sub(u,a),sub(n,a)),mul(sub(b,a),sub(c,a)))==0)

# Voronoi inequalities: single-site, collinear, and noncollinear sets.
grid = list(product(range(-4,5),repeat=2))
for sites in [[(0,0)], [(-2,0),(0,0),(2,0)], [(0,0),(2,1),(-1,3),(1,-2)]]:
    for x in grid:
        ds = [norm(sub(x,p)) for p in sites]
        members = []
        for i,p in enumerate(sites):
            inside = all(2*dot(sub(q,p),x)<=norm(q)-norm(p) for q in sites)
            check(inside==(ds[i]==min(ds)))
            if inside: members.append(i)
        check(bool(members))

# Circle power equals vertical separation from the lifted plane.
small = list(product(range(-2,3),repeat=2))
for a,b,c in combinations(small,3):
    v,w = sub(b,a),sub(c,a)
    det = cross(v,w)
    if not det: continue
    d,e = norm(b)-norm(a),norm(c)-norm(a)
    o = (F(d*w[1]-e*v[1],2*det),F(v[0]*e-w[0]*d,2*det))
    r2 = norm(sub(a,o))
    z0 = norm(a)-2*dot(o,a)
    for p in small:
        check(norm(p)-2*dot(o,p)-z0==norm(sub(p,o))-r2)
print(f'round126: {count} exact assertions passed')
