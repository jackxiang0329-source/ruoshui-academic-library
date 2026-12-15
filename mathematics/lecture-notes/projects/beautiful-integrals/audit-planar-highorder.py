from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, prod
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); worst=max(worst,e)
    assert e<m.mpf('1e-27'),(kind,e)
    checks[kind]+=1
for nodes in [(1,2),(1,3,4),(1,2,4,8),(2,3,5,7,11)]:
    k=len(nodes)
    c=[prod(F(b,b-a) for b in nodes if b!=a) for a in nodes]
    for j in range(k+1):
        expected=1 if j==0 else (0 if j<k else (-1)**(k-1)*prod(nodes))
        assert sum(w*a**j for a,w in zip(nodes,c))==expected
        checks['exact Richardson moments']+=1
for k in (1,2,3):
    p=2*k
    for d in [m.mpf('.5'),m.mpf(k)-m.mpf('.5'),m.mpf(p)-m.mpf('.5')]:
        # Integrate on two finite intervals; expm1 avoids cancellation.
        low=m.quad(lambda u:2*u**(-1-2*d)*(-m.expm1(-u*u))**p,[0,1])
        high=m.quad(lambda u:2*u**(2*d-1)*(-m.expm1(-1/(u*u)))**p,[0,1])
        exact=m.gamma(-d)*sum((-1)**j*comb(p,j)*m.mpf(j)**d for j in range(1,p+1))
        check('higher heat Mellin',low+high,exact)
for delta in map(m.mpf,['.5','1.5','2.5']):
    for T in (2,8,32):
        check('dyadic power model',m.quad(lambda r:r**(-1-2*delta),[T,2*T]),T**(-2*delta)*(1-2**(-2*delta))/(2*delta))
print(dict(checks));print('total',sum(checks.values()),'max scaled error',m.nstr(worst,12))
