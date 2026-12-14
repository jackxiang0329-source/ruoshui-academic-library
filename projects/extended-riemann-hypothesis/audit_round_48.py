from fractions import Fraction as F
from itertools import product
from math import comb, ceil, log2, factorial
from random import Random
rng=Random(48)
c=dict(rank_one=0, recursion=0, gram=0, tail=0, lattice=0, entropy=0, types=0)
for D,m in product((2,4,6,10),range(1,6)):
    J=2**m; L=D**(m*m)
    for i,j in product(range(J),repeat=2):
        a=F(L)**(i-j); p=-a if i>j else 0; n=-a if i<j else 0
        assert a+p+n==int(i==j) and p%L==0 and abs(n)<=F(1,L)
        assert (n*D**(m*m*(J-1))).denominator==1
        c['rank_one']+=1
for n,h,b in product(range(1,9),range(0,101,5),range(1,61)):
    delta=F(1,7); R=ceil(4+F(4*h,n)+4/delta); r=ceil(F(b,R))
    assert h*(r-1)<F(n*b,4) and ceil(F(b,r))<=R
    c['recursion']+=1
# Enumerate all input signs and permutations for a two-bit input.
for _ in range(100):
    V=[[rng.randrange(-4,5) for i in range(4)] for j in range(3)]
    G=[[sum(row[i]*row[j] for row in V) for j in range(4)] for i in range(4)]
    H=[[0]*4 for _ in range(4)]
    for a,b,s0,s1,t0,t1 in product(range(2),range(2),(-1,1),(-1,1),(-1,1),(-1,1)):
        p=[(i^a)*2+(j^b) for i,j in product(range(2),repeat=2)]
        s=[x*y for x,y in product((s0,s1),(t0,t1))]
        for i,j in product(range(4),repeat=2): H[i][j]+=s[i]*s[j]*G[p[i]][p[j]]
    for i,j in product(range(4),repeat=2):
        assert H[i][j]==(16*sum(G[k][k] for k in range(4)) if i==j else 0)
        c['gram']+=1
for n,k,e in product(range(1,21),range(0,21),range(1,5)):
    if k>n: continue
    eps=F(e,10)
    s=sum(comb(n,j)*eps**j*(1+eps)**(n-j) for j in range(k+1,n+1))
    assert s<=F(1,2**k)*(1+3*eps)**n; c['tail']+=1
for B,Q,n in product(range(6),range(1,8),range(1,31)):
    u=(F(B,B+Q)+1)/2; j=(u*n).__floor__()+1
    if j<=n:
        assert j*Q-(n-j)*B>(u*Q-(1-u)*B)*n>0; c['lattice']+=1
H=lambda x,y: -sum(v*log2(v) for v in (x,y,1-x-y) if v>0)
for i,j in product(range(1,99),repeat=2):
    if i+j>=99: continue
    x,y=i/100,j/100; z=1-x-y
    assert H(x+.005,y)/(z-.005)>=H(x,y)/z-1e-12
    assert H(x,y+.005)/(z-.005)>=H(x,y)/z-1e-12
    c['entropy']+=1
for t in range(1,41):
    for a in range(t+1):
        for b in range(t-a+1):
            k=t-a-b; M=factorial(t)//(factorial(a)*factorial(b)*factorial(k))
            p=[F(v,t) for v in (a,b,k)]
            prob=M
            for x,j in zip(p,(a,b,k)): prob*=x**j
            assert prob<=1 and M<=3**t; c['types']+=1
print(c,'total:',sum(c.values()))
