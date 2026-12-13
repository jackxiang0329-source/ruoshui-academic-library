"""Exact regressions for round 135; finite tests do not replace proofs."""
from fractions import Fraction as F
from itertools import combinations, product

count=0
def check(ok):
    global count
    assert ok, count
    count+=1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def foot(p,a,b):
    v=sub(b,a)
    return add(a,scale(dot(sub(p,a),v)/norm(v),v))
def circle(a,b,c):
    u=sub(b,a); v=sub(c,a); d=det(u,v)
    h=norm(a)-norm(b); k=norm(a)-norm(c)
    x=(h*v[1]-k*u[1])/d; y=(u[0]*k-v[0]*h)/d
    return (x,y,-norm(a)-x*a[0]-y*a[1])
def evalc(c,p): return norm(p)+dot(c[:2],p)+c[2]
def second(c,d,p):
    w=sub(c[:2],d[:2]); v=(w[1],-w[0]); assert norm(v)>0
    return add(p,scale(-(2*dot(p,v)+dot(c[:2],v))/norm(v),v))

# 021: weight expansion on all strict integer side triples.
weight=0
for a,b,c in product(range(1,16),repeat=3):
    if 2*max(a,b,c)>=a+b+c: continue
    T=a+b+c
    check(F(a*b*c*c+b*c*a*a+c*a*b*b,T*T)==F(a*b*c,T))
    weight+=1
# 024: signed coordinate identity, equal circumradii and sign of the angle.
angle=0; signs=[0,0,0]
for a,x,y in product(range(1,9),range(-8,9),range(1,9)):
    a,x,y=map(F,(a,x,y)); h=(x*x-a*x+y*y)/(2*y)
    A=(x,y); B=(F(0),F(0)); C=(a,F(0)); O=(a/2,h)
    check(norm(sub(O,A))==norm(sub(O,B))==norm(sub(O,C)))
    g=dot(sub(B,A),sub(C,A))
    check(2*y*h==g and (h>0)==(g>0) and (h<0)==(g<0))
    check(4*y*y*norm(sub(O,B))==norm(sub(A,B))*norm(sub(A,C)))
    signs[(h>0)-(h<0)+1]+=1; angle+=1
# 026: rational Miquel configurations including repeated intersection.
miquel=tangent=0
for A,B,C in [((F(0),F(0)),(F(4),F(0)),(F(0),F(3))),((F(0),F(0)),(F(4),F(0)),(F(2),F(2))),((F(0),F(0)),(F(3),F(0)),(F(-1),F(2)))]:
    for u,v,w in product([F(1,4),F(1,3),F(1,2),F(2,3),F(3,4)],repeat=3):
        D=add(B,scale(u,sub(C,B))); E=add(C,scale(v,sub(A,C))); P=add(A,scale(w,sub(B,A)))
        c1=circle(A,E,P); c2=circle(B,P,D); c3=circle(C,D,E)
        check(c1!=c2); M=second(c1,c2,P)
        check(evalc(c1,M)==evalc(c2,M)==evalc(c3,M)==0)
        tangent+=M==P; miquel+=1
# 029: signed radii and all equality/at-infinity cases in barycentric coordinates.
monge=0; infinity=0
for a,b,c in product([-3,-2,-1,1,2,3],repeat=3):
    S=(-b,a,0); T=(0,-c,b); U=(c,0,-a); L=(a,b,c)
    check(dot(L,S)==dot(L,T)==dot(L,U)==0)
    check(all(any(cross(X,Y)) for X,Y in combinations((S,T,U),2)))
    check((not any(cross(L,(1,1,1))))==(a==b==c))
    infinity+=a==b==c; monge+=1
# 035/036: homogeneous conic, all six-point subsets and several orders.
params=[(1,k) for k in range(-4,5)]+[(0,1)]
def pt(t): u,v=t; return (u*u,u*v,v*v)
def polar(p): x,y,z=p; return (z,-2*y,x)
pascal=0
for ts in combinations(params,6):
    for order in (ts,ts[::2]+ts[1::2],ts[::-1]):
        P=list(map(pt,order)); L=[cross(P[i],P[(i+1)%6]) for i in range(6)]
        X=[cross(L[i],L[i+3]) for i in range(3)]
        check(all(any(x) and x[0]*x[2]!=x[1]*x[1] for x in X))
        check(all(any(cross(x,y)) for x,y in combinations(X,2)))
        line=cross(X[0],X[1]); check(dot(line,X[2])==0)
        T=list(map(polar,P)); V=[cross(T[i],T[(i+1)%6]) for i in range(6)]
        D=[cross(V[i],V[i+3]) for i in range(3)]
        check(all(any(cross(x,y)) for x,y in combinations(D,2)))
        q=cross(D[0],D[1]); check(dot(q,D[2])==0 and not any(cross(polar(q),line)))
        pascal+=1
# 038: positive barycentric isogonal points, all six feet and nonzero radius.
isogonal=0
for A,B,C in [((F(0),F(0)),(F(4),F(0)),(F(0),F(3))),((F(0),F(0)),(F(4),F(0)),(F(2),F(2))),((F(0),F(0)),(F(3),F(0)),(F(-1),F(2)))]:
    vertices=(A,B,C); ss=[norm(sub(B,C)),norm(sub(C,A)),norm(sub(A,B))]
    for ws in product(range(1,6),repeat=3):
        def bary(w): return tuple(sum(t*p[i] for t,p in zip(w,vertices))/sum(w) for i in range(2))
        P=bary(tuple(map(F,ws))); Q=bary([s/w for s,w in zip(ss,ws)]); M=scale(F(1,2),add(P,Q))
        feet=[foot(p,a,b) for p in (P,Q) for a,b in ((A,B),(B,C),(C,A))]
        rr=[norm(sub(f,M)) for f in feet]
        check(len(set(feet[:3]))==3); check(len(set(rr))==1 and rr[0]>0)
        isogonal+=1
print(f'round135: {count} exact assertions passed')
print(f'weight={weight}; angle={angle}; signs={signs}; miquel={miquel}; tangent={tangent}; monge={monge}; infinity={infinity}; pascal={pascal}; isogonal={isogonal}')
