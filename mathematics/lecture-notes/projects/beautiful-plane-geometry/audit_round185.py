from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import sqrt, sin, cos, pi
from random import Random
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'sperner':'ad7b21f4165e69d922a520b81dbf9fd6313cff6c','monsky':'36d02c3b4798b30f5be62bb84d5a31c71216663a','palhexagon':'52d1c39c96b46f5c3901d5b71627cdf90279c9b5','borsukplane':'0513169482983df3ec5487f7718b6e81313065a8'}
counts=Counter(); residual=0.; section='hash'; tol=1e-9

def ok(v):
    assert v,section
    counts[section]+=1

def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,e); counts[section]+=1

def edges(t):return [tuple(sorted(e)) for e in combinations(t,2)]
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def area(t):return abs(cross(sub(t[1],t[0]),sub(t[2],t[0])))/2
def dot(a,b):return (a.conjugate()*b).real
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='243'
colorings=0
for n in range(1,5):
    V=[(i,j) for i in range(n+1) for j in range(n-i+1)]
    labels=[tuple(k+1 for k,v in enumerate((n-i-j,i,j)) if v>0) for i,j in V]
    T=[((i,j),(i+1,j),(i,j+1)) for i,j in V if i+j<n]+[((i+1,j),(i,j+1),(i+1,j+1)) for i,j in V if i+j<n-1]
    C=Counter(e for t in T for e in edges(t));ok(len(T)==n*n);ok(all(v in (1,2) for v in C.values()));ok(sum(v==1 for v in C.values())==3*n)
    for values in product(*[a if len(a)<3 else (1,2,3) for a in labels]):
        c=dict(zip(V,values)); is12=lambda e: {c[e[0]],c[e[1]]}=={1,2}
        boundary=sum(is12(e) for e,k in C.items() if k==1); incidence=sum(k for e,k in C.items() if is12(e)); full=sum(len({c[p] for p in t})==3 for t in T)
        ok(boundary%2==1);ok(incidence%2==boundary%2);ok(full%2==incidence%2);colorings+=1
# Displayed n=2 example.
c={(0,0):1,(2,0):2,(0,2):3,(1,0):2,(1,1):3,(0,1):1}
T=[((0,0),(1,0),(0,1)),((1,0),(2,0),(1,1)),((0,1),(1,1),(0,2)),((1,0),(1,1),(0,1))]
ok(sum(len({c[p] for p in t})==3 for t in T)==1)
section='244'
def v2(x):
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator
    return (a&-a).bit_length()-(b&-b).bit_length()
def color(p):return min(range(3),key=lambda i:(v2((*p,F(1))[i]),i))
values=[F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)]
V=list(product(values,repeat=2));colors={p:color(p) for p in V};triples=0
for t in combinations(V,3):
    if len({colors[p] for p in t})==3:
        a=area(t);ok(a>0);ok(v2(a)<=-1);triples+=1
for x in values:
    ok(color((F(0),x))!=0);ok(color((x,F(1)))!=2);ok(color((F(1),x))!=2);ok(color((x,F(0)))!=1)
A,B,C,D,M=[tuple(map(F,p)) for p in [(0,0),(1,0),(1,1),(0,1),(F(1,2),F(1,2))]]
T=[(A,B,C),(A,D,M),(D,C,M)];ok([area(t) for t in T]==[F(1,2),F(1,4),F(1,4)]);ok([color(p) for p in [A,B,C,D,M]]==[2,0,0,1,0])
# Split every original edge at all on-edge vertices, including the T-junction M.
V=[A,B,C,D,M]; incidence=Counter(); per=[]
for t in T:
    small=[]
    for X,Y in edges(t):
        line=[p for p in V if cross(sub(p,X),sub(Y,X))==0 and all(min(a,b)<=z<=max(a,b) for z,a,b in zip(p,X,Y))];line.sort()
        small+=list(zip(line,line[1:]))
    incidence.update(small);per.append(sum({color(x),color(y)}=={0,2} for x,y in small)%2)
    ok(per[-1]==(len({color(p) for p in t})==3))
ok(all(v in (1,2) for v in incidence.values()));ok(incidence[tuple(sorted((A,M)))]==2);ok(incidence[tuple(sorted((M,C)))]==2);ok(sum({color(x),color(y)}=={0,2} for (x,y),k in incidence.items() if k==1)%2==1);ok(sum(per)%2==1)
ok(all(area(t)==F(1,4) for t in [(A,B,M),(B,C,M),(C,D,M),(D,A,M)]))
section='245'
def unit(t):return complex(cos(t),sin(t))
def diam(P):return max(abs(x-y) for x,y in combinations(P,2))
def proj(P,theta):
    u=[unit(theta+2*pi*i/3) for i in range(3)];v=[[dot(x,z) for x in P] for z in u];m=[(max(w)+min(w))/2 for w in v];return u,m,sum(m)
P=[sqrt(3)*unit(7*pi/6),.7-1.1j,sqrt(3)*unit(pi/6),.2+1.5j,-1.4+.4j]
ck(diam(P),2*sqrt(3))
for x in P:
    for i in range(3):ok(abs(dot(x,unit(pi/6+2*pi*i/3)))<=sqrt(3)+tol)
R=Random(185);samples=100
for j in range(samples):
    P=[complex(R.uniform(-3,3),R.uniform(-3,3)) for _ in range(3+j%12)];d=diam(P);theta=R.uniform(-pi,pi)
    u,m,g=proj(P,theta);ck(proj(P,theta+pi/3)[2],-g);ck(proj(P,theta+2*pi/3)[2],g)
    for t in [theta,theta+.17]:
        u,m,g=proj(P,t);c=sum(a*z for a,z in zip(m,u))*2/3
        for a,z in zip(m,u):ck(dot(c,z),a-g/3)
        for x in P:
            for z in u:ok(abs(dot(x-c,z))<=d/2+abs(g/3)+tol)
    lo,hi=theta,theta+pi/3;g=proj(P,lo)[2]
    for _ in range(55):
        mid=(lo+hi)/2;f=proj(P,mid)[2]
        if g*f<=0:hi=mid
        else:lo=mid;g=f
    u,m,g=proj(P,(lo+hi)/2);c=sum(a*z for a,z in zip(m,u))*2/3;ck(g)
    for x in P:
        for z in u:ok(abs(dot(x-c,z))<=d/2+tol)
section='246'
for d in [.1,.5,1,2,5,10]:
    for theta in [0,.3,1.1]:
        H=[d/sqrt(3)*unit(theta+i*pi/3) for i in range(6)];M=[(H[i]+H[(i+1)%6])/2 for i in range(6)];regions=[]
        for i in [0,2,4]:
            K=[0j,M[i],H[(i+1)%6],H[(i+2)%6],M[(i+2)%6]];regions.append(K);ck(diam(K),sqrt(3)*d/2)
            for x,y in combinations(K,2):ok(abs(x-y)<=sqrt(3)*d/2+tol)
        def polygon_area(P):return abs(sum((a.conjugate()*b).imag for a,b in zip(P,P[1:]+P[:1])))/2
        ck(sum(map(polygon_area,regions)),polygon_area(H));ck(polygon_area(H),sqrt(3)*d*d/2)
print(json.dumps({'counts':dict(counts),'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol,'sperner_colorings':colorings,'monsky_tricolor_triples':triples,'cover_samples':samples}))
