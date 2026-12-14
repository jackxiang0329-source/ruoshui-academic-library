from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
counts=Counter()
def ck(k,v):
    assert v,k
    counts[k]+=1
def sq(a,b): return sum((x-y)**2 for x,y in zip(a,b))
def mean(p): return tuple(sum(x)/F(len(p)) for x in zip(*p))
hashes={'tverbergplane':'481483ea3706bc271146e886774136ef71b33479','kirszbraun':'1df3c478e02f9c787c359d3d863aa653fd305dac'}
for name,h in hashes.items():
    b=(root/'figures'/f'{name}.tex').read_bytes()
    ck('hash',sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==h)
A=[(0,2),(-2,-1),(2,-1)]; B=[(0,-2),(-1,1),(1,1)]; P=(0,0)
for a,b,c,d in product(range(-2,3),repeat=4):
    if a*d==b*c:continue
    for tx,ty in product([-1,0,1],repeat=2):
        def T(p):return (a*p[0]+b*p[1]+tx,c*p[0]+d*p[1]+ty)
        X,Y,Z=list(map(T,A)),list(map(T,B)),T(P)
        ck('299',len(set(X+Y+[Z]))==7)
        ck('299',mean(X)==Z);ck('299',mean(Y)==Z)
        # Tensor certificate with group masses 1/3, including singleton.
        sums=[tuple(sum(F(x,3*len(g)) for x in col) for col in zip(*[(x,y,1) for x,y in g])) for g in [X,Y,[Z]]]
        ck('299',sums[0]==sums[1]==sums[2])
# Each coordinate cluster in the sharpness example has only r-1 indices.
for r in range(2,31):
    for a in range(r):
        for b in range(r-a):
            c=r-1-a-b
            ck('299',a+b+c==r-1 and max(a,b,c)<r)
# A family of strict contractions with common equal-radius disk constraints.
for R in range(2,9):
    for u in range(1,R):
        for v in range(u+1,R+1):
            A=[(-R,0),(R,0),(0,R)];B=[(-u,0),(u,0),(0,v)];p=(0,0)
            q=(F(0),F(v*v-u*u,2*v));rho=F(v*v+u*u,2*v)
            w=(1-q[1]/v)/2;weights=[w,w,q[1]/v]
            ck('300',all(x>0 for x in weights) and sum(weights)==1)
            ck('300',tuple(sum(w*x for w,x in zip(weights,col)) for col in zip(*B))==q)
            for i,j in combinations(range(3),2):ck('300',sq(B[i],B[j])<=sq(A[i],A[j]))
            for a,b in zip(A,B):ck('300',sq(p,a)==R*R and sq(q,b)==rho*rho<=R*R)
            phi=rho*rho-R*R
            for x,y in product(range(-3,4),repeat=2):
                t=(F(x,2),F(y,2));vals=[sq(t,b)-R*R for b in B]
                ck('300',sum(w*z for w,z in zip(weights,vals))==phi+sq(t,q))
                ck('300',max(vals)>=phi+sq(t,q))
# Actual diagram R=2,u=3/2,v=2, all exact.
A=[(-2,0),(2,0),(0,2)];B=[(F(-3,2),0),(F(3,2),0),(0,2)];q=(0,F(7,16));weights=[F(25,64),F(25,64),F(7,32)]
ck('300',sum(weights)==1 and all(w>0 for w in weights))
ck('300',tuple(sum(w*x for w,x in zip(weights,col)) for col in zip(*B))==q)
for i,j in combinations(range(3),2):ck('300',sq(B[i],B[j])<=sq(A[i],A[j]))
for a,b in zip(A,B):ck('300',sq((0,0),a)==4 and sq(q,b)==F(625,256)<4)
ck('300',max(sq(q,b)-4 for b in B)==F(-399,256))
print(dict(counts),'total',sum(counts.values()))
