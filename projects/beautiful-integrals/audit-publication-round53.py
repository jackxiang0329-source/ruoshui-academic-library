"""Endpoint Chebyshev moment recovery and projective maximum moments."""
from fractions import Fraction as F
from math import factorial, comb, prod
from itertools import product
import mpmath as mp


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


def cardinal(nodes,j):
    a=[1]
    for i,x in enumerate(nodes):
        if i!=j: a=mul(a,[-x/(nodes[j]-x),1/(nodes[j]-x)])
    return a

# Exact endpoint derivative of T_N(1+z) from its recurrence.
cheb=0
prev=[1]; cur=[1,1]
for N in range(1,65):
    for k in range(1,N+1):
        want=F(prod(N*N-j*j for j in range(k)),prod(2*j+1 for j in range(k)))
        assert factorial(k)*cur[k]==want
        cheb+=1
    nxt=mul(cur,[2,2])
    for j,v in enumerate(prev): nxt[j]-=v
    prev,cur=cur,nxt

# All increasing positive rational nodes have the same cardinal sign pattern.
signs=0
for N,power in product(range(1,13),(1,2,3)):
    nodes=[F(j,N)**power/2 for j in range(N+1)]
    for j in range(N+1):
        a=cardinal(nodes,j)
        for k in range(1,N+1):
            assert (-1)**(j+k)*a[k]>0
            signs+=1

mp.mp.dps=90
recovery=0
for N in (4,8,12,20,32):
    nodes=[(1-mp.cos(mp.pi*j/N))/4 for j in range(N+1)]
    poly=[cardinal(nodes,j) for j in range(N+1)]
    for k in range(1,min(4,N)+1):
        w=[(-1)**k*a[k] for a in poly]
        gain=mp.mpf(4)**k*prod(N*N-j*j for j in range(k))/(factorial(k)*prod(2*j+1 for j in range(k)))
        assert abs(sum(abs(v) for v in w)-gain)<mp.mpf('1e-55')*gain
        recovery+=1
        for xs,ps in [([mp.mpf(1)],[mp.mpf(1)]),([mp.mpf(1)/3,mp.mpf(3)/4],[mp.mpf(2)/5,mp.mpf(3)/5]),([mp.mpf(0),mp.mpf(1)],[mp.mpf(1)/2,mp.mpf(1)/2])]:
            s=[sum(p/(1+t*x) for x,p in zip(xs,ps)) for t in nodes]
            m=sum(p*x**k for x,p in zip(xs,ps))
            est=sum(a*b for a,b in zip(w,s))
            cap=gain*mp.mpf(2)**(-N-1)
            assert abs(est-m)<=cap
            eps=mp.mpf(2)**(-N)
            noisy=est+eps*sum(abs(v) for v in w[1:])
            assert abs(noisy-m)<=cap+eps*gain
            recovery+=2

# For a uniform simplex of dimension m-1, integrate the inclusion-exclusion tail.
# The first two moments also follow from the harmonic-number identities.
projective=0
for m in range(2,51):
    H=sum(F(1,j) for j in range(1,m+1))
    H2=sum(F(1,j*j) for j in range(1,m+1))
    for r in (1,2):
        s=sum(F((-1)**(j-1)*comb(m,j),j**r) for j in range(1,m+1))
        moment=F(factorial(r)*factorial(m-1),factorial(m+r-1))*s
        want=H/m if r==1 else (H*H+H2)/(m*(m+1))
        assert moment==want
        projective+=1
print(f'Chebyshev derivatives: {cheb}; cardinal signs: {signs}; high precision recovery: {recovery}; simplex maximum: {projective}; total: {cheb+signs+recovery+projective}')
