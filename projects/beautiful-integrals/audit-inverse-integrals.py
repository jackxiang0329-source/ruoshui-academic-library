from fractions import Fraction as Q
from math import comb, factorial, prod
from collections import Counter
C=Counter()
def ck(tag, ok):
    assert ok, tag
    C[tag]+=1
def call(x,p,t):
    return sum(w*max(Q(0),z-t) for z,w in zip(x,p))
def w1(x,p,y,q):
    g=sorted(set(x+y))
    return sum((b-a)*abs(sum(w for z,w in zip(x,p) if z<=a)-sum(w for z,w in zip(y,q) if z<=a)) for a,b in zip(g,g[1:]))
for n in range(2,9):
    x=[Q(j,n) for j in range(n+1)]
    p=[Q(j+1,sum(range(1,n+2))) for j in range(n+1)]
    q=p[::-1]
    for k in range(1,7):
        for h in [Q(1,10),Q(1,3),Q(2,3)]:
            S=lambda t:sum(w/(1+t*z) for z,w in zip(x,p))
            approx=sum((-1)**j*comb(k,j)*S(j*h) for j in range(k+1))/(factorial(k)*h**k)
            moment=sum(w*z**k for z,w in zip(x,p))
            exact=sum(w*z**k/prod(1+j*h*z for j in range(k+1)) for z,w in zip(x,p))
            ck('Stieltjes difference',approx==exact)
            ck('Stieltjes bias',0<=moment-approx<=h*k*(k+1)/2*sum(w*z**(k+1) for z,w in zip(x,p)))
    eps=max(abs(call(x,p,t)-call(x,q,t)) for t in x)
    dist=w1(x,p,x,q)
    for N in range(1,13):
        ck('stop-loss stability',dist<=2*N*eps+Q(2,N))
    for N in range(1,9):
        y=[Q(j,N) for j in range(N+1)]
        c=[call(x,p,t) for t in y]
        s=[N*(b-a) for a,b in zip(c,c[1:])]
        masses=[1+s[0]]+[b-a for a,b in zip(s,s[1:])]+[-s[-1]]
        ck('grid mass',sum(masses)==1 and min(masses)>=0)
        ck('grid mean',sum(z*w for z,w in zip(x,p))==sum(z*w for z,w in zip(y,masses)))
        ck('grid call',all(call(y,masses,t)==v for t,v in zip(y,c)))
        ck('grid transport',w1(x,p,y,masses)<=Q(1,2*N))
        for k in range(2,5):
            ck('grid convex spread',sum(w*z**k for z,w in zip(x,p))<=sum(w*z**k for z,w in zip(y,masses)))
for n in range(0,21):
    m=n+1; x=[Q(j,m) for j in range(m+1)]
    p=[Q(comb(m,j),2**n) if j%2==0 else Q(0) for j in range(m+1)]
    q=[Q(comb(m,j),2**n) if j%2 else Q(0) for j in range(m+1)]
    ck('parity mass',sum(p)==sum(q)==1)
    for k in range(n+1):
        ck('matched moments',sum((u-v)*z**k for z,u,v in zip(x,p,q))==0)
    ck('exact separation',w1(x,p,x,q)==Q(1,m))
print(dict(C)); print('TOTAL',sum(C.values()))
