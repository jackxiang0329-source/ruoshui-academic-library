from collections import Counter
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=40
C=Counter(); worst=mp.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<mp.mpf('1e-29'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def bound(tag,a,b):
    assert a<=b+mp.mpf('1e-29'),(tag,a,b); C[tag]+=1
for ep in map(mp.mpf,['.01','.2','1']):
    for xi in map(mp.mpf,['-2','0','.4']):
        t=[mp.mpf('.3'),mp.mpf('2')]; p=[mp.mpf('.4'),mp.mpf('.6')]
        A=sum(w*mp.e1(ep*(v-1j*xi)) for v,w in zip(t,p))
        L=sum(w*mp.log(v-1j*xi) for v,w in zip(t,p))
        bound('log transition',abs(A+mp.log(ep)+mp.euler+L),ep*(sum(w*v for v,w in zip(t,p))+abs(xi)))
# Transform u=t^(1/(1-beta)) on (0,1); compare stable incomplete-gamma formula.
for q in range(3):
    for frac in map(mp.mpf,['.2','.5','.7']):
        beta=q+frac
        for a in map(mp.mpf,['.4','1.5']):
            # E1-like tail integral, Taylor polynomial separated at the lower endpoint.
            ep=mp.mpf('.17'); z=a*ep
            exact=mp.expint(1+beta,z)
            poly=sum((-z)**k/(mp.factorial(k)*(beta-k)) for k in range(q+1))
            rem=mp.fsum((-z)**k/(mp.factorial(k)*(beta-k)) for k in range(q+1,65))
            eq('fractional tail identity',exact,poly+mp.gamma(-beta)*z**beta+rem)
            bound('fractional tail remainder',abs(exact-poly-mp.gamma(-beta)*z**beta),z**(q+1)/(mp.factorial(q+1)*(q+1-beta)))
# Rational interpolation at equally spaced nodes: exact cancellation and first omitted moment.
for q in range(1,8):
    xs=[F(j+1) for j in range(q+1)]
    w=[]
    for j,x in enumerate(xs):
        v=F(1)
        for k,y in enumerate(xs):
            if k!=j:v*= -y/(x-y)
        w.append(v)
    for k in range(q+1):
        assert sum(v*x**k for v,x in zip(w,xs))==int(k==0); C['exact interpolation moments']+=1
    prod=F(1)
    for x in xs:prod*=x
    assert sum(v*x**(q+1) for v,x in zip(w,xs))==(-1)**q*prod; C['exact first omitted moment']+=1
# Chebyshev extremal nodes: compare l1 norm with dual lower bound.
for q in range(1,7):
    for a,b in [(mp.mpf(1),mp.mpf(2)),(mp.mpf('.5'),mp.mpf(4))]:
        xs=[(a+b)/2+(b-a)/2*mp.cos(mp.pi*j/q) for j in range(q+1)]
        w=[mp.fprod(-y/(x-y) for k,y in enumerate(xs) if k!=j) for j,x in enumerate(xs)]
        eq('Chebyshev optimal norm',sum(map(abs,w)),abs(mp.chebyt(q,-(a+b)/(b-a))))
print(dict(C));print('total',sum(C.values()),'max normalized residual',mp.nstr(worst,14))
