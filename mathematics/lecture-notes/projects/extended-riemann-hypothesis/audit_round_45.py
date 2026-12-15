from fractions import Fraction as F
from itertools import product
from math import comb, log
from random import Random
rng=Random(45)
c=dict(types=0, cutoff=0, monoid=0, batching=0, norms=0)
for l in range(1,101):
    for i in range(l+1):
        assert comb(l,i)<=2**l
        c['types']+=1
for N in range(3,31):
    M=N+10
    for a in range(101):
        x=F(a,100); d=-1+(N-1)*x; y=M+1+(N-M-6)*x
        assert d+F(1,4)<N-1 and y-F(1,4)>N-10
        if x==0: assert d+F(1,4)<0 and y-F(1,4)>M
        if x==1: assert d-y-F(1,2)==F(5,2)
        c['cutoff']+=1
for n1,n2 in product(range(151),repeat=2):
    if 3*n1<5*n2: continue
    k,r=divmod(n2,3); t=n1-5*k-2*r
    assert t>=0 and (t+2*r+5*k,r+3*k)==(n1,n2)
    c['monoid']+=1
for _ in range(3000):
    ls=[rng.randrange(1,20) for _ in range(4)]; ns=[rng.randrange(1000) for _ in ls]
    rs=[rng.randrange(1,20) for _ in ls]; ks=[100*r for r in rs]
    L=sum(l*n for l,n in zip(ls,ns)); rate=sum((n//k)*log(r) for n,k,r in zip(ns,ks,rs))
    assert rate<=0.01*L+1e-12
    c['batching']+=1
for J,m in product(range(10,101),range(1,11)):
    a=m*(J-2)**2
    assert -(100-log(2))*a+J*J+2*J <= -10*J*J
    c['norms']+=1
print(c,'total:',sum(c.values()))
