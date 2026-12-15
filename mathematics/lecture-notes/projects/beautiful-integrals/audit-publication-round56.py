"""Rational Chebyshev lower bounds and q-zeta first-order limits."""
from fractions import Fraction as F
from math import comb, prod, exp, expm1, fsum
import mpmath as mp


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


def poly(n):
    a,b=[1],[1,-1]
    for j in range(1,n):
        c=mul(b,[2,-2]); d=mul(a,[1,2,1])
        a,b=b,[x-y for x,y in zip(c,d)]
    return [v-comb(n,j) for j,v in enumerate(b)]


rational=0
for n in range(1,25):
    m=2*n
    xs=[F(1,2)+F(i,2*(m-1)) for i in range(m)]
    P=poly(n)
    def numerator(t): return sum(c*t**j for j,c in enumerate(P))
    weights=[numerator(-1/x)/prod(1-y/x for j,y in enumerate(xs) if j!=i) for i,x in enumerate(xs)]
    assert sum(weights)==0
    assert sum(abs(w) for w in weights)<=128**m
    rational+=2
    for t in (F(0),F(1,100),F(1,3),F(1),F(3),F(100)):
        v=sum(w/(1+x*t) for w,x in zip(weights,xs))
        assert v==numerator(t)/prod(1+x*t for x in xs)
        assert abs(v)<=2
        rational+=2
    H=[F(1)]+[F(0)]*min(n,5)
    for x in xs:
        for k in range(1,len(H)): H[k]-=x*H[k-1]
    for k in range(1,len(H)):
        moment=sum(w*x**k for w,x in zip(weights,xs))
        assert moment==(-1)**k*sum(P[j]*H[k-j] for j in range(k+1))
        rational+=1
    if n>=2:
        assert sum(w*x for w,x in zip(weights,xs))==2*n*n
        rational+=1

qchecks=0
for s in range(2,9):
    z=float(mp.zeta(s))
    limit=-z-0.5 if s==2 else (1-s/2)*float(mp.zeta(s-1))-s*z/2
    errors=[]
    for h in (1/64,1/128,1/256,1/512,1/1024):
        # Sum the defining positive series; omitted tail is exponentially small.
        qz=fsum(((-expm1(-h))/(-expm1(-h*j)))**s*exp(-h*j*(s-1)) for j in range(1,int(45/h)+1))
        errors.append(abs((qz-z)/h-limit))
        assert errors[-1]<0.4
        qchecks+=1
    assert all(a>b for a,b in zip(errors,errors[1:]))
    assert errors[-1]<0.04
    qchecks+=2
print(f'Exact rational lower bound checks: {rational}; q-zeta first-order checks: {qchecks}; total: {rational+qchecks}')
