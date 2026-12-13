from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import mpmath as m
m.mp.dps=45
C=Counter(); worst=m.mpf(0)
def ck(tag,ok):
    assert ok,tag
    C[tag]+=1
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-32'),(tag,e)
    worst=max(worst,e); C[tag]+=1
# Powers x^(k/h) reduce to ordinary Chebyshev polynomials in x^(1/h).
for h in [2,3]:
    for n in range(1,6):
        ys=[(3-m.cos(m.pi*j/n))/2 for j in range(n+1)]
        xs=[y**h for y in ys]
        w=[m.fprod(-y/(x-y) for k,y in enumerate(ys) if k!=j) for j,x in enumerate(ys)]
        for k in range(n+1):eq('generalized moments',sum(wj*x**(m.mpf(k)/h) for wj,x in zip(w,xs)),int(k==0))
        ck('alternating weights',all((-1)**j*wj>0 for j,wj in enumerate(w)))
        eq('extremal norm',sum(map(abs,w)),abs(m.chebyt(n,-3)))
# Exact confluent moments on x_j=exp(j), exponents log(2), log(3).
def solve(A,b):
    A=[list(map(F,r))+[F(y)] for r,y in zip(A,b)]; n=len(A)
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j]); A[k],A[j]=A[j],A[k]
        p=A[j][j]; A[j]=[v/p for v in A[j]]
        for k in range(n):
            if k!=j:
                p=A[k][j]; A[k]=[x-p*y for x,y in zip(A[k],A[j])]
    return [r[-1] for r in A]
for r,s in product(range(1,4),repeat=2):
    n=r+s; js=range(n+1)
    A=[[1 for j in js]]+[[base**j*j**k for j in js] for base,d in [(2,r),(3,s)] for k in range(d)]
    w=solve(A,[1]+[0]*n)
    for row,target in zip(A,[1]+[0]*n):ck('exact confluent moments',sum(x*y for x,y in zip(row,w))==target)
    for base,d in [(2,r),(3,s)]:ck('first uncancelled log moment',sum(wj*base**j*j**d for j,wj in zip(js,w))!=0)
# Exact integer allocation compared to all positive compositions.
def comps(N,k):
    if k==1:
        yield (N,); return
    for i in range(1,N-k+2):
        for tail in comps(N-i,k-1):yield (i,)+tail
for ws in [(1,2),(3,1,4),(1,1,1),(2,3,5,7)]:
    k=len(ws); a=[F(w*w) for w in ws]
    for N in range(k,k+10):
        n=[1]*k
        for _ in range(N-k):
            j=max(range(k),key=lambda j:a[j]/(n[j]*(n[j]+1)));n[j]+=1
        v=lambda ns:sum(x/y for x,y in zip(a,ns))
        ck('greedy exact optimum',v(n)==min(map(v,comps(N,k))))
        ck('exchange certificate',N==k or max(a[j]/(n[j]*(n[j]+1)) for j in range(k))<=min(a[j]/((n[j]-1)*n[j]) for j in range(k) if n[j]>1))
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,14))
