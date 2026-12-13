"""Round 137 finite exact regressions, plus separately reported numerical arc tests."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import asin, pi, sin, isclose
count=0
def check(ok):
    global count
    assert ok, count
    count+=1
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def foot(p,a,b):
    v=sub(b,a); return add(a,mul(dot(sub(p,a),v)/norm(v),v))
pts=[(F(x),F(y)) for x,y in product(range(-2,3),repeat=2)]
triangles=isogonal=0
for A,B,C in combinations(pts,3):
    if cross(sub(B,A),sub(C,A))==0: continue
    V=(A,B,C); G=mul(F(1,3),add(add(A,B),C)); W=[sub(v,G) for v in V]
    s,t,u=[sum(v[i]*v[j] for v in W)/6 for i,j in ((0,0),(0,1),(1,1))]; D=s*u-t*t
    check(s>0 and D>0)
    for a,b in ((A,B),(B,C),(C,A)):
        h=sub(mul(F(1,2),add(a,b)),G); x,y=h
        check(u*x*x-2*t*x*y+s*y*y==D)
        check(dot((u*x-t*y,s*y-t*x),sub(b,a))==0)
    triangles+=1
    if triangles%5==0:
        sides=(norm(sub(B,C)),norm(sub(C,A)),norm(sub(A,B)))
        for w in [(F(1),F(1),F(1)),(F(1),F(2),F(3))]:
            def bary(z): return tuple(sum(k*v[i] for k,v in zip(z,V))/sum(z) for i in range(2))
            P=bary(w); Q=bary([x/y for x,y in zip(sides,w)]); M=mul(F(1,2),add(P,Q))
            r2=norm(sub(foot(P,A,B),M))
            check(r2>0 and 4*r2>norm(sub(P,Q)))
            for a,b in ((A,B),(B,C),(C,A)):
                Qr=sub(mul(2,foot(Q,a,b)),Q)
                check(norm(sub(P,Qr))==4*r2)
                check(norm(sub(foot(Q,a,b),M))==r2)
            isogonal+=1
# 070: all quadrilateral orders of a 3x3 grid, including concave orders.
def orient(a,b,c): return cross(sub(b,a),sub(c,a))
def intersects(a,b,c,d): return orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0
def twice_area(v): return sum(cross(a,b) for a,b in zip(v,v[1:]+v[:1]))
quads=concave=0
for v in combinations([(F(x),F(y)) for x,y in product(range(3),repeat=2)],4):
    if any(orient(*t)==0 for t in combinations(v,3)): continue
    for tail in permutations(v[1:]):
        A,B,C,D=(v[0],)+tail; z=(A,B,C,D)
        if intersects(A,B,C,D) or intersects(B,C,D,A): continue
        M=tuple(mul(F(1,2),add(a,b)) for a,b in zip(z,z[1:]+z[:1]))
        check(twice_area(z)==cross(sub(C,A),sub(D,B)))
        check(2*twice_area(M)==twice_area(z))
        check(twice_area(z)==orient(A,B,C)+orient(A,C,D))
        signs=[orient(z[i],z[(i+1)%4],z[(i+2)%4])>0 for i in range(4)]
        concave+=not(all(signs) or not any(signs)); quads+=1
# 078: contact certificate (opposite unit points), and positive three-point certificate.
certificates=0
for S,w in [(((F(1),F(0)),(F(-1),F(0))),(F(1,2),F(1,2))),(((F(1),F(0)),(F(-3,5),F(4,5)),(F(-3,5),F(-4,5))),(F(3,8),F(5,16),F(5,16)))]:
    check(sum(w)==1 and all(norm(x)==1 for x in S))
    check(tuple(sum(k*p[i] for k,p in zip(w,S)) for i in range(2))==(0,0))
    for c in pts:
        check(sum(k*norm(sub(p,c)) for k,p in zip(w,S))==1+norm(c)); certificates+=1
# 079: exact total variation on convex hull, arbitrary nonzero rational direction.
def hull(v):
    def chain(v):
        r=[]
        for x in v:
            while len(r)>=2 and orient(r[-2],r[-1],x)<=0: r.pop()
            r.append(x)
        return r
    return tuple(chain(v)[:-1]+chain(v[::-1])[:-1])
projections=0
for V in combinations([(F(x),F(y)) for x,y in product(range(3),repeat=2)],5):
    H=hull(sorted(V))
    if len(H)<3: continue
    for d in pts:
        if d==(0,0): continue
        z=[dot(d,p) for p in H]
        check(sum(abs(a-b) for a,b in zip(z,z[1:]+z[:1]))==2*(max(z)-min(z))); projections+=1
# 075: numerical construction in both branches, integer side lengths, bisection.
arcs=major=0
for a in product(range(1,8),repeat=4):
    m=max(a)
    if 2*m>=sum(a): continue
    j=a.index(m)
    def angles(R): return [2*asin(min(1,v/(2*R))) for v in a]
    lo=m/2; hi=lo; big=sum(angles(lo))<2*pi-1e-12
    def residual(R):
        t=angles(R)
        return 2*t[j]-sum(t) if big else sum(t)-2*pi
    while residual(hi)>1e-12: hi*=2
    for _ in range(70):
        mid=(lo+hi)/2
        if residual(mid)>0: lo=mid
        else: hi=mid
    R=(lo+hi)/2; t=angles(R)
    if big:
        assert a.count(m)==1
        t[j]=2*pi-t[j]
    assert all(v>0 for v in t) and isclose(sum(t),2*pi,rel_tol=1e-9,abs_tol=1e-9)
    assert all(isclose(2*R*sin(v/2),side,rel_tol=1e-9,abs_tol=1e-9) for v,side in zip(t,a))
    arcs+=1; major+=big
print(f'round137: {count} exact assertions passed')
print(f'triangles={triangles}; isogonal={isogonal}; quads={quads}; concave={concave}; certificates={certificates}; projections={projections}; numerical_arcs={arcs}; major={major}')
