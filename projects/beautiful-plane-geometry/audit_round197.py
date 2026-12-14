from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from random import Random
from math import pi, sin, cos, tan, sqrt, hypot
from cmath import exp
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
counts=Counter(); maxerr=0.0

def ck(k,v):
    assert v,k
    counts[k]+=1

def eq(k,a,b):
    global maxerr
    err=abs(a-b)/max(1,abs(a),abs(b));maxerr=max(maxerr,err)
    ck(k,err<=1e-9)

hashes={'complexdescartes':'e02b52eed844b8eed5b7b0cff0c8b627629bd54d','soddyreplacement':'ab76d9655eb484226d68b6747bda05c377cf974d','inversivedistance':'eff2da447bbba80add00d70b8e2b811fff06aaff','spiralsimilarity':'7dab0fb90e2929a2a647b346429cc4e0e088b495','petrpolygon':'89eb8023c23fae2181f062d8a3eadd99bcf02ff0','tangentpolygon':'a56a066f7f3336ebf7c2ad174f1ebe366a455471'}
for name,h in hashes.items():
    b=(root/'figures'/f'{name}.tex').read_bytes();ck('hash',sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==h)
# Complex Descartes relation under similarities, including reflected configurations.
z=[-1+0j,1+0j,4j/3,0j];r=[1,1,2/3,-2]
for scale,angle,x,y,sgn in product([.25,1,3],range(0,360,30),[-3,0,2],[-2,0,3],[-1,1]):
    Z=[complex(x,y)+scale*exp(1j*angle*pi/180)*(a if sgn==1 else a.conjugate()) for a in z];R=[scale*a for a in r];b=[1/a for a in R];w=[a*c for a,c in zip(b,Z)]
    for i,j in combinations(range(4),2):eq('293',abs(Z[i]-Z[j])**2,(R[i]+R[j])**2)
    eq('293',sum(b)**2,2*sum(a*a for a in b));eq('293',sum(w)**2,2*sum(a*a for a in w))
# Exact augmented curvature-center vector, Gram form and replacement.
def vec(x,y,r):
    x,y,r=map(F,(x,y,r));b=1/r;return (b,b*x,b*y,b*(x*x+y*y-r*r))
def B(v,w):return v[1]*w[1]+v[2]*w[2]-(v[0]*w[3]+v[3]*w[0])/2
def replace(v):return tuple(2*sum(a[j] for a in v[:3])-v[3][j] for j in range(4))
configs=[[(-1,0,1),(1,0,1),(0,0,-2),(0,F(4,3),F(2,3))],[(-1,1,1),(1,1,1),(0,F(1,4),F(1,4)),(0,F(7,12),F(1,12))]]
for k,config in enumerate(configs):
    v=list(map(lambda t:vec(*t),config));w=replace(v)
    ck('294',w==(vec(0,F(-4,3),F(2,3)) if k==0 else (0,0,-1,0)))
    for s in [F(1,3),F(1),F(2),F(5)]:
        for tx,ty in product(range(-2,3),repeat=2):
            v=[vec(s*x+tx,s*y+ty,s*r) for x,y,r in config];w=replace(v)
            for i,j in product(range(4),repeat=2):ck('294',B(v[i],v[j])==(1 if i==j else -1))
            ck('294',B(w,w)==1);ck('294',w!=v[3]);ck('294',replace(v[:3]+[w])==v[3]);ck('294',all(B(w,u)==-1 for u in v[:3]))
# Signed inversive distance and exact inversion involution.
def inv(c,k):
    x,y,r=c;d=x*x+y*y-r*r;return tuple(k*k*a/d for a in c)
def I(a,b):
    x,y,r=a;u,v,s=b;return ((x-u)**2+(y-v)**2-r*r-s*s)/(2*r*s)
a=tuple(map(F,(2,0,1)));b=(F(0),F(0),F(1,2));ck('295',inv(a,F(1))==(F(2,3),0,F(1,3)));ck('295',inv(b,F(1))==(0,0,-2));ck('295',I(a,b)==I(inv(a,F(1)),inv(b,F(1)))==F(11,4))
rng=Random(197)
for _ in range(1500):
    a=tuple(F(rng.randint(-6,6),rng.randint(1,4)) for _ in range(3));b=tuple(F(rng.randint(-6,6),rng.randint(1,4)) for _ in range(3));k=F(rng.randint(1,4))
    if any(c[2]==0 or c[0]**2+c[1]**2==c[2]**2 for c in (a,b)):continue
    A,B1=inv(a,k),inv(b,k);ck('295',I(a,b)==I(A,B1));ck('295',inv(A,k)==a);ck('295',inv(B1,k)==b)
# Spiral similarity: orthogonal rays give exact rational center and circle equations.
for a,b,c,d in product([-3,-1,1,2,4],repeat=4):
    if a==b or c==d:continue
    q=F(d-c,b-a);den=1+q*q;M=( -q*(c-q*a)/den,(c-q*a)/den );x,y=M
    ck('296',x*x+y*y==a*x+c*y);ck('296',x*x+y*y==b*x+d*y)
    ck('296',x==-q*y); # sign: (1-iq)M=i(c-qa), real equation x+qy=0
    ck('296',(M==(0,0))==(a*d==b*c))
# Petr polygon direct operator and independent Fourier expression.
def step(z,k):
    n=len(z);return [(a+b)/2+1j*(b-a)/(2*tan(pi*k/n)) for a,b in zip(z,z[1:]+z[:1])]
z=[0j,4+0j,3+3j,2j];z1=step(z,2);z2=step(z1,3)
for a,b in zip(z1,[2,3.5+1.5j,1.5+2.5j,1j]):eq('297',a,b)
for a,b in zip(z2,[3.5,3+3j,2.5j,.5-.5j]):eq('297',a,b)
eq('297',sum(z2)/4,1.75+1.25j);eq('297',abs(z2[1]-z2[0]),sqrt(37)/2)
for n in range(3,21):
    for _ in range(12):
        z=[complex(rng.randint(-5,5),rng.randint(-5,5)) for _ in range(n)];om=exp(2j*pi/n);g=sum(z)/n;c1=sum(a*om**(-j) for j,a in enumerate(z))/n
        out=z[:];ks=list(range(2,n));rng.shuffle(ks)
        for k in ks:out=step(out,k)
        for j,a in enumerate(out):eq('297',a,g+exp(1j*(n-2)*pi/n)*c1*om**j)
        eq('297',sum(out)/n,g)
# Tangential polygon Jensen and explicit stability bound (positive half angles).
for n in range(3,31):
    mu=pi/n;cn=(mu/cos(mu)**2-tan(mu))/mu**2
    ck('298',cn>0)
    for _ in range(50):
        vals=[rng.uniform(.5,1.5) for _ in range(n)];t=[pi*a/sum(vals) for a in vals]
        if max(t)>=pi/2:continue
        L=2*sum(map(tan,t));base=2*n*tan(mu);bound=2*cn*sum((a-mu)**2 for a in t)
        ck('298',L+1e-10>=base+bound)
        for a in t:ck('298',tan(a)-tan(mu)-(a-mu)/cos(mu)**2+1e-10>=cn*(a-mu)**2)
    r=1.6;eq('298',r*(2*n*r*tan(mu))/2,n*r*r*tan(mu))
print(dict(counts),'total',sum(counts.values()),'max_normalized_residual',maxerr)
