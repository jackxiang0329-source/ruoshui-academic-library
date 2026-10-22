#!/usr/bin/env python3
"""Exact regression for Chapters 17–20, supplementing written mathematics."""
from fractions import Fraction as F
from itertools import product
from math import isclose, sqrt, pi

def normalize(cells):
    variants=[]
    for sx,sy,swap in product((-1,1),(-1,1),(False,True)):
        pts=[(sx*(y if swap else x),sy*(x if swap else y)) for x,y in cells]
        mnx=min(p[0] for p in pts); mny=min(p[1] for p in pts)
        variants.append(tuple(sorted((x-mnx,y-mny) for x,y in pts)))
    return min(variants)

poly={((0,0),)}
for count in range(2,7):
    found=set()
    for shape in poly:
        cells=set(shape)
        for x,y in cells:
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                if (x+dx,y+dy) not in cells:
                    found.add(normalize(cells|{(x+dx,y+dy)}))
    poly=found
assert len(poly)==35

def neg(v):return tuple(-x for x in v)
def cube_net(shape):
    cells=set(shape)
    origin=next(iter(cells))
    directions={origin:((1,0,0),(0,1,0),(0,0,1))}
    pending=[origin]
    while pending:
        x,y=pending.pop()
        R,U,N=directions[(x,y)]
        for dx,dy,ori in ((1,0,(neg(N),U,R)),
                          (-1,0,(N,U,neg(R))),
                          (0,1,(R,neg(N),U)),
                          (0,-1,(R,N,neg(U)))):
            cell=(x+dx,y+dy)
            if cell not in cells:continue
            if cell in directions:
                if directions[cell]!=ori:return False
            else:
                directions[cell]=ori;pending.append(cell)
    return len(directions)==6 and len({orientation[2] for orientation in directions.values()})==6
assert sum(cube_net(p) for p in poly)==11

for a,b,c,d in product(range(1,10),repeat=4):
    assert F(a*a+b*b,2)-F((a+b)**2,4)==F((a-b)**2,4)
    assert a*a+b*b+c*c-a*b-b*c-c*a==F((a-b)**2+(b-c)**2+(c-a)**2,2)
    if F(a,b)<F(c,d):assert F(a,b)<F(a+c,b+d)<F(c,d)

phi=(1+sqrt(5))/2
assert isclose((2-sqrt(2))/(sqrt(2)-1),sqrt(2))
assert isclose((phi-1)/(2-phi),phi)

for a,b,c in product(range(1,13),repeat=3):
    if min(a+b-c,b+c-a,c+a-b)<=0:continue
    s=F(a+b+c,2)
    heron=s*(s-a)*(s-b)*(s-c)
    assert heron==F(4*a*a*b*b-(a*a+b*b-c*c)**2,16)

def dsq(u,v):return (u[0]-v[0])**2+(u[1]-v[1])**2
for bx,by,dx,dy in product(range(-3,4),repeat=4):
    A=(F(0),F(0)); B=(F(bx),F(by)); C=(F(1),F(1)); D=(F(dx),F(dy))
    P=((A[0]+C[0])/2,(A[1]+C[1])/2)
    Q=((B[0]+D[0])/2,(B[1]+D[1])/2)
    assert sum(dsq(x,y) for x,y in ((A,B),(B,C),(C,D),(D,A)))==dsq(A,C)+dsq(B,D)+4*dsq(P,Q)

def shoelace(points):
    return abs(sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(points,points[1:]+points[:1])))/2
A=(F(0),F(0));B=(F(3),F(0));C=(F(3),F(2));D=(F(0),F(2));P=(F(1),F(1,2))
assert shoelace([A,B,C,P,D])==F(15,4)
assert shoelace([A,B,P,C,D])==4

for r,h in product(range(1,20),repeat=2):
    angle=2*pi*r/sqrt(r*r+h*h)
    assert (angle>=pi)==(h*h<=3*r*r)
print("Strict math QA 5/6 OK: 35 free hexominoes, 11 cube nets, exact Heron,")
print("  quadrilateral, inequality, area and conical-threshold regressions.")
