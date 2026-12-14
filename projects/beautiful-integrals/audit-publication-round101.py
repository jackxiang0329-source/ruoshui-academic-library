"""Finite regression checks for Brownian bridge area; not interval certification."""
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
def phi(t): return t/2/m.sinh(t/2) if t else m.mpf(1)
def dens(x): return m.pi/(2*m.cosh(m.pi*x)**2)
def tail(j,N): return m.zeta(j,N+1)/(2*m.pi)**j
# Independent fourth moment of a finite sum of symmetric Laplace modes.
for N,L in product((0,1,5,20),(1,4,12)):
    v=m.mpf(0); f=m.mpf(0)
    for k in range(N+1,N+L+1):
        b=1/(2*m.pi*k); f+=24*b**4+6*v*2*b**2; v+=2*b**2
    equal('finite fourth moment recurrence',f,3*v*v+12*m.fsum((2*m.pi*k)**-4 for k in range(N+1,N+L+1)))
for N,t in product((1,3,10,50),map(m.mpf,('0','.1','1','5','20'))):
    L=-m.fsum(m.log1p((t/(2*m.pi*k))**2) for k in range(1,N+1))-m.log(phi(t))
    U=t*t*tail(2,N); B=t**4*tail(4,N)/2
    check('log tail refinement',-m.mpf('1e-45')<=U-L<=B+m.mpf('1e-45'))
for t in (m.mpf(0),m.mpf('.7'),m.mpf(5),m.mpc('1','2'),m.mpc('-2','-4')):
    f=lambda x:m.exp(1j*t*x)*dens(x)
    equal('complex Fourier integral',m.quad(f,[-m.inf,0,m.inf]),phi(t))
    for R in map(m.mpf,('.5','1','3')):
        B=4*m.pi*m.exp(-(2*m.pi-abs(m.im(t)))*R)/(2*m.pi-abs(m.im(t)))
        check('Fourier cutoff',abs(phi(t)-m.quad(f,[-R,0,R]))<=B)
for q in map(m.mpf,('-.75','-.5','-.1','0','.2','1','2','4','6')):
    # x=u^4 on (0,1), removing the worst endpoint singularity.
    val=2*(m.quad(lambda u:4*u**(4*q+3)*dens(u**4),[0,1])+m.quad(lambda x:x**q*dens(x),[1,m.inf]))
    equal('absolute moment density integral',val,2*m.gamma(q+1)*m.altzeta(q)/(2*m.pi)**q)
for p in map(m.mpf,('.25','.5','1','1.5','2','3')):
    # u=v^2 removes endpoint singularity of u^(2p)/sinh(u).
    val=2**(p+1)/m.gamma(p)*(m.quad(lambda v:2*v**(4*p+1)/m.sinh(v*v),[0,1])+m.quad(lambda u:u**(2*p)/m.sinh(u),[1,m.inf]))
    exact=2**(p+2)*m.gamma(2*p+1)/m.gamma(p)*(1-2**(-2*p-1))*m.zeta(2*p+1)
    equal('negative variance moment Mellin integral',val,exact)
equal('density at zero',2**m.mpf('2.5')*m.gamma(2)/m.gamma(m.mpf('.5'))*(1-m.mpf(2)**-2)*m.zeta(2)/m.sqrt(2*m.pi),m.pi/2)
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
