"""Finite regression checks for twisted cycle and cylinder spectra."""
import mpmath as m
from itertools import product
from fractions import Fraction as F
m.mp.dps=50
counts={}; maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-35')); maxerr=max(maxerr,e)
for N,theta,u in product((3,5,12),map(m.mpf,('0','.7','3.14')),map(m.mpf,('.1','.8','2'))):
    q=m.exp(-N*u)
    for r in (0,1,N-1):
        alpha=[(2*m.pi*k+theta)/N for k in range(N)]
        R=m.fsum(m.exp(1j*r*x)/(2*m.cosh(u)-2*m.cos(x)) for x in alpha)/N
        C=(m.exp(-u*r)/(1-q*m.exp(-1j*theta))+m.exp(u*r)*q*m.exp(1j*theta)/(1-q*m.exp(1j*theta)))/(2*m.sinh(u))
        equal('mirror closed form',R,C)
        for M in (0,2,6):
            S=m.fsum(m.exp(1j*l*theta-u*abs(r-l*N)) for l in range(-M,M+1))/(2*m.sinh(u))
            B=m.cosh(u*r)*q**(M+1)/(m.sinh(u)*(1-q))
            check('mirror tail bound',abs(R-S)<=B+m.mpf('1e-45'))
for N,v,theta in product((3,10,30),map(m.mpf,('.2','1','5')),map(m.mpf,('0','.7','3'))):
    w=2*N*m.asinh(v/(2*N)); t=(v/N)**2
    D=m.fprod(t+2-2*m.cos((2*m.pi*k+theta)/N) for k in range(N))
    equal('finite determinant',D,2*(m.cosh(w)-m.cos(theta)))
    err=2*(m.cosh(v)-m.cosh(w))
    check('continuum determinant bounds',0<err<=v**3*m.sinh(v)/(12*N*N))
for N in (3,4,5,8,12,25):
    lam=[4*m.sin(m.pi*k/N)**2 for k in range(1,N)]
    s2=m.mpf((N*N-1)*(N*N+11))/720
    s3=m.mpf((N*N-1)*(2*N**4+23*N*N+191))/60480
    equal('sixth cosecant sum',m.fsum(x**-3 for x in lam),s3)
    for t in map(m.mpf,('.001','.1','1')):
        for r in (0,1,N-1):
            B=m.mpf(N*N-1)/(12*N)-m.mpf(r*(N-r))/(2*N)
            R=m.fsum(m.exp(2j*m.pi*k*r/N)/(lam[k-1]+t) for k in range(1,N))/N
            check('zero mode removed error',abs(R-B)<=t*s2/N)
        err=m.fsum(1/x-1/(x+t) for x in lam)
        check('trace signed error',0<err<t*s2)
for N in range(3,41):
    e1=F(N*N-1,12); e2=e1*F(N*N-4,30); e3=e2*F(N*N-9,56)
    check('exact Newton identity',e1**3-3*e1*e2+3*e3==F((N*N-1)*(2*N**4+23*N*N+191),60480))
# Check the endpoint Taylor coefficient independently by differentiation.
f=lambda x:2*m.asinh(m.sin(x/2))
equal('fifth endpoint derivative',m.diff(f,0,5),m.mpf(5)/4)
for N in (16,32,64,128,256):
    H=m.fsum(f(2*m.pi*k/N) for k in range(N))/N
    A=4*m.catalan/m.pi-m.pi/(3*N**2)-m.pi**3/(90*N**4)-m.pi**5/(378*N**6)
    # Finite asymptotic check, not a rigorous uniform error constant.
    check('cylinder sixth order remainder',abs(H-A)*N**8<10)
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
