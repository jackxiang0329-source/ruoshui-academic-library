"""Finite numerical regressions for the Brownian bridge maximum; not interval certification."""
import mpmath as m
from itertools import product
m.mp.dps=50
counts={}
maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-35')); maxerr=max(maxerr,e)
def F(a):
    if a<=0: return m.mpf(0)
    if a<m.mpf('.8'):
        return m.sqrt(2*m.pi)/a*m.fsum(m.exp(-(2*j+1)**2*m.pi**2/(8*a*a)) for j in range(12))
    return 1-m.fsum(2*(-1)**(k-1)*m.exp(-2*k*k*a*a) for k in range(1,20))
for a in map(m.mpf,('.3','.5','.8','1','1.5','2')):
    H=m.sqrt(2*m.pi)/a*m.fsum(m.exp(-(2*j+1)**2*m.pi**2/(8*a*a)) for j in range(25))
    I=1+2*m.fsum((-1)**k*m.exp(-2*k*k*a*a) for k in range(1,40))
    equal('heat versus image',H,I)
    for N in (1,2,4):
        S=2*m.fsum((-1)**(k-1)*m.exp(-2*k*k*a*a) for k in range(1,N+1))
        R=1-I-S
        check('alternating tail bracket',-m.mpf('1e-45')<=(-1)**N*R<=2*m.exp(-2*(N+1)**2*a*a)+m.mpf('1e-45'))
        HN=m.sqrt(2*m.pi)/a*m.fsum(m.exp(-(2*j+1)**2*m.pi**2/(8*a*a)) for j in range(N))
        first=m.sqrt(2*m.pi)/a*m.exp(-(2*N+1)**2*m.pi**2/(8*a*a))
        ratio=m.exp(-m.pi**2*(N+1)/(a*a))
        check('positive heat tail bracket',first-m.mpf('1e-45')<=H-HN<=first/(1-ratio)+m.mpf('1e-45'))
def L(s):
    if not s: return m.mpf(1)
    z=m.pi*m.sqrt(s/2)
    return z/m.sinh(z)
for c in map(m.mpf,('1.9','1.99','1.999','1.9999')):
    delta=2-c
    check('critical finite part',abs(L(-c)-4/delta+m.mpf('1.5'))<delta)
for p in map(m.mpf,('1','2','3','4')):
    val=p*m.quad(lambda a:a**(-p-1)*F(a),[0,m.mpf('.8'),1,2,m.inf])
    ref=p*m.sqrt(2*m.pi)/2*m.gamma((p+1)/2)*(8/m.pi**2)**((p+1)/2)*(1-2**(-p-1))*m.zeta(p+1)
    equal('negative moment quadrature',val,ref)
for s in (m.mpf('0'),m.mpf('.5'),m.mpf('2'),m.mpf('-1'),m.mpc('1','.5'),m.mpc('-1','2')):
    if not s: continue
    def surv(u):
        if u< m.mpf('.64'): return 1-F(m.sqrt(u))
        return 2*m.fsum((-1)**(k-1)*m.exp(-2*k*k*u) for k in range(1,20))
    val=1-s*m.quad(lambda u:m.exp(-s*u)*surv(u),[0,m.mpf('.64'),2,m.inf])
    equal('complex Laplace quadrature',val,L(s))
for k in (1,2,3,5):
    h=m.mpf('1e-15'); s0=-2*k*k
    check('Laplace residue',abs(h*L(s0+h)-4*(-1)**(k+1)*k*k)<m.mpf('1e-12'))
for N,t in product((1,3,10,50),map(m.mpf,('.1','1','10','100'))):
    v=m.zeta(4,N+1)/4
    # Infinite tail log transform from full product minus its finite prefix.
    logtail=m.log(L(t))+m.fsum(m.log1p(t/(2*k*k)) for k in range(1,N+1))+t*m.zeta(2,N+1)/2
    check('lower tail log bound',-m.mpf('1e-45')<=logtail<=t*t*v/2+m.mpf('1e-45'))
    check('centered mean-square tail',v<1/(12*m.mpf(N)**3))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
