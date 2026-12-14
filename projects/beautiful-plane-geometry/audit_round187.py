from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt, cos, sin, pi
from random import Random
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'unitdistancebound':'8a9bc1816346edc50a11ff62bcc10e8f0144eed6','packingbound':'19f1a44a1454185ec046b0fdf384e59bb4fa7770','hermite2':'b81712fdbe88b7db975e949a991a8a3a8081af8d','latticevoronoi':'881233a9e9c1d878d3e4967155a8736f246f7bc0'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sq(a):return dot(a,a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dist(a,b):return sq(sub(a,b))
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='251'
G=list(product(range(3),repeat=2)); subsets=0
for mask in range(1,1<<len(G)):
    P=[p for i,p in enumerate(G) if mask>>i&1];n=len(P);N=[{j for j,q in enumerate(P) if dist(p,q)==1} for p in P];m=sum(map(len,N))//2
    paths=sum(len(s)*(len(s)-1)//2 for s in N);common=[len(N[i]&N[j]) for i,j in combinations(range(n),2)]
    ok(all(k<=2 for k in common));ok(paths==sum(common));ok(paths<=n*(n-1));ok(4*m*m-2*n*m-2*n*n*(n-1)<=0);subsets+=1
for d in [F(1,10),F(1,2),F(1),F(13,10),F(2),F(3)]:
    q=1-d*d/4
    if q>=0:
        for y in set([sqrt(q),-sqrt(q)]):
            ck((float(d)/2)**2+y*y,1)
    ok((q>0)==(0<d<2));ok((q==0)==(d==2))
section='252'
def packing(P):
    n=len(P);ds=[dist(p,q) for p,q in combinations(P,2)];s=min(ds);t=max(ds);ok(s>0)
    # n*s < (sqrt(t)+sqrt(s))^2; square only after checking sign.
    a=(n-1)*s-t;ok(a<=0 or a*a<4*s*t)
    ck(sqrt(t)+sqrt(s),sqrt(t)*(1+sqrt(s/t)))
    ok(sqrt(s)<sqrt(t)/(sqrt(n)-1))
for mask in range(1,1<<len(G)):
    P=[p for i,p in enumerate(G) if mask>>i&1]
    if len(P)>=2:packing(P)
rng=Random(187)
for n in range(2,22):
    for _ in range(10):packing(rng.sample(list(product(range(-8,9),repeat=2)),n))
for r in [0.5,1,1.45,3]:
    P=[(r*cos(k*pi/3),r*sin(k*pi/3)) for k in range(6)];ds=[dist(p,q) for p,q in combinations(P,2)];ck(min(ds),r*r);ck(max(ds),4*r*r);ck(3*r,2*r+r);ok(6*r*r<9*r*r)
section='253'
bases=[]
for a in [F(1,2),F(1),F(2),F(3)]:
    for q in [F(0),F(1,8),F(1,4),F(1,2)]:
        for c in [F(3,4),F(1),F(3,2),F(2)]:
            u=(a,F(0));v=(a*q,a*c);U=sq(u);V=sq(v);D=dot(u,v)
            if V<U:continue
            bases.append((u,v));det=cross(u,v);ok(4*det*det>=3*U*U);ok((4*det*det==3*U*U)==(U==V and 2*D==U))
            for m,n in product(range(-5,6),repeat=2):
                if not(m or n):continue
                w=tuple(m*x+n*y for x,y in zip(u,v));ok(sq(w)>=U)
                if n:ok(sq(w)>=V)
for m,n in product(range(-10,11),repeat=2):
    if m or n:ok(m*m+m*n+n*n>=1)
ok(sum(m*m+m*n+n*n==1 for m,n in product(range(-2,3),repeat=2))==6)
ck(2*(sqrt(3)/2)/sqrt(3),1)
section='254'
for u,v in bases+[((F(2),F(0)),(F(1),F(2))),((F(2),F(0)),(F(0),F(3)))]:
    U,V,D=sq(u),sq(v),dot(u,v);W=U+V-2*D;det=cross(u,v)
    T=[(-U,-V),(U-2*D,-V),(U,-V+2*D),(U,V),(-U+2*D,V),(-U,V-2*D)]
    T=list(dict.fromkeys(T));ok(len(T)==(6 if D else 4))
    P=[((x*v[1]-y*u[1])/(2*det),(y*u[0]-x*v[0])/(2*det)) for x,y in T]
    ok(abs(sum(cross(x,y) for x,y in zip(P,P[1:]+P[:1])))/2==det)
    ok(all(tuple(-z for z in x) in P for x in P))
    for p in P:
        ok(all(2*abs(dot(p,w))<=sq(w) for w in [u,v,sub(v,u)]))
        for m,n in product(range(-5,6),repeat=2):
            w=tuple(m*x+n*y for x,y in zip(u,v));ok(2*dot(p,w)<=sq(w))
    if u==(2,0) and v==(1,2):ok(set(P)=={(F(0),F(5,4)),(F(0),F(-5,4)),*((F(s),F(t*3,4)) for s,t in product([-1,1],repeat=2))})
    if u==(2,0) and v==(0,3):ok(set(P)=={(F(s),F(t*3,2)) for s,t in product([-1,1],repeat=2)})
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol,'unit_distance_subsets':subsets,'reduced_bases':len(bases)}))
