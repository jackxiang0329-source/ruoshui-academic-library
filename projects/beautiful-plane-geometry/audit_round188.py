from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product
from math import sin, cos, pi
from cmath import exp
from random import Random
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'latticeidp':'4e35451695ecfbf0089a6b7e6858a0709748f9eb','polygoncentroid':'951dc44436c82a514b4199248cea192cf3d8dfda','polygonweitz':'ee8fe453b4c9dfc6e149a0b561422e72a056d140','midpointiteration':'77867f7a6df9df7787fd5f4568ec26096f4fe294'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(k,a):return tuple(k*x for x in a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def edges(P):return zip(P,P[1:]+P[:1])
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='255'
def hull(P):
    P=sorted(set(P)); H=[]; J=[]
    for seq,R in [(P,H),(P[::-1],J)]:
        for p in seq:
            while len(R)>1 and cross(sub(R[-1],R[-2]),sub(p,R[-1]))<=0:R.pop()
            R.append(p)
    return H[:-1]+J[:-1]
def lattice(P,n):
    if n==0:return {(0,0)}
    Q=[mul(n,p) for p in P]; xs,ys=zip(*Q)
    return {p for p in product(range(min(xs),max(xs)+1),range(min(ys),max(ys)+1)) if all(cross(sub(b,a),sub(p,a))>=0 for a,b in edges(Q))}
rng=Random(188); polys=[[(0,0),(1,0),(0,1)],[(0,0),(2,0),(2,1),(0,1)]]
for _ in range(30):
    P=hull(rng.sample(list(product(range(-2,3),repeat=2)),6))
    if len(P)>=3:polys.append(P)
for P in polys:
    A=[lattice(P,n) for n in range(5)]; S={(0,0)}
    for n in range(5):
        ok(S==A[n]);S={add(p,q) for p in S for q in A[1]}
    for m in range(5):
        for n in range(5-m):ok(A[m+n]=={add(p,q) for p in A[m] for q in A[n]})
for a,b,c in [(0,0,1),(2,3,1),(-2,1,-1)]:
    u=(a,b);v=add(u,(1,0));w=add(u,(2,c))
    ok(abs(cross(sub(v,u),sub(w,u)))==1)
    for n in range(1,7):
        for i in range(n+1):
            for j in range(n-i+1):
                X=add(add(mul(n-i-j,u),mul(i,v)),mul(j,w));Y=sub(X,mul(n,u));det=cross(sub(v,u),sub(w,u))
                ok(F(cross(Y,sub(w,u)),det)==i);ok(F(cross(sub(v,u),Y),det)==j)
ok(add(add((0,0),(1,0)),(0,1))==(1,1));ok((1,1) in lattice(polys[0],3))
section='256'
def moments(P):
    T=sum(cross(a,b) for a,b in edges(P)); M=tuple(F(sum((a[i]+b[i])*cross(a,b) for a,b in edges(P)),6) for i in range(2));return F(T,2),M
for _ in range(240):
    P=[(rng.randrange(-8,9),rng.randrange(-8,9)) for _ in range(3)];S,M=moments(P);ok(M==mul(S,mul(F(1,3),tuple(map(sum,zip(*P))))));ok(moments(P[::-1])==(-S,mul(-1,M)))
for a,b,c,d in product(range(1,5),repeat=4):
    P=[(0,0),(a+b,0),(a+b,c),(a,c),(a,c+d),(0,c+d)];S,M=moments(P);S1=(a+b)*c;S2=a*d;G1=(F(a+b,2),F(c,2));G2=(F(a,2),c+F(d,2));ok(S==S1+S2);ok(M==add(mul(S1,G1),mul(S2,G2)))
    v=(3,-5);T,N=moments([add(p,v) for p in P]);ok(T==S);ok(N==add(M,mul(S,v)))
S,M=moments([(0,0),(3,0),(3,1),(1,1),(1,3),(0,3)]);ok(S==5);ok(mul(1/S,M)==(F(11,10),F(11,10)))
section='257'
def dft(z):
    n=len(z);return [sum(x*exp(-2j*pi*j*k/n) for j,x in enumerate(z))/n for k in range(n)]
def energy(z):return sum(abs(b-a)**2 for a,b in edges(z))
def twice_area(z):return sum((a.conjugate()*b).imag for a,b in edges(z))
for n in range(3,21):
    t=pi/n;ct=cos(t)/sin(t);q=exp(2j*t)
    for k in range(2,n):ok(sin(k*t)*sin((k-1)*t)/sin(t)>=sin(2*t)-tol)
    for z in [[q**j for j in range(n)],[q**j+.01*q**(2*j) for j in range(n)]]+[[complex(rng.uniform(-2,2),rng.uniform(-2,2)) for _ in range(n)] for _ in range(12)]:
        c=dft(z);E=energy(z);A=twice_area(z);D=ct*E-2*A;R=4*n*sum(abs(c[k])**2*sin(k*t)*sin((k-1)*t)/sin(t) for k in range(2,n));err=sum(abs(x-c[0]-c[1]*q**j)**2 for j,x in enumerate(z))
        ck(E,4*n*sum(abs(c[k])**2*sin(k*t)**2 for k in range(n)));ck(A,n*sum(abs(c[k])**2*sin(2*k*t) for k in range(n)));ck(D,R);ok(D>=4*sin(2*t)*err-tol)
        if n<=4:ck(D,4*sin(2*t)*err)
    z=[q**j+.01*q**(2*j) for j in range(n)];c=dft(z);D=ct*energy(z)-2*twice_area(z);err=sum(abs(x-c[0]-c[1]*q**j)**2 for j,x in enumerate(z));ck(D,4*sin(2*t)*err);ok(D>0)
a,b,c=F(13,5),F(17,5),F(7,5);ok(4*a*a==2*(b*b+c*c)==F(676,25));ok(4*a*a-4*a*a==0);ok(2*(b*b+c*c)-4*b*c==8)
section='258'
for n in range(3,21):
    q=exp(2j*pi/n);r=cos(pi/n)
    for z0 in [[2*q**j for j in range(n)]]+[[complex(rng.uniform(-3,3),rng.uniform(-3,3)) for _ in range(n)] for _ in range(8)]:
        c=dft(z0);G=sum(z0)/n;C=sum(map(abs,c[1:]));z=z0[:]
        for t in range(21):
            ck(sum(z)/n,G);ok(max(abs(x-G) for x in z)<=C*r**t+tol)
            for j,x in enumerate(z):ck(x,sum(c[k]*q**(j*k)*((1+q**k)/2)**t for k in range(n)))
            z=[(a+b)/2 for a,b in edges(z)]
    for t in range(4):ck(abs(2*((1+q)/2)**t),2*r**t)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol,'lattice_polygons':len(polys)}))
