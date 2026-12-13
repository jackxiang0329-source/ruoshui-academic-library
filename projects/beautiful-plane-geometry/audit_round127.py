"""Exact finite tests for degenerate mixed area and diameter; not a proof."""
from fractions import Fraction as F
from itertools import product, combinations

count = 0
def check(ok):
    global count
    assert ok, count
    count += 1

def cross(o,a,b):
    return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])

def hull(points):
    p = sorted(set(points))
    if len(p)<=1: return p
    def half(seq):
        h=[]
        for x in seq:
            while len(h)>=2 and cross(h[-2],h[-1],x)<=0: h.pop()
            h.append(x)
        return h
    return half(p)[:-1]+half(reversed(p))[:-1]

def area2(p):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1])))

def mink(p,q,t):
    return hull([(a+t*c,b+t*d) for a,b in p for c,d in q])

polys = [hull([(0,0),(a,0),(b,c)]) for a,b,c in product(range(1,4),range(-2,3),range(1,4))]
segments = [[(0,0),(x,y)] for x,y in product(range(-3,4),repeat=2) if (x,y)!=(0,0)]
for p,q in product(polys,segments):
    x,y=q[1]
    vals=[x*b-y*a for a,b in p]
    width=max(vals)-min(vals)
    for t in [F(0),F(1,3),F(1),F(2),F(5,2)]:
        check(area2(mink(p,q,t))==area2(p)+2*t*width)
        check(area2(mink(q,p,t))==t*t*area2(p)+2*t*width)
for p,q in product(segments,repeat=2):
    x,y=p[1]; u,v=q[1]
    for t in [F(0),F(1,2),F(2)]:
        check(area2(mink(p,q,t))==2*t*abs(x*v-y*u))
for p in polys+segments:
    q=[(2,-3)]
    for t in [F(0),F(1,2),F(2)]:
        check(area2(mink(p,q,t))==area2(p))
        check(area2(mink(q,p,t))==t*t*area2(p))
for p in segments:
    d2=max(sum((a-b)**2 for a,b in zip(x,y)) for x,y in combinations(p,2))
    check(d2>0 and area2(p)==area2(mink(p,[(-x,-y) for x,y in p],1))==0)
print(f'round127: {count} exact assertions passed')
