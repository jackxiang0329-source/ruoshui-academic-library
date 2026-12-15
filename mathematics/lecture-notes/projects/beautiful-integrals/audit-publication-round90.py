"""Finite regression of shifted theta and Mellin truncation bounds."""
import mpmath as mp
from itertools import product
mp.mp.dps = 45
tol = mp.mpf('1e-32')
checks = 0
maxerr = mp.mpf(0)
def check(ok):
    global checks
    assert ok
    checks += 1
def equal(a,b):
    global maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err<tol,(a,b,err)
    maxerr=max(maxerr,err)
    check(True)
def center(a):
    return [x-mp.floor(x+mp.mpf('.5')) for x in a]
def theta(A,a,b,t,N):
    a=center(a); d=len(a)
    return mp.fsum(mp.exp(-mp.pi*t*mp.fsum(A[i,j]*(n[i]+a[i])*(n[j]+a[j]) for i in range(d) for j in range(d))+2j*mp.pi*mp.fsum(b[i]*(n[i]+a[i]) for i in range(d))) for n in product(range(-N,N+1),repeat=d))
def bound(c,d,N):
    S=1+2*mp.exp(-c/4)/(-mp.expm1(-2*c))
    return 2*d*S**(d-1)*mp.exp(-c*(N+mp.mpf('.5'))**2)/(-mp.expm1(-2*c*(N+1)))
for A,a,b in [(mp.matrix([[1]]),['0.3'],['0.4']),(mp.matrix([[2,0.5],[0.5,1]]),['0.2','-0.4'],['0.3','0.1'])]:
    a=list(map(mp.mpf,a)); b=list(map(mp.mpf,b)); d=len(a)
    inv=A**-1; D=1/mp.sqrt(mp.det(A)); phase=mp.exp(2j*mp.pi*mp.fsum(x*y for x,y in zip(a,b)))
    lam=min(mp.eigsy(A,eigvals_only=True))
    for t in map(mp.mpf,('0.5','1','2')):
        ref=theta(A,a,b,t,12)
        equal(ref,D*t**(-mp.mpf(d)/2)*phase*theta(inv,[-x for x in b],a,1/t,12))
        equal(ref,theta(A,[x+2 for x in a],b,t,12))
        equal(theta(A,a,[x+1 for x in b],t,12),mp.exp(2j*mp.pi*sum(a))*ref)
        for N in (0,1,2,4):
            check(abs(ref-theta(A,a,b,t,N))<=bound(mp.pi*t*lam,d,N)+tol)
# Independently evaluate one-dimensional Mellin tails by incomplete Gamma sums.
for lam,a,b in [(mp.mpf('1.2'),mp.mpf('.3'),mp.mpf('.4')),(mp.mpf('.8'),mp.mpf('.45'),mp.mpf('.35'))]:
    for scale,shift,twist in [(lam,a,b),(1/lam,-b,a)]:
        shift=center([shift])[0]
        rate=mp.pi*scale*shift**2
        terms=[(mp.pi*scale*(n+shift)**2,mp.exp(2j*mp.pi*twist*(n+shift))) for n in range(-12,13)]
        H=mp.fsum(mp.exp(-r) for r,p in terms)+bound(mp.pi*scale,1,12)
        for power in (mp.mpf('-.5'),mp.mpf('0'),mp.mpf('2.5')):
            q=max(0,power)
            for T in (max(1,2*q/rate),max(1,2*q/rate)+3):
                tail=mp.fsum(p*mp.gammainc(power+1,r*T,mp.inf)/r**(power+1) for r,p in terms)
                upper=2*H*T**q*mp.exp(-rate*(T-1))/rate
                check(abs(tail)<=upper+tol)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized error={mp.nstr(maxerr,10)}')
