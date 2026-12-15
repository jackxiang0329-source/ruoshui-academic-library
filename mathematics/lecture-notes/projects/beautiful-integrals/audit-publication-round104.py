"""Finite regression checks for weighted Bessel Green operators."""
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
for a,e in product(map(m.mpf,('.5','1','2','4','7')),map(m.mpf,('.1','.4','.8'))):
    # The inner x integral is elementary; integrate the remaining r variable.
    val=m.quad(lambda r:r**(1-a)*r**a/a,[0,e])
    equal('trace cutoff',val,e**2/(2*a))
    g=lambda x: -m.log(x) if a==2 else (1-x**(2-a))/(2-a)
    # Independently integrate the diagonal of the difference kernel.
    val2=m.quad(lambda u:(g(e*u**4)-g(e))*(e*u**4)**(a-1)*4*e*u**3,[0,1])
    equal('diagonal cutoff',val2,e**2/(2*a))
for nu,z,N in product(map(m.mpf,('-.75','0','1.5','4')),(m.mpf('2'),m.mpc('3','2'),m.mpf('-8')),(5,12,25)):
    A=lambda n:(-z/4)**n/(m.factorial(n)*m.rf(nu+1,n))
    P=m.fsum(A(n) for n in range(N+1))
    q=abs(z)/(4*(N+2)*(nu+N+2))
    exact=m.hyp0f1(nu+1,-z/4)
    check('determinant series tail',q<1 and abs(exact-P)<=abs(A(N+1))/(1-q)+m.mpf('1e-45'))
for nu in map(m.mpf,('-.5','0','.5','1.5','3')):
    sig=[m.mpf(0),1/(4*(nu+1))]
    for n in range(2,10):
        sig.append(m.fsum(sig[j]*sig[n-j] for j in range(1,n))/(nu+n))
    j1=m.besseljzero(nu,1) if nu>=0 else m.pi/2
    for n in range(1,8):
        check('Rayleigh zero brackets',sig[n]**(-1/(2*m.mpf(n)))<j1<m.sqrt(sig[n]/sig[n+1]))
    for t,N in product(map(m.mpf,('0','.1','1','10')),(1,3,5)):
        R= m.besseli(nu+1,m.sqrt(t))/(2*m.sqrt(t)*m.besseli(nu,m.sqrt(t))) if t else sig[1]
        P=m.fsum((-t)**k*sig[k+1] for k in range(N))
        err=(-1)**N*(R-P)
        check('resolvent signed tail',-m.mpf('1e-45')<=err<=t**N*sig[N+1]+m.mpf('1e-45'))
        if t:
            lower=t**N*sig[N+1]/(1+t*sig[1])
            check('resolvent lower tail',err>=lower-m.mpf('1e-45'))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
