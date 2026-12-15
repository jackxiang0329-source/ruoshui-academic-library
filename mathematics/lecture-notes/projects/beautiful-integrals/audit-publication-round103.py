"""Finite checks for Hurwitz zeta Fourier and correlation formulas."""
import mpmath as m
from itertools import product
m.mp.dps=40
counts={}; maxerr=m.mpf(0)
def check(k,ok):
    assert ok,k
    counts[k]=counts.get(k,0)+1
def equal(k,x,y):
    global maxerr
    e=abs(x-y)/max(1,abs(y)); check(k,e<m.mpf('1e-25')); maxerr=max(maxerr,e)
def A(s): return m.gamma(1-s)*(2*m.pi)**(s-1)
# For negative integers, use the independent Bernoulli polynomial formula.
for r,k in product((1,2,3,4),(-3,-1,1,2)):
    s=1-r
    v=m.quad(lambda x:-m.bernpoly(r,x)/r*m.exp(-2j*m.pi*k*x),[0,1])
    equal('Bernoulli Fourier',v,A(s)*m.mpf(abs(k))**(s-1)*m.exp(1j*m.sign(k)*m.pi*(s-1)/2))
for s,K in product((m.mpf('-.25'),m.mpf('-1'),m.mpc('-1','.5')),(1,3,10)):
    sigma=m.re(s)
    exact=2*abs(A(s))*m.cosh(m.pi*m.im(s)/2)*m.zeta(1-sigma,K+1)
    bound=2*abs(A(s))*m.cosh(m.pi*m.im(s)/2)*K**sigma/(-sigma)
    check('absolute Fourier tail',0<exact<bound)
# Distinct singularities, including s+t>1: split at the two singular points.
for s,t in ((m.mpf('.6'),m.mpf('.65')),(m.mpf('.4'),m.mpf('.75'))):
    # x=u^8/2 on each half; swap the two factors on the second half.
    def half(s,t):
        return m.quad(lambda u:4*u**7*m.zeta(s,u**8/2)*m.zeta(t,(1+u**8)/2),[0,1])
    val=half(s,t)+half(t,s)
    # Phase -1/2 yields an alternating eta series, evaluated by analytic continuation.
    ref=-2*A(s)*A(t)*m.cos(m.pi*(s-t)/2)*m.altzeta(2-s-t)
    equal('disjoint singularity correlation',val,ref)
C=m.euler+m.log(2*m.pi)
for K in (1,2,5,20,100):
    p=m.mpf(2); z=lambda q:m.zeta(q,K+1)
    R=((C*C+m.pi**2/4)*z(p)-2*C*m.diff(z,p)+m.diff(z,p,2))/(2*m.pi**2)
    g=lambda x:((C+m.log(x))**2+m.pi**2/4)/x
    B=lambda x:(g(x)+2*(C+m.log(x)+1)/x)/(2*m.pi**2)
    check('log Gamma spectral tail bounds',B(K+1)<R<B(K))
# Triple integral at negative integer parameters, exact polynomial quadrature vs polylog Mellin factors.
def T(s,t,u):
    return m.quad(lambda v:m.polylog(1-s,m.exp(-v))*m.polylog(1-t,m.exp(-v))*v**(-u),[0,1,5,m.inf])/m.gamma(1-u)
for s,t,u in ((-1,-1,-1),(-1,-2,-2),(-2,-2,-3)):
    a,b,c=s,t,u
    actual=m.quad(lambda x:-m.bernpoly(1-a,x)*m.bernpoly(1-b,x)*m.bernpoly(1-c,x)/((1-a)*(1-b)*(1-c)),[0,1])
    v=2*A(a)*A(b)*A(c)*sum(m.cos(m.pi*(x+y-z-1)/2)*T(x,y,z) for x,y,z in ((a,b,c),(a,c,b),(b,c,a)))
    equal('triple Bernoulli vs Mellin',actual,v)
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={m.mp.dps}; max normalized error={m.nstr(maxerr,12)}')
