from fractions import Fraction as F
from collections import defaultdict, Counter
from math import log, isclose

def law(b,N,p):
    d={0:F(1)}
    for _ in range(N):
        d={b*x+j:w*(p if j else 1-p) for x,w in d.items() for j in (0,b-1)}
    return d

def diff(b,N,p,q):
    d=defaultdict(F)
    for x,w in law(b,N,p).items():
        for y,v in law(b,N,q).items(): d[x-y]+=w*v
    return d

def cross(b,N,p,q,s):
    r=1/b; d=diff(b,N,p,q); den=b**N
    return sum(float(w)*(float(p*(1-q))*(1-r+r*x/den)**(-s)+float((1-p)*q)*(1-r-r*x/den)**(-s)) for x,w in d.items())

counts=Counter(); maxerr=0
for b in (3,4,5):
    for p,q in [(F(1,3),F(2,3)),(F(1,4),F(1,4)),(F(1,2),F(1,2))]:
        N=5; A=p*q+(1-p)*(1-q); d=diff(b,N,p,q); den=b**N
        for s in (-.4,.2,.7):
            direct=sum(float(w)*abs(x/den)**(-s) for x,w in d.items() if x)
            grouped=sum((float(A)*b**s)**k*cross(b,N-k-1,p,q,s) for k in range(N))
            err=abs(direct-grouped); maxerr=max(maxerr,err); assert err<1e-11; counts['finite cross energy']+=1
        direct=sum(-float(w)*log(abs(x/den)) for x,w in d.items() if x)
        grouped=0.
        for k in range(N):
            m=N-k-1; r=1/b; dd=diff(b,m,p,q)
            logcross=sum(float(w)*(-float(p*(1-q))*log(1-r+r*x/b**m)-float((1-p)*q)*log(1-r-r*x/b**m)) for x,w in dd.items())
            grouped+=float(A)**k*(float(1-A)*k*log(b)+logcross)
        err=abs(direct-grouped);maxerr=max(maxerr,err);assert err<1e-11;counts['finite log energy']+=1
        prev=diff(b,N-1,p,q)
        for eps in (F(1,2*b),F(1,b*b),F(1,2*b**3)):
            lhs=sum(w for x,w in d.items() if abs(F(x,den))<=eps)
            rhs=A*sum(w for x,w in prev.items() if abs(F(x,b**(N-1)))<=b*eps)
            assert lhs==rhs;counts['exact small ball']+=1
        if b>3:
            for k in (1,2,3):
                u=F(1,b**k);v=F(b-2,b**k)/2+u/2
                # both in scaled plateau [r^k, (1-2r)r^(k-1))
                lhs=sum(w for x,w in d.items() if abs(F(x,den))<=u)
                rhs=sum(w for x,w in d.items() if abs(F(x,den))<=v)
                assert lhs==rhs==A**k;counts['exact plateau']+=1
print(dict(counts), 'total',sum(counts.values()), 'max float absolute error',maxerr)
