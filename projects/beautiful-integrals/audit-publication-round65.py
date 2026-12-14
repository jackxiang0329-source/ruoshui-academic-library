"""Exact finite-model checks for quantile, expectile and CRPS certificates."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

samples = list(combinations_with_replacement(range(4), 4))

def loss(xs, t, a):
    return sum(a*max(x-t, 0)+(1-a)*max(t-x, 0) for x in xs)/len(xs)

def expectile(xs, tau):
    for k in range(len(xs)+1):
        w = [1-tau if i<k else tau for i in range(len(xs))]
        e = sum(v*x for v,x in zip(w,xs))/sum(w)
        if (k==0 or xs[k-1]<=e) and (k==len(xs) or e<=xs[k]):
            return e
    raise AssertionError('no root')

quantile = expect = crps = 0
for xs, ys in product(samples, repeat=2):
    W1 = F(sum(abs(x-y) for x,y in zip(xs,ys)),4)
    delta = max(F(abs(sum(x<=t for x in xs)-sum(y<=t for y in ys)),4) for t in range(4))
    for k in (1,2,3):
        a=F(k,4); u=xs[k-1]; v=ys[k-1]
        gap=loss(ys,u,a)-loss(ys,v,a)
        assert 0<=gap<=min(W1,delta*abs(u-v))
        quantile+=1
    for tau in (F(1,4),F(1,2),F(3,4)):
        e=expectile(xs,tau); f=expectile(ys,tau)
        m=min(tau,1-tau); M=max(tau,1-tau)
        assert abs(e-f)<=M/m*W1
        expect+=1
for tau in (F(1,4),F(3,4)):
    for n in (4,8,16,32):
        xs=(0,)*n
        ys=(0,)*(n-1)+(1,) if tau>F(1,2) else (-1,)+(0,)*(n-1)
        m=min(tau,1-tau); M=max(tau,1-tau)
        assert abs(expectile(ys,tau)-expectile(xs,tau))*n==M/(m+(M-m)/n)
        expect+=1
for xs in samples:
    for y in range(4):
        C=[F(sum(x<=t for x in xs),4) for t in range(3)]
        I=[int(y<=t) for t in range(3)]
        K=[[min(a,b)-a*b for b in C] for a in C]
        Vg=sum((C[i]-I[i])*(C[j]-I[j])*K[i][j] for i,j in product(range(3),repeat=2))
        Vr=sum(v*v for row in K for v in row)
        h=lambda x,z:F(abs(x-y)+abs(z-y)-abs(x-z),2)
        theta=sum(h(x,z) for x,z in product(xs,repeat=2))/16
        g=lambda x:sum(h(x,z) for z in xs)/4-theta
        assert Vg==sum(g(x)**2 for x in xs)/4
        assert Vr==sum((h(x,z)-theta-g(x)-g(z))**2 for x,z in product(xs,repeat=2))/16
        crps+=2
        for n in (2,3,4):
            vals=[sum(h(a,b) for i,a in enumerate(s) for b in s[i+1:])/comb(n,2) for s in product(xs,repeat=n)]
            assert sum(vals)/len(vals)==theta
            assert sum((v-theta)**2 for v in vals)/len(vals)==4*Vg/n+2*Vr/(n*(n-1))
            crps+=2
print(f'Quantile: {quantile}; expectile: {expect}; CRPS: {crps}; total: {quantile+expect+crps}')
