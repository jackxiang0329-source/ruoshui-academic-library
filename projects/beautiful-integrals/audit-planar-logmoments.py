from collections import Counter
from fractions import Fraction as F
from math import comb
import mpmath as mp
mp.mp.dps = 45
counts = Counter()
worst = mp.mpf(0)
def check(kind, actual, expected):
    global worst
    err = abs(actual-expected)/max(1,abs(expected))
    assert err < mp.mpf('1e-32'), (kind, err)
    worst=max(worst,err); counts[kind]+=1
# Model W=r on (0,1), a/r+b/r^2 on [1,infty).
# A log-uniform cutoff averages hard cutoffs e^x T, -1<=x<=1.
a,b=mp.mpf(2),mp.mpf(3)
for q in range(4):
    for T in (mp.mpf(8),mp.mpf(20)):
        B=(-1)**q*mp.factorial(q)/2**(q+1)+b*mp.factorial(q)
        def hard(S):
            return a*mp.log(S)**(q+1)/(q+1)+B-b*mp.gammainc(q+1,mp.log(S),mp.inf)
        actual=mp.quad(lambda x:hard(T*mp.exp(x))/2,[-1,0,1])
        poly=a/(q+1)*sum(comb(q+1,j)*mp.log(T)**(q+1-j)/(j+1) for j in range(0,q+2,2))+B
        tail=mp.quad(lambda x:b*mp.gammainc(q+1,mp.log(T)+x,mp.inf)/2,[-1,0,1])
        check('log-cutoff polynomial',actual+tail,poly)
# Exact moments for signed three-scale log-uniform kernel.
nodes=[-1,0,1]; weights=[F(-1,6),F(4,3),F(-1,6)]
for j in range(4):
    val=sum(w*sum(F(comb(j,k)*x**(j-k),k+1) for k in range(0,j+1,2)) for x,w in zip(nodes,weights))
    assert val==int(j==0),(j,val)
    counts['exact scale cancellation']+=1
# Near-resonance cosine integral, independently integrate finite interval.
for T in (mp.mpf(3),mp.mpf(10),mp.mpf(50)):
    for u in map(mp.mpf,['-5','0','0.25','3']):
        actual=mp.quad(lambda x:mp.cos(u*x/T)/x,[1,T])
        def G(z):
            if z==0:return mp.mpf(0)
            return mp.ci(abs(z))-mp.euler-mp.log(abs(z))
        check('near-resonance identity',actual,mp.log(T)+G(u)-G(u/T))
        assert abs(actual-mp.log(T)-G(u))<=u*u/(4*T*T)+mp.mpf('1e-40')
        counts['uniform resonance bound']+=1
# Second-order model ell(u)=log(u), eta=1/log(u).
# For rho=0 and rho=-2 these primitive and tail are elementary.
for U in (mp.mpf(10),mp.mpf(100),mp.mpf(1000)):
    primitive=mp.quad(lambda u:mp.log(u),[1,U])
    check('second-order primitive model',primitive,U*(mp.log(U)-1)+1)
    tail=mp.quad(lambda v: -mp.log(v),[0,1/U])
    check('second-order tail model',tail,(mp.log(U)+1)/U)
print(dict(counts));print('total',sum(counts.values()),'max scaled identity error',mp.nstr(worst,14))
