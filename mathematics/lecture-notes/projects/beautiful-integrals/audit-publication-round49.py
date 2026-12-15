"""Exact continuous Hahn norms and nonuniform-grid inverse certificates."""
from fractions import Fraction as F
from math import factorial, prod
from itertools import product


def rf(x,n):
    return prod((x+j for j in range(n)),start=F(1))


def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): c[j+k]+=x*y
    return c


def pol(a,b,n):
    # p_n(t)=i^n Q_n(it), with Q_n a real rational polynomial.
    S=2*(a+b); q=[F(0)]*(n+1); r=[F(1)]
    for k in range(n+1):
        c=rf(-n,k)*rf(n+S-1,k)/(rf(2*a,k)*rf(a+b,k)*factorial(k))
        for j,v in enumerate(r): q[j]+=c*v
        r=mul(r,[a+k,F(1)])
    return [v*rf(2*a,n)*rf(a+b,n)/factorial(n) for v in q]


def moments(a,b,K):
    S=2*(a+b); u=[F(1)]; r=[F(1)]
    for k in range(1,K+1):
        r=mul(r,[(a+k-1)**2,F(1)])
        u.append(rf(2*a,2*k)*rf(a+b,k)**2/rf(S,2*k)-sum(r[j]*u[j] for j in range(k)))
    return u


norms=0
for a,b in product([F(1,8),F(1,4),F(1,2),F(1),F(5,3),F(3)],repeat=2):
    S=2*(a+b); u=moments(a,b,5); q=[pol(a,b,n) for n in range(6)]
    for n in range(6):
        L=rf(n+S-1,n)/factorial(n)
        assert q[n][-1]==(-1)**n*L
        for m in range(n+1):
            r=mul(q[n],q[m]); v=sum(r[2*j]*(-1)**j*u[j] for j in range(len(r[::2])))
            want=F(0) if m<n else (-1)**n*L*rf(2*a,n)*rf(2*b,n)*rf(a+b,n)**2/rf(S,2*n)
            assert v==want,(a,b,n,m,v,want)
            norms+=1
        norms+=1


def calls(x,p):
    return [sum(p[k]*(x[k]-t) for k in range(j+1,len(x))) for j,t in enumerate(x)]


def transport(x,p,q):
    return sum((x[j+1]-x[j])*abs(sum(p[:j+1])-sum(q[:j+1])) for j in range(len(x)-1))


grid=0
for N,power in product(range(1,21),(1,2,3)):
    x=[F(j,N)**power for j in range(N+1)]; h=[v-u for u,v in zip(x,x[1:])]
    eta=min(h)/F(16*(N+1)); p=[F(1,N+1)]*(N+1); c=calls(x,p)
    d=[v+(-1)**j*eta if j<N else v for j,v in enumerate(c)]
    s=[(d[j+1]-d[j])/h[j] for j in range(N)]
    q=[1+s[0]]+[s[j]-s[j-1] for j in range(1,N)]+[-s[-1]]
    assert sum(q)==1 and min(q)>=0
    assert calls(x,q)==d
    assert transport(x,p,q)==(2*N-1)*eta
    # Same admissible midpoint observation for two opposite perturbations.
    r=[2*v-w for v,w in zip(p,q)]
    assert sum(r)==1 and min(r)>=0
    assert all((v+w)/2==z for v,w,z in zip(calls(x,q),calls(x,r),c))
    assert transport(x,q,r)==2*(2*N-1)*eta
    grid+=6
print(f'Hahn exact norm/orthogonality assertions: {norms}; nonuniform grid assertions: {grid}; total: {norms+grid}')
