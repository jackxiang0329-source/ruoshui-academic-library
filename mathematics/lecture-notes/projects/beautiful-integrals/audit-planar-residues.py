from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial, comb
import mpmath as m
m.mp.dps=70
checks=Counter(); worst=m.mpf(0)
def ck(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); assert e<m.mpf('1e-28'),(kind,e)
    worst=max(worst,e); checks[kind]+=1

def binom(s,k):
    v=F(1)
    for i in range(k):v*=F(s-i,i+1)
    return v

def conv(a,b,K):
    return [sum(a[i]*b[j-i] for i in range(j+1) if i<len(a) and j-i<len(b)) for j in range(K+1)]
for a in [(1,2,3,4,5),(1,)*6,(1,3,9,27,81)]:
    s=F(len(a)-2,2); K=4
    v=[binom(s,k) for k in range(K+1)]
    for x in a:v=conv(v,[F((-1)**k*comb(2*k,k)*x**(2*k),4**k*factorial(k)**2) for k in range(K+1)],K)
    assert v[0]==1 and v[1]==s-F(sum(x*x for x in a),2); checks['exact low coefficients']+=2
    fun=lambda t:(1+t)**(m.mpf(s.numerator)/s.denominator)*m.fprod(m.hyper([], [1],-x*x*t/4)**2 for x in a)
    for k in range(K+1):ck('low Taylor coefficient',m.diff(fun,0,k)/factorial(k),m.mpf(v[k].numerator)/v[k].denominator)
# Exact complex coefficients via pairs of rational real/imag parts.
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
for a in [(1,3,9,27,81),(1,2,3,10,100),(1,1,1,1,1)]:
    total=[F(0),F(0)]; first=[F(0),F(0)]
    for e in product((-1,0,1),repeat=len(a)):
        if sum(x*y for x,y in zip(e,a)):continue
        p=(F(1),F(0))
        for x in e:p=mul(p,(F(1,2),F(0)) if x==0 else (F(0),F(-x,4)))
        q=mul(p,(F(0),-sum(F(x,4*y) for x,y in zip(e,a))))
        for j in range(2):total[j]+=p[j];first[j]+=q[j]
    assert total[1]==first[1]==0;checks['exact conjugacy']+=1
    assert first[0]==(F(-7,3072) if a==(1,2,3,10,100) else 0);checks['exact odd residue']+=1
# Verify first neglected term majorant and exponentially small envelope.
for a in [m.mpf('0.75'),m.mpf('1.5')]:
    for T in [m.mpf(12),m.mpf(24),m.mpf(40)]:
        M=2*int(a*T/4); t0=2/T
        coeff=[abs(m.rf(m.mpf('.5'),k)**2/(2**k*m.factorial(k)*a**k)) for k in range(M+2)]
        assert sum(c*t0**k for k,c in enumerate(coeff))<=4;checks['majorant geometric bound']+=1
        for r in [T,2*T]:
            th=a*r-m.pi/4
            actual=m.sqrt(m.pi*a*r/2)*m.besselj(0,a*r)
            approx=sum((-1)**k*coeff[k]/r**k*((-1)**(k//2)*m.cos(th) if k%2==0 else -(-1)**(k//2)*m.sin(th)) for k in range(M))
            assert abs(actual-approx)<=sum(coeff[k]/r**k for k in (M,M+1));checks['growing order remainder']+=1
# Near resonance complex tail: compare small-x expansion with explicit error.
for x in map(m.mpf,['-.1','-.001','.001','.1']):
    J=-m.ci(abs(x))+1j*m.sign(x)*(m.pi/2-m.si(abs(x)))
    approx=-m.euler-m.log(abs(x))+1j*m.sign(x)*m.pi/2
    assert abs(J.real-approx.real)<=x*x/4 and abs(J.imag-approx.imag)<=abs(x);checks['resonance remainder']+=1
print(dict(checks));print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,12))
