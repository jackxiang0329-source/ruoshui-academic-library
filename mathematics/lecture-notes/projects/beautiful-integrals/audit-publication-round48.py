"""Sharp stop-loss inverse bounds and even moments of continuous Hahn weight."""
from fractions import Fraction as F
from itertools import product
from math import prod
import mpmath as mp


def rf(a,n):
    return prod((a+i for i in range(n)),start=F(1))


def polynomial(a,k):
    p=[F(1)]
    for i in range(k):
        q=[F(0)]*(len(p)+1)
        for j,v in enumerate(p):
            q[j]+=(a+i)**2*v
            q[j+1]+=v
        p=q
    return p


def moments(a,b,K):
    S=2*(a+b)
    u=[F(1)]
    for k in range(1,K+1):
        p=polynomial(a,k)
        rhs=rf(2*a,2*k)*rf(a+b,k)**2/rf(S,2*k)
        u.append(rhs-sum(p[j]*u[j] for j in range(k)))
    return u


exact=0
for a,b in product([F(i,3) for i in range(1,13)],repeat=2):
    S=2*(a+b); u=moments(a,b,6)
    assert u==moments(b,a,6)
    assert u[1]==a*b/(S+1)
    assert u[2]==a*b*(3*a*b+a+b)/((S+1)*(S+3))
    assert u[3]==a*b*(15*(a*b)**2+15*a*b*(a+b)+4*(a+b)**2+a+b)/((S+1)*(S+3)*(S+5))
    assert all(v>0 for v in u)
    exact+=5

mp.mp.dps=40
quad=0
for a,b in product([F(1,2),F(1),F(5,3)],repeat=2):
    A=mp.mpf(a.numerator)/a.denominator; B=mp.mpf(b.numerator)/b.denominator
    u=moments(a,b,3)
    integrals=[2*mp.quad(lambda t: t**(2*k)*abs(mp.gamma(A+1j*t)*mp.gamma(B+1j*t))**2,[0,1,4,12,mp.inf]) for k in range(4)]
    for k in range(1,4):
        want=mp.mpf(u[k].numerator)/u[k].denominator
        assert abs(integrals[k]/integrals[0]-want)<mp.mpf('1e-34')*max(1,abs(want))
        quad+=1

sharp=0
for N in range(1,101):
    delta=F(1,N*(2*N-1))
    e=[(-1)**j*delta for j in range(N)]+[F(0)]
    d=[N*(e[j+1]-e[j]) for j in range(N)]
    mass=[d[0]]+[d[j]-d[j-1] for j in range(1,N)]+[-d[-1]]
    p=[max(v,0) for v in mass]; q=[max(-v,0) for v in mass]
    assert sum(p)==sum(q)==1
    assert [sum((p[k]-q[k])*F(k-j,N) for k in range(j+1,N+1)) for j in range(N+1)]==e
    w=sum(map(abs,d))/N
    assert w==F(1,N)
    assert w*w/delta==F(2*N-1,N)
    for factor in (F(1,4),F(1,2),F(1)):
        eta=delta*factor/2
        # Mix both measures with the same Dirac mass; midpoint data hide both.
        pp=[factor*v+(1-factor if k==0 else 0) for k,v in enumerate(p)]
        qq=[factor*v+(1-factor if k==0 else 0) for k,v in enumerate(q)]
        errors=[sum((pp[k]-qq[k])*F(k-j,N) for k in range(j+1,N+1)) for j in range(N+1)]
        assert max(map(abs,errors))==2*eta
        assert sum(abs(sum(pp[:j+1])-sum(qq[:j+1])) for j in range(N))/N==2*(2*N-1)*eta
        sharp+=2
    sharp+=4
print(f'Hahn exact assertions: {exact}; direct quadrature: {quad}; sharp inverse examples: {sharp}; total: {exact+quad+sharp}')
