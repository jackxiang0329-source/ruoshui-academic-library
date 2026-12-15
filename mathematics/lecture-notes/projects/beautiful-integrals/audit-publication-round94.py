"""Finite regression for lattice potential kernels and return probabilities."""
import mpmath as mp
from fractions import Fraction as F
from math import comb
from collections import Counter
mp.mp.dps=50
tol=mp.mpf('1e-35'); counts={}; maxerr=mp.mpf(0)
def check(name,ok):
    assert ok,name
    counts[name]=counts.get(name,0)+1
def equal(name,a,b):
    global maxerr
    err=abs(a-b)/max(1,abs(b)); check(name,err<tol); maxerr=max(maxerr,err)
def numerator(t,k,q,j):
    # Stable 1-cos(kt)*q**j, including the case j=0.
    z=q**j
    return (1-z)+2*z*mp.sin(k*t/2)**2
def A(m,n):
    k,j=abs(m+n),abs(m-n)
    def fun(t):
        if not t:return mp.mpf(j)
        s=mp.sin(t); q=mp.cos(t)/(1+s)
        return numerator(t,k,q,j)/s
    return 2/mp.pi*mp.quad(fun,[0,mp.pi/4,mp.pi/2])
def A_original(m,n):
    def fun(t):
        if not t:return mp.mpf(abs(n))
        w=2*mp.sin(t/2)**2; s=mp.sqrt(w*(2+w)); q=1/(1+w+s)
        return numerator(t,abs(m),q,abs(n))/s
    return 2/mp.pi*mp.quad(fun,[0,mp.pi/2,mp.pi])
vals={(m,n):A(m,n) for m in range(-4,5) for n in range(-4,5)}
for m in range(-3,4):
    for n in range(-3,4):
        v=vals[m,n]
        equal('independent reductions',v,A_original(m,n))
        equal('Poisson equation',sum(vals[m+i,n+j] for i,j in [(1,0),(-1,0),(0,1),(0,-1)])/4-v,int(m==n==0))
        check('positivity',v>0 if (m,n)!=(0,0) else abs(v)<tol)
for n in range(1,9):
    equal('diagonal exact',A(n,n),4/mp.pi*sum(mp.mpf(1)/(2*j-1) for j in range(1,n+1)))
# Exact path counts, then a certified geometric truncation bound on the Abel sum.
walk=Counter({(0,0):1}); points=[(1,0),(1,1),(2,0),(2,1),(3,2)]; ds={v:[] for v in points}
for k in range(81):
    for v in points:ds[v].append(F(walk[0,0]-walk[v],4**k))
    nxt=Counter()
    for (m,n),c in walk.items():
        for i,j in [(1,0),(-1,0),(0,1),(0,-1)]:nxt[m+i,n+j]+=c
    walk=nxt
for v in points:
    for raw in ('.5','.7','.9','.95'):
        r=mp.mpf(raw); delta=1-r
        ar=sum(mp.mpf(f.numerator)/f.denominator*r**k for k,f in enumerate(ds[v]))
        B=mp.pi**3*(v[0]**2+v[1]**2)*delta/(8*r)*mp.log1p(2*r/delta)
        check('Abel bound',abs(ar-vals[v])<=B+r**81/delta)
# Signed finite diagonal expansion from controlled digamma remainder.
for n in (1,2,3,5,10,30,100):
    v=4/mp.pi*sum(mp.mpf(1)/(2*j-1) for j in range(1,n+1))
    for M in range(1,5):
        S=2/mp.pi*mp.log(n)+(2*mp.euler+4*mp.log(2))/mp.pi
        for k in range(M):
            D=abs(mp.bernoulli(2*k+2))/(2*k+2)
            S+=4/mp.pi*(-1)**(k+1)*D*(mp.mpf(2)**(-2*k-2)-mp.mpf('.5'))/mp.mpf(n)**(2*k+2)
        C=abs(mp.bernoulli(2*M+2))/(2*M+2)
        check('signed diagonal remainder',0<(-1)**M*(v-S)<2*C/(mp.pi*mp.mpf(n)**(2*M+2)))
# Exact return coefficients and first-return renewal on a finite range.
for d in (1,2):
    p=[F(comb(2*n,n)**d, (2**(2*d))**n) for n in range(41)]
    f=[F(0)]
    for n in range(1,len(p)):
        f.append(p[n]-sum(f[j]*p[n-j] for j in range(1,n)))
        check('renewal positivity',f[n]>0 and sum(f)<=1)
    for raw in ('.1','.5','.8','.95','.99','.999'):
        r=mp.mpf(raw)
        g=1/mp.sqrt(1-r*r) if d==1 else 2/mp.pi*mp.ellipk(r*r)
        partial=sum(mp.mpf(z.numerator)/z.denominator*r**(2*n) for n,z in enumerate(p))
        check('return series bracket',partial-tol<=g<=partial+r**(2*len(p))/(1-r*r)+tol)
        if d==2:
            L=-mp.log1p(-r*r)/mp.pi
            check('logarithmic return bound',1+L-mp.pi/12<g<1+L)
            check('first return bound',0<1-1/g<1)
for n in range(1,81):
    b=mp.mpf(comb(2*n,n))/4**n
    check('Wallis coefficient',1/(mp.pi*(n+mp.mpf('.5')))<b*b<1/(mp.pi*n))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
