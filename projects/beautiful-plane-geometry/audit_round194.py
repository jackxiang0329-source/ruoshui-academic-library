from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter, defaultdict
from math import gcd, sqrt, sin, cos, pi
from random import Random
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'paraboliccentroid':'1134f28ba29a4ec62a77787b460b129cae355638','ellipsedirector':'4fa9a7350ab0b4bfadd0f8f39747cafff5e13282','melchior':'073d306bf9afa5cce1b543b3724f21f1819b11c6','debruijnerdos':'e9d6d2c37ac38aae5e706d12d061677727e82173'}
counts=Counter();section='hash';residual=0.;tol=1e-9
def ok(v):
    assert v,section
    counts[section]+=1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b));assert e<=tol,(section,a,b,e)
    residual=max(residual,e);counts[section]+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(t,a):return tuple(t*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sq(a):return dot(a,a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def cross3(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
# Primitive homogeneous coordinates, first nonzero coordinate positive.
def canon(p):
    g=gcd(*p);assert g
    p=tuple(x//g for x in p)
    return p if next(x for x in p if x)>0 else mul(-1,p)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='279'
# Integrate the polynomial terms exactly and transform the first moment.
def symint(k,d):return F(0) if k%2 else 2*d**(k+1)/(k+1)
for d in [F(1,3),F(1,2),F(1),F(2),F(5)]:
    S=d*d*symint(0,d)-symint(2,d);My=(d**4*symint(0,d)-symint(4,d))/2
    ok(S==4*d**3/3);ok(My==4*d**5/5);ok(My/S==3*d*d/5)
    for a,b,c,e in product(map(F,[-2,-1,0,1,2]),repeat=4):
        D=a*e-b*c
        if not D:continue
        u,v=(a,c),(b,e);o=(F(2,3),F(-1,4));X=lambda x,y:add(o,add(mul(x,u),mul(y,v)))
        A,B,C,M,G=X(-d,d*d),X(d,d*d),X(0,0),X(0,d*d),X(0,My/S)
        mass=abs(D)*S;moment=mul(abs(D),add(mul(S,o),mul(My,v)));ok(mul(1/mass,moment)==G);ok(M==mul(F(1,2),add(A,B)));ok(G==add(M,mul(F(2,5),sub(C,M))));ok(cross(sub(B,A),sub(G,A))==F(2,5)*cross(sub(B,A),sub(C,A)))
A,B,C,M,G=(-1,F(1,2)),(1,F(3,2)),(0,0),(0,1),(0,F(3,5));H=(F(-2,5),F(4,5));K=(F(-4,25),F(23,25))
for P,Q in [(C,H),(G,K)]:ok(cross(sub(Q,A),sub(B,A))==0);ok(dot(sub(P,Q),sub(B,A))==0)
ok(sq(sub(G,K))==F(4,25)*sq(sub(C,H)));ok(dot(sub(C,M),sub(B,A))!=0)
section='280'
# Find the two tangency points by scaling the ellipse to the unit circle.
for a,b in product([.5,1,2.4,4],[.5,1.8,3]):
    for i in range(36):
        t=i*pi/18
        for r in [1.0001,1.1,2,5]:
            p=(r*cos(t),r*sin(t));P=(a*p[0],b*p[1]);s=sq(p);z=mul(1/s,p);w=mul(sqrt(s-1)/s,(-p[1],p[0]));T=[(a*q[0],b*q[1]) for q in [add(z,w),sub(z,w)]]
            for x,y in T:
                ck(x*x/a**2+y*y/b**2,1);ck(P[0]*x/a**2+P[1]*y/b**2,1)
            u,v=[sub(q,P) for q in T];den=sqrt(sq(u)*sq(v));tau=sq(P)-a*a-b*b;delta=a*a*b*b-b*b*P[0]**2-a*a*P[1]**2;ok(delta<0)
            ck(abs(dot(u,v))/den,abs(tau)/sqrt(tau*tau-4*delta));ck(abs(cross(u,v))/den,2*sqrt(-delta)/sqrt(tau*tau-4*delta))
        R=sqrt(a*a+b*b);P=(R*cos(t),R*sin(t));p=(P[0]/a,P[1]/b);s=sq(p);z=mul(1/s,p);w=mul(sqrt(s-1)/s,(-p[1],p[0]));T=[(a*q[0],b*q[1]) for q in [add(z,w),sub(z,w)]];u,v=[sub(q,P) for q in T];ck(dot(u,v)/sqrt(sq(u)*sq(v)))
a,b=F(12,5),F(9,5)
for P,T,U in [((3,0),(F(48,25),F(27,25)),(F(48,25),F(-27,25))),((a,b),(0,b),(a,0))]:
    ok(sq(P)==9);ok(dot(sub(T,P),sub(U,P))==0)
    for x,y in [T,U]:ok(x*x/a**2+y*y/b**2==1);ok(P[0]*x/a**2+P[1]*y/b**2==1)
section='281'
# Enumerate projective vertices and spherical face sign vectors via lexicographic local perturbations.
def arrangement(L):
    L=list(dict.fromkeys(canon(l) for l in L));V=defaultdict(set)
    for i,j in combinations(range(len(L)),2):V[canon(cross3(L[i],L[j]))].update((i,j))
    if len(V)<=1:return False
    faces=defaultdict(set)
    for p,J in V.items():
        for j in J:
            w=cross3(p,L[j])
            for s,t in product([-1,1],repeat=2):
                sign=tuple(1 if next(x for x in (dot(l,p),s*dot(l,w),t*dot(l,L[j])) if x)>0 else -1 for l in L)
                sign=sign if sign[0]>0 else mul(-1,sign);faces[sign].add(p)
    T=Counter(map(len,V.values()));E=sum(k*v for k,v in T.items());f=len(faces);v=len(V);deg=[len(z) for z in faces.values()]
    ok(sum(k*(k-1)//2*t for k,t in T.items())==len(L)*(len(L)-1)//2);ok(v-E+f==1);ok(min(deg)>=3);ok(sum(deg)==2*E);gap=T[2]-3-sum((k-3)*t for k,t in T.items() if k>=4);ok(gap==sum(d-3 for d in deg));ok(gap>=0);ok((gap==0)==all(d==3 for d in deg));return T,v,E,f
for n in range(3,13):
    r=arrangement([(1,k,0) for k in range(n)]+[(0,0,1)]);ok(r[0]==Counter({2:n,n:1}) if n!=2 else False);ok(r[3]==2*n)
r=arrangement([(1,-2,0),(2,-1,0),(1,1,0),(0,1,-1)]);ok(r==(Counter({2:3,3:1}),4,9,6))
rng=Random(194);L=sorted({canon(p) for p in product(range(-2,3),repeat=3) if any(p)});arrangements=0
for n in range(3,10):
    for _ in range(25):
        if arrangement(rng.sample(L,n)):arrangements+=1
section='282'
G=list(product(range(3),repeat=2));noncollinear=0
for mask in range(1,1<<len(G)):
    P=[(*p,1) for i,p in enumerate(G) if mask>>i&1];n=len(P)
    if n<3:continue
    L=sorted({canon(cross3(a,b)) for a,b in combinations(P,2)})
    if len(L)==1:continue
    m=len(L);A=[[int(dot(p,l)==0) for l in L] for p in P];r=list(map(sum,A));ok(min(r)>=2);ok(m>=n);noncollinear+=1
    for i,j in product(range(n),repeat=2):ok(dot(A[i],A[j])==(r[i] if i==j else 1))
    for z in [list(range(n)),[(-1)**i for i in range(n)],[rng.randrange(-3,4) for _ in range(n)]]:
        lhs=sum(sum(z[i]*A[i][j] for i in range(n))**2 for j in range(m));rhs=sum(z)**2+sum((r[i]-1)*z[i]**2 for i in range(n));ok(lhs==rhs);ok((lhs>0)==any(z))
for n in range(3,15):
    P=[(i,0,1) for i in range(n-1)]+[(1,2,1)];L={canon(cross3(a,b)) for a,b in combinations(P,2)};r=[sum(dot(p,l)==0 for l in L) for p in P];ok(len(L)==n);ok(r==[2]*(n-1)+[n-1]);ok(sum(r)==3*(n-1))
print(json.dumps({'counts':dict(counts),'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol,'random_projective_arrangements':arrangements,'noncollinear_grid_subsets':noncollinear}))
