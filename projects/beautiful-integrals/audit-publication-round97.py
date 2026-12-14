"""Finite high precision checks for Robin heat kernel and relative trace."""
import mpmath as mp
from itertools import product
mp.mp.dps=45
tol=mp.mpf('1e-32'); counts={}; maxerr=mp.mpf(0)
def check(name,ok):
    assert ok,name
    counts[name]=counts.get(name,0)+1
def equal(name,a,b):
    global maxerr
    e=abs(a-b)/max(1,abs(b)); check(name,e<tol); maxerr=max(maxerr,e)
def g(t,r):return mp.exp(-r*r/(4*t))/mp.sqrt(4*mp.pi*t)
def D(t,r,h):return 2*g(t,r)-h*mp.exp(h*r+h*h*t)*mp.erfc(r/(2*mp.sqrt(t))+h*mp.sqrt(t))
def T(t,h):return mp.exp(h*h*t)*mp.erfc(h*mp.sqrt(t))/2
for t,r,h in product(map(mp.mpf,('.2','1','3')),map(mp.mpf,('.3','2')),map(mp.mpf,('-2','-.5','0','.5','3'))):
    val=D(t,r,h)
    v=mp.quad(lambda u:mp.exp(-h*u)*(r+u)/t*g(t,r+u),[0,1,4,mp.inf])
    equal('positive mirror integral',val,v)
    check('mirror positivity',val>0)
    for j in (1,2,3):
        check('mirror derivative sign',(-1)**j*mp.diff(lambda z:D(t,r,z),h,j)>0)
    if h>0:
        check('Dirichlet bound',0<val<=g(t,r)/t*(r/h+1/h**2))
for t,h in product(map(mp.mpf,('.05','.5','2')),map(mp.mpf,('-2','-.5','0','.2','1','3'))):
    v=T(t,h)
    equal('trace Gaussian integral',v,mp.quad(lambda r:mp.exp(-h*r)*g(t,r),[0,1,4,mp.inf]))
    for j in range(4):
        check('trace derivative sign',(-1)**j*mp.diff(lambda z:T(t,z),h,j)>0)
    if h>0:
        for M in range(1,6):
            Q=sum((-2*h*mp.sqrt(t))**j*mp.gamma(mp.mpf(j+1)/2)/(2*mp.sqrt(mp.pi)*mp.factorial(j)) for j in range(M))
            B=(2*h*mp.sqrt(t))**M*mp.gamma(mp.mpf(M+1)/2)/(2*mp.sqrt(mp.pi)*mp.factorial(M))
            check('Taylor signed remainder',0<(-1)**M*(v-Q)<B)
for t,a in product(map(mp.mpf,('.1','1','5','20')),map(mp.mpf,('.3','1','2'))):
    z=a*a*t; v=T(t,a)
    equal('spectral integral',v,a/mp.pi*mp.quad(lambda k:mp.exp(-t*k*k)/(k*k+a*a),[0,1,mp.inf]))
    equal('bound state reflection',T(t,-a)+v,mp.exp(z))
    for M in range(1,6):
        Q=sum((-1)**j*mp.rf(mp.mpf('.5'),j)/z**j for j in range(M))
        check('spectral signed remainder',0<(-1)**M*(2*mp.sqrt(mp.pi*z)*v-Q)<mp.rf(mp.mpf('.5'),M)/z**M)
for a,b,k in [('.5','2','0'),('2','.5','0'),('0','2','1'),('-1','2','1.5'),('-2','-1','3'),('2','2','0')]:
    a,b,k=map(mp.mpf,(a,b,k)); ref=mp.log((k+b)/(k+a))
    # t=u^2 removes the small-time square-root singularity; use scaled erfc expressions.
    def scaled(u,h):
        z=h*u
        if z>10000:
            # DLMF 7.12.1: signed remainder bounded by the first omitted term.
            return mp.exp(-(k*u)**2)*sum((-1)**j*mp.rf(mp.mpf('.5'),j)/z**(2*j) for j in range(8))/(2*mp.sqrt(mp.pi)*z)
        return mp.exp((h*h-k*k)*u*u)*mp.erfc(z)/2
    def integrand(u):
        if u<mp.mpf('1e-8'):
            return mp.exp(-k*k*u*u)*sum(((-2*a)**j-(-2*b)**j)*u**(j-1)*mp.gamma(mp.mpf(j+1)/2)/(mp.sqrt(mp.pi)*mp.factorial(j)) for j in range(1,9))
        return 2*(scaled(u,a)-scaled(u,b))/u
    equal('relative heat log',mp.quad(integrand,[0,mp.mpf('1e-8'),1,4,mp.inf]),ref)
    def frullani(r):
        if not r:return b-a
        return mp.sign(b-a)*mp.exp(-(k+min(a,b))*r)*(-mp.expm1(-abs(b-a)*r))/r
    equal('Frullani integral',mp.quad(frullani,[0,1,mp.inf]),ref)
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
