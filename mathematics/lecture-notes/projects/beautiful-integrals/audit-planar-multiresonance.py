from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial
import mpmath as m
m.mp.dps=45
checks=Counter(); worst=m.mpf(0)
def ck(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); assert e<m.mpf('1e-30'),(kind,e)
    worst=max(worst,e); checks[kind]+=1
# Exact zero-frequency sum using Gaussian rational pairs, for all resonance vectors.
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
for a in [(1,1,1,1,1),(1,1,2,3,5),(1,2,3,10,100),(1,3,9,27,81)]:
    co={}
    for e in product((-1,0,1),repeat=len(a)):
        p=(F(1),F(0))
        for x in e:p=mul(p,(F(1,2),F(0)) if x==0 else (F(0),F(-x,4)))
        co[e]=p
    z=[e for e in co if sum(x*y for x,y in zip(e,a))==0]
    assert sum(co[e][1] for e in z)==0;checks['exact resonance conjugacy']+=1
    total=sum(co[e][0] for e in z)
    N=sum(a)+1
    direct=m.fsum(m.fprod(m.cos(x*m.pi*k/N-m.pi/4)**2 for x in a) for k in range(N))/N
    ck('resonance mean',direct,m.mpf(total.numerator)/total.denominator)
# Laplace representation independently evaluates oscillatory tails.
for p in (1,2,3,4):
    for x in map(m.mpf,['-.3','.03','1.5']):
        J=lambda q:m.exp(1j*x)*m.quad(lambda t:t**q*m.exp(-t)/(t-1j*x),[0,abs(x),1,m.inf] if abs(x)<1 else [0,1,abs(x),m.inf])/factorial(q)
        j0=-m.ci(abs(x))+1j*m.sign(x)*(m.pi/2-m.si(abs(x)))
        formula=(m.exp(1j*x)*sum(factorial(p-1-k)*(1j*x)**k for k in range(p))+(1j*x)**p*j0)/factorial(p)
        ck('closed tail recurrence',J(p),formula)
        assert abs(J(p))<=m.mpf(1)/p;checks['absolute tail bound']+=1
for p in (1,2,3,4):
    for sign in (-1,1):
        errs=[]
        for h in map(m.mpf,['.01','.001','.0001']):
            x=sign*h;j0=-m.ci(h)+1j*sign*(m.pi/2-m.si(h))
            exact=(m.exp(1j*x)*sum(factorial(p-1-k)*(1j*x)**k for k in range(p))+(1j*x)**p*j0)/factorial(p)
            asym=sum((1j*x)**k/(factorial(k)*(p-k)) for k in range(p))+(1j*x)**p/factorial(p)*(m.harmonic(p)-m.euler-m.log(h)+1j*sign*m.pi/2)
            errs.append(abs(exact-asym)/h**p)
        assert errs[2]<errs[1]<errs[0] and errs[2]<m.mpf('.001');checks['small frequency trend']+=1
# Midpoint bound for actual Bessel density on finite intervals.
for a in [(1,1,1,1,1),(1,2,3,4,5),(1,1,2,3,5,8)]:
    s=m.mpf(len(a)-2)/2;S=sum(a)
    W=lambda r:r*(1+r*r)**s*m.fprod(m.besselj(0,x*r)**2 for x in a)/(2*m.pi)
    for T in map(m.mpf,['.5','2']):
        F0=T*(1+T*T)**s
        F1=(1+T*T)**s+2*s*T*T*max(1,(1+T*T)**(s-1))
        F2=6*s*T*max(1,(1+T*T)**(s-1))+4*s*(s-1)*T**3*max(1,(1+T*T)**(s-2))
        D=(F2+4*S*F1+4*S*S*F0)/(2*m.pi)
        exact=m.quad(W,[0,T/2,T])
        for N in (16,32):
            h=T/N;approx=h*m.fsum(W((i+m.mpf('.5'))*h) for i in range(N))
            assert abs(approx-exact)<=D*T**3/(24*N*N);checks['midpoint model bound']+=1
print(dict(checks));print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,12))
