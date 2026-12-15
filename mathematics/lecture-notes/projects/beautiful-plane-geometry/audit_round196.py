from pathlib import Path
from hashlib import sha1
from math import sin, cos, tan, pi, sqrt, hypot
from fractions import Fraction as F
from collections import Counter
from itertools import product
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
counts=Counter()
def ck(k,v):
    assert v,k
    counts[k]+=1
def eq(k,a,b): ck(k,abs(a-b)<=1e-10*max(1,abs(a),abs(b)))
hashes={'polygonisoperimetric':'457c412097a1b04ca4acaa47401ff7c02729caeb','dido':'69c81259b2c568a9a6dcf6acb2862a5bba0fed8b','weightedfermat':'68844e8af2b4cf9dd7c149e12623cb78ab268845','newtonconic':'e694b88a9c3be6f86d39b991fa8ce3239601d38e','conicbezout':'eb1f8e12acae7d2fd2a7521bfd269d2f55d1df45','cayleybacharachgrid':'e8a6cde483f7bb93c355cbe4a61a528dbfcd80bd'}
for name,h in hashes.items():
    b=(root/'figures'/f'{name}.tex').read_bytes()
    ck('hash',sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==h)
for n in range(3,81):
    for r in [.25,1,2,5]:
        p=[(r*cos(2*pi*i/n),r*sin(2*pi*i/n)) for i in range(n)]
        L=sum(hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(p,p[1:]+p[:1])); S=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))/2
        eq('287',L,2*n*r*sin(pi/n));eq('287',S,L*L/(4*n*tan(pi/n)))
eq('287',12**2/(24*tan(pi/6)),6*sqrt(3))
prev=0
for n in range(2,1001):
    t=pi/(2*n); q=t/tan(t)
    ck('288',prev<q<1);prev=q
    for r in [.5,2,3]:
        L=2*n*r*sin(t);S=n*r*r*sin(2*t)/2
        eq('288',2*pi*S/L**2,q)
ck('288',1-prev<1e-6)
A=[(-2.2,0),(0,-1.8),(2,2)];w=[1,1,sqrt(2)]
for j in range(2): eq('289',sum(wi*a[j]/hypot(*a) for wi,a in zip(w,A)),0)
def cost(p,A,w):return sum(wi*hypot(p[0]-a[0],p[1]-a[1]) for a,wi in zip(A,w))
for x,y in product(range(-20,21),repeat=2):
    if x or y: ck('289',cost((x/10,y/10),A,w)>cost((0,0),A,w))
for h in [F(i,100) for i in range(-24,50)]:
    a,b,d=(1+h)**2,-3*h,F(1);det=a*d-b*b
    ck('290',det==(1-2*h)*(1+4*h)>0)
    for nx,ny,c in [(0,1,1),(0,-1,1),(-1,0,1),(4,3,5)]:
        s=c-nx*h
        ck('290',s>0 and a*nx*nx+2*b*nx*ny+d*ny*ny==s*s)
        x=h+(a*nx+b*ny)/s;y=(b*nx+d*ny)/s
        ck('290',nx*x+ny*y==c)
        ck('290',d*(x-h)**2-2*b*(x-h)*y+a*y*y==det)
        ck('290',-1<=y<=1 and x>=-1 and 4*x+3*y<=5)
for h in [F(0),F(1,4)]:
    a,b=(1+h)**2,-3*h
    got=[]
    for nx,ny,c in [(0,1,1),(0,-1,1),(-1,0,1),(4,3,5)]:
        s=c-nx*h;got.append((h+(a*nx+b*ny)/s,(b*nx+ny)/s))
    expected=[(0,1),(0,-1),(-1,0),(F(4,5),F(3,5))] if h==0 else [(F(-1,2),1),(1,-1),(-1,F(3,5)),(F(5,4),0)]
    ck('290',got==expected)
for a in range(2,31):
    for b in range(1,a):
        q=F(a*a*b*b,a*a+b*b)
        ck('291',q>0 and q/a**2+q/b**2==1)
        ck('291',q==F(4,5) if (a,b)==(2,1) else True)
# Exact rank of cubic evaluation at eight of nine affine-grid points.
def rank(M):
    M=[list(map(F,r)) for r in M];k=0
    for j in range(len(M[0])):
        p=next((i for i in range(k,len(M)) if M[i][j]),None)
        if p is None: continue
        M[k],M[p]=M[p],M[k];d=M[k][j];M[k]=[v/d for v in M[k]]
        for i in range(k+1,len(M)):
            d=M[i][j]
            if d:M[i]=[a-d*b for a,b in zip(M[i],M[k])]
        k+=1
        if k==len(M):break
    return k
for slope,spacing,dy in product([F(-1),F(0),F(1,3),F(2)], [F(1,2),F(1),F(3,2)], [F(1),F(2),F(3)]):
    p=[(spacing*j+slope*dy*i,dy*i) for i in range(3) for j in range(3)]
    ck('292',len(set(p))==9)
    M=[[x**i*y**j for i in range(4) for j in range(4-i)] for x,y in p]
    ck('292',rank(M)==8)
    for k in range(9): ck('292',rank(M[:k]+M[k+1:])==8)
print(dict(counts),'total',sum(counts.values()))
