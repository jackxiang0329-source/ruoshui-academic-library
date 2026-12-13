from collections import Counter
from fractions import Fraction as F
from math import comb, log, log1p

def points(b,N):
    p=[0]
    for _ in range(N):
        p=[b*x+j for x in p for j in (0,b-1)]
    return p

def differences(b,N):
    p=points(b,N)
    return Counter(x-y for x in p for y in p)

def moments(b,K):
    r=F(1,b); v=[F(1)]
    for k in range(1,K+1):
        v.append(sum(F(comb(2*k,2*j),2)*r**(2*j)*(1-r)**(2*k-2*j)*v[j] for j in range(k))/(1-r**(2*k)))
    return v

checks=Counter(); maxratio=0.
for b in (3,4,5):
    N=8; r=1/b; den=b**N; d=differences(b,N); prev=differences(b,N-1)
    prob=4**N; v=moments(b,4)
    for k in range(1,5):
        finite=sum(F(w,prob)*F(x,den)**(2*k) for x,w in d.items())
        assert abs(finite-v[k]) <= 2*k*F(1,b)**N
        checks['even moments with coupling bound']+=1
    for s in (.2,.4,-.5):
        direct=sum(w/prob*abs(x/den)**(-s) for x,w in d.items() if x)
        group=0.
        for k in range(N):
            m=N-k-1; law=differences(b,m); scale=b**m
            C=sum(w/4**m*(1-r+r*x/scale)**(-s) for x,w in law.items())
            group += .5*(r**(-s)/2)**k*C
        assert abs(direct-group)<1e-11*max(1,abs(direct))
        checks['finite off-diagonal energy']+=1
        t=r/(1-r); approx=0.; coeff=1.
        for j in range(41):
            if j%2==0:
                mu=sum(w/prob*(x/den)**j for x,w in d.items())
                approx+=coeff*t**j*mu
            coeff*= (s+j)/(j+1)
        approx*=(1-r)**(-s)
        cross=sum(w/prob*(1-r+r*x/den)**(-s) for x,w in d.items())
        assert abs(cross-approx)<1e-11
        checks['cross moment series']+=1
    for eps in (F(1,2*b),F(1,b*b),F(1,3*b**3)):
        a=sum(w for x,w in d.items() if abs(F(x,den))<=eps)*F(1,prob)
        c=sum(w for x,w in prev.items() if abs(F(x,b**(N-1)))<=b*eps)*F(1,4**(N-1))
        assert a==c/2
        checks['small ball recursion']+=1
    t=r/(1-r)
    cross=sum(w/prob*log(1-r+r*x/den) for x,w in d.items())
    approx=log1p(-r)-sum(t**(2*j)/(2*j)*sum(w/prob*(x/den)**(2*j) for x,w in d.items()) for j in range(1,21))
    assert abs(cross-approx)<1e-11
    checks['cross logarithmic series']+=1
print(dict(checks)); print('total',sum(checks.values()))
