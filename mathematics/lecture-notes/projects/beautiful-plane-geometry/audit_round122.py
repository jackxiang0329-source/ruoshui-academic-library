"""Exact rational complete-quadrilateral orthocenter regression (not a proof)."""
from fractions import Fraction as F
from itertools import combinations, product


def solve(a,b,c,d,e,f):
    det=a*e-b*d
    assert det
    return (F(c*e-b*f,det),F(a*f-c*d,det))


def intersection(l,m):
    return solve(*l,*m)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def orthocenter(a,b,c):
    u=sub(b,a);v=sub(c,a)
    return solve(*u,dot(u,c),*v,dot(v,b))


def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]

count=0
cases=[0,0,0]
normals=[(1,0),(0,1),(1,1),(1,-1),(1,2),(2,-1),(1,3)]
for ns in combinations(normals,4):
    for cs in product(range(-2,3),repeat=4):
        ls=[(*n,c) for n,c in zip(ns,cs)]
        points={ij:intersection(ls[ij[0]],ls[ij[1]]) for ij in combinations(range(4),2)}
        if len(set(points.values()))!=6:
            continue
        triples=list(combinations(range(4),3))
        hs=[orthocenter(*(points[ij] for ij in combinations(t,2))) for t in triples]
        perpendicular=sum(dot(ns[i],ns[j])==0 for i,j in combinations(range(4),2))
        assert len(set(hs))==4-perpendicular
        count+=1
        cases[perpendicular]+=1
        for i,j in combinations(range(4),2):
            a,b=sorted(set(triples[i])&set(triples[j]))
            assert (hs[i]==hs[j])==(dot(ns[a],ns[b])==0)
            count+=1
        p,q=list(dict.fromkeys(hs))[:2]
        for h in hs:
            assert cross(sub(h,p),sub(q,p))==0
            count+=1
assert all(cases)
print(f'round122: {count} exact assertions; perpendicular-pair cases={cases}')
