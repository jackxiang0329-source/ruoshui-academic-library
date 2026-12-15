"""Finite numerical checks for torus determinant corrections, not interval certification."""
import mpmath as m
from itertools import product
m.mp.dps=50
counts={}; maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-35')); maxerr=max(maxerr,e)
def modes(N): return [2*m.asinh(m.sin(m.pi*k/N)) for k in range(1,N)]
def logdet0(N,M):
    u=modes(N)
    return 2*m.log(M)+M*m.fsum(u)+2*m.fsum(m.log1p(-m.exp(-M*x)) for x in u)
def aseq(N,M): return [1/m.sinh(M*x/2)**2 for x in modes(N)]
for N,M in ((3,4),(4,4),(5,7),(7,3)):
    lam=[4*(m.sin(m.pi*k/N)**2+m.sin(m.pi*l/M)**2) for k in range(N) for l in range(M) if k or l]
    gap=4*m.sin(m.pi/max(N,M))**2
    equal('spectral gap',min(lam),gap)
    equal('zero mode product',m.fsum(m.log(x) for x in lam),logdet0(N,M))
    sig=m.fsum(1/x for x in lam)
    for t in map(m.mpf,('.001','.1','2')):
        R=m.fsum(m.log1p(t/x) for x in lam)
        check('mass log bounds',t*sig/(1+t/gap)<=R<=t*sig)
    for phi in map(m.mpf,('.001','.7','2','3.14')):
        y=m.sin(phi/2)**2
        actual=m.fsum(m.log(4*(m.sin(m.pi*k/N)**2+m.sin((2*m.pi*l+phi)/(2*M))**2)) for k in range(N) for l in range(M))
        ref=logdet0(N,M)-2*m.log(M)+m.log(4*y)+m.fsum(m.log1p(y*a) for a in aseq(N,M))
        equal('twist finite spectrum',actual,ref)
for N,M in ((3,4),(5,7),(9,3)):
    aa=aseq(N,M); A=m.fsum(aa); B=m.fsum(a*a for a in aa)
    for y in map(m.mpf,('0','.001','.2','1')):
        L=m.fsum(m.log1p(a*y) for a in aa)
        check('phase quadratic remainder',-m.mpf('1e-45')<=y*A-L<=y*y*B/2+m.mpf('1e-45'))
for r,J,y in product(map(m.mpf,('.5','1','2')),(1,3,8),map(m.mpf,('0','.2','1'))):
    q=m.exp(-2*m.pi*r)
    S=2*m.fsum(m.log1p(y/m.sinh(m.pi*r*j)**2) for j in range(1,J+1))
    R=2*m.fsum(m.log1p(y/m.sinh(m.pi*r*j)**2) for j in range(J+1,J+100))
    check('infinite phase product tail',0<=R<=8*y*q**(J+1)/((1-q)*(1-q**(J+1))**2))
for r in map(m.mpf,('.5','1','2')):
    q=m.exp(-2*m.pi*r)
    eta=-m.pi*r/12+m.fsum(m.log1p(-q**j) for j in range(1,100))
    C=-m.pi**3*r/90*(1+240*m.fsum(j**3*q**j/(1-q**j) for j in range(1,100)))
    for N in (16,32,64,128):
        M=int(r*N)
        err=logdet0(N,M)-4*m.catalan/m.pi*N*M-2*m.log(M)-4*eta-C/N**2
        check('fourth order residual finite samples',abs(err)*N**4<1000)
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
