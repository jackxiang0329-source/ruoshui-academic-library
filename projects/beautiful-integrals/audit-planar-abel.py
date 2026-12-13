from collections import Counter
from math import comb
import mpmath as m
m.mp.dps=45
C=Counter(); worst=m.mpf(0)
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-32'),(tag,e)
    worst=max(worst,e); C[tag]+=1
def bound(tag,a,b):
    assert a<=b+m.mpf('1e-39'),(tag,a,b); C[tag]+=1
H=lambda w:m.quad(lambda t:-m.expm1(-w*t)/t,[0,1])-m.euler
for ep in map(m.mpf,['0.001','0.1','0.8']):
    for x in map(m.mpf,['-3','-0.001','0','0.001','3']):
        w=ep-1j*x
        eq('E1 identity',m.e1(w)+m.log(w),H(w))
        bound('uniform H',abs(H(w)-H(-1j*x)),ep)
    for p in range(1,5):
        w=ep
        d=1/m.mpf(p)-m.expint(p+1,w)
        b=ep*(1+m.log(1/ep)) if p==1 else ep/(p-1)
        bound('higher kernel bound',d,b)
        for x in [m.mpf('0.2'),m.mpf('2')]:
            w=ep-1j*x
            eq('higher kernel recurrence',p*m.expint(p+1,w),m.exp(-w)-w*m.expint(p,w))
for k in range(1,5):
    for y in map(m.mpf,['0.001','0.4','5']):
        eq('filter identity',sum((-1)**(j+1)*comb(k,j)*m.exp(-j*y) for j in range(1,k+1)),1-(-m.expm1(-y))**k)
    for ep in map(m.mpf,['0.01','0.2']):
        err=m.quad(lambda r:(-m.expm1(-ep*r))**k*r**(-k-1),[1,1/ep,m.inf])
        bound('critical filter bound',err,ep**k*(m.log(1/ep)+1/m.mpf(k)))
print(dict(C),sum(C.values()),m.nstr(worst,12))
