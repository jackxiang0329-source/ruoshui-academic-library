"""Independent quadrature and finite tail checks for ring Fourier coefficients."""
import mpmath as mp
from itertools import product
mp.mp.dps = 55
tol = mp.mpf('1e-40')
counts = {}
maxerr = mp.mpf(0)
def check(name, ok):
    assert ok, name
    counts[name] = counts.get(name, 0) + 1
def equal(name,a,b):
    global maxerr
    e=abs(a-b)/max(1,abs(b)); check(name,e<tol); maxerr=max(maxerr,e)
def C(s,n,q):
    return q**n*mp.rf(s,n)/mp.factorial(n)*mp.hyp2f1(s+n,s,n+1,q*q)
def angle(s,n,q):
    return mp.quad(lambda t:mp.cos(n*t)/((1-q)**2+4*q*mp.sin(t/2)**2)**s,[0,1-q,mp.pi/2,mp.pi])/mp.pi
for s,q,n in product(map(mp.mpf,('.25','.5','1','1.75','3')),map(mp.mpf,('.2','.6','.9')), (0,1,4)):
    v=C(s,n,q)
    equal('Fourier quadrature',v,angle(s,n,q))
    for J in (5,20,60):
        R=q*q*max(1,(s+n+J)/(n+J+1))*max(1,(s+J)/(J+1))
        if R>=1: continue
        A=lambda j:mp.rf(s,n+j)*mp.rf(s,j)*q**(n+2*j)/(mp.factorial(n+j)*mp.factorial(j))
        tail=v-mp.fsum(A(j) for j in range(J+1))
        check('hypergeometric tail',A(J+1)-tol<=tail<=A(J+1)/(1-R)+tol)
for s,q,n in product(map(mp.mpf,('.2','.5','.8')),map(mp.mpf,('.3','.7','.95')), (0,1,5,20,100)):
    v=C(s,n,q); L=q**n*mp.sin(mp.pi*s)/mp.pi*(1-q*q)**(-s)*mp.beta(n+s,1-s)
    check('Beta relative bound',0<1-v/L<=s*(1-s)*q*q/((1-q*q)*(n+1)))
    check('Beta adjacent ratio',0<C(s,n+1,q)/v<q)
# At s=1 the zero-mode difference is an exact geometric polynomial.
for q,n in product(map(mp.mpf,('.2','.8','.99','.9999')), (1,2,5,10)):
    D=C(1,0,q)-C(1,n,q)
    equal('Poisson difference',D,mp.fsum(q**j for j in range(n))/(1+q))
# Check convergence towards the second threshold coefficients, not a finite-error theorem.
for s,n in product(map(mp.mpf,('1.75','2','3')), (1,3,5)):
    target=n*n*mp.gamma(s-mp.mpf('1.5'))/(8*mp.sqrt(mp.pi)*mp.gamma(s))
    def err(delta):
        q=1-delta
        return abs(delta**(2*s-3)*(C(s,0,q)-C(s,n,q))/target-1)
    check('supercritical approach',err(mp.mpf('1e-5'))<err(mp.mpf('1e-3')))
    check('supercritical limit check',err(mp.mpf('1e-5'))<mp.mpf('.03'))
for n in (1,3,5):
    d=mp.mpf('1e-12'); q=1-d
    v=(C(mp.mpf('1.5'),0,q)-C(mp.mpf('1.5'),n,q))/mp.log(1/d)
    check('critical log check',abs(v/(n*n/(2*mp.pi))-1)<mp.mpf('.15'))
for a,b,z in [(1,2,0),(2,3,4),(1,1,mp.mpf('.1')),(1,mp.mpf('.99'),0)]:
    a,b,z=map(mp.mpf,(a,b,z)); R=mp.sqrt((a+b)**2+z*z); eps=mp.sqrt((a-b)**2+z*z)
    q=4*a*b/(R+eps)**2
    equal('stable q identity',1-q,2*eps/(R+eps))
    U=lambda n:mp.sqrt(q/(a*b))*C(mp.mpf('.5'),n,q)
    equal('elliptic mean',U(0),2/(mp.pi*R)*mp.ellipk(4*a*b/R**2))
    for N,t in product((0,3,12),map(mp.mpf,('0','.4','1.5','3'))):
        exact=1/mp.sqrt(eps**2+4*a*b*mp.sin(t/2)**2)
        partial=U(0)+2*mp.fsum(U(n)*mp.cos(n*t) for n in range(1,N+1))
        check('angular Fourier tail',abs(exact-partial)<2*U(N+1)/(1-q))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
