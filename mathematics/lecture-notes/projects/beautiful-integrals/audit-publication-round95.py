"""Exact Legendre moments and finite high-precision Beukers regressions."""
from fractions import Fraction as F
from math import comb, factorial, lcm
import mpmath as mp
mp.mp.dps = 100
tol = mp.mpf('1e-75')
counts = {}
maxerr = mp.mpf(0)
def check(name, ok):
    assert ok, name
    counts[name] = counts.get(name, 0) + 1
def equal(name, a, b):
    global maxerr
    err = abs(a-b)/max(1,abs(b))
    check(name, err < tol)
    maxerr = max(maxerr, err)
def mpq(q):
    return mp.mpf(q.numerator)/q.denominator
def coeff(n):
    return [(-1)**k*comb(n,k)*comb(n+k,k) for k in range(n+1)]
def moment(n,m):
    if m<n: return F(0)
    return F((-1)**n*factorial(m)**2,factorial(m-n)*factorial(m+n+1))
def logmoment(n,m):
    return -sum((F(c,(m+k+1)**2) for k,c in enumerate(coeff(n))),F(0))
def H(k,r):
    return sum((F(1,j**r) for j in range(1,k+1)),F(0))
def rationalpart(k,l,r):
    if k==l: return -r*H(k,r+1)
    return (H(l,r)-H(k,r))/F(l-k)
U=[]; V=[]
alpha=(mp.sqrt(5)-1)/2; beta=mp.sqrt(2)-1
for n in range(9):
    p=coeff(n); q=[(-1)**k*comb(n,k) for k in range(n+1)]
    for m in range(25):
        check('exact Legendre moments',sum((F(c,m+k+1) for k,c in enumerate(p)),F(0))==moment(n,m))
        if m>=n:
            D=sum((F(1,m-j) for j in range(n)),F(0))-sum((F(1,m+j) for j in range(1,n+2)),F(0))
            check('exact derivative moments',logmoment(n,m)==moment(n,m)*D)
    b=sum(p[k]*q[k] for k in range(n+1)); a=sum(c*c for c in p)
    r=-sum((p[k]*q[l]*rationalpart(k,l,1) for k in range(n+1) for l in range(n+1)),F(0))
    s=-sum((p[k]*p[l]*rationalpart(k,l,2) for k in range(n+1) for l in range(n+1)),F(0))
    d=lcm(*range(1,n+1)) if n else 1
    check('exact denominator', (d*d*r).denominator==1)
    check('exact denominator', (d**3*s).denominator==1)
    u=(-1)**n*(b*mp.zeta(2)-mpq(r)); v=2*a*mp.zeta(3)-mpq(s)
    U.append(u); V.append(v)
    for L in (n,n+5,n+25,n+100):
        us=sum((abs(moment(n,m))*F(factorial(m)*factorial(n),factorial(m+n+1)) for m in range(n,L+1)),F(0))
        vs=-2*sum((moment(n,m)*logmoment(n,m) for m in range(n,L+1)),F(0))
        check('U positive series tail',0<u-mpq(us)<=mpq(F(factorial(n),(n+1)*(L+1)**(n+1))))
        check('V absolute series tail',abs(v-mpq(vs))<=mpq(F(2*n+1,(L-n+1)**2)))
    if n:
        check('rational zeta2 bracket',0<(-1)**n*(mp.zeta(2)-mpq(r/b))<mpq(F(2,b)*F(5,8)**(5*n)))
        check('rational zeta3 bracket',0<mp.zeta(3)-mpq(s/(2*a))<mpq(F(3,2*a)*F(5,12)**(4*n)))
for W,M in [(U,alpha**5),(V,beta**4)]:
    for n in range(1,len(W)):
        check('adjacent ratio',0<W[n]/W[n-1]<M)
        if n>1:
            check('strict log convexity',W[n-1]**2<W[n-2]*W[n])
            check('improved upper bound',W[n]<W[1]*M**(n-1))
# Independent direct one-dimensional integration of the Rodrigues moment and derivative.
for n in range(4):
    for m in (n,n+2):
        equal('direct moment quadrature',mp.quad(lambda x:x**m*mp.legendre(n,1-2*x),[0,1]),mpq(moment(n,m)))
        equal('direct logmoment quadrature',mp.quad(lambda x:x**m*mp.legendre(n,1-2*x)*mp.log(x),[0,1]),mpq(logmoment(n,m)))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
