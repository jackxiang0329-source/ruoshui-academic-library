import mpmath as m
from collections import Counter
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); worst=max(worst,e)
    assert e<m.mpf('1e-32'),(kind,e)
    checks[kind]+=1
for a,b in [(m.mpf(2),m.mpf(1)),(m.mpf(5),m.mpf(4)),(m.mpf(3),m.mpf(3))]:
    q=min(a,b)/max(a,b)
    def radius(u): return m.sqrt((a-b)**2+4*a*b*m.sin(u)**2)
    def avg(f): return 2/m.pi*m.quad(lambda u:f(radius(u)),[0,m.pi/4,m.pi/2])
    for s in [0,2,4,m.mpf('0.5'),m.mpf('-0.25')]:
        val=max(a,b)**s*(m.hyp2f1(-s/2,-s/2,1,q*q) if q<1 else 2**s*m.gamma((s+1)/2)/(m.sqrt(m.pi)*m.gamma(1+s/2)))
        check('Mellin',avg(lambda r:r**s),val)
    check('log mean',avg(m.log),m.log(max(a,b)))
    check('log variance',avg(lambda r:(m.log(r)-m.log(max(a,b)))**2),m.polylog(2,q*q)/2)
    for t in [m.mpf('0.2'),m.mpf('0.5'),m.mpf('0.8')]:
        x=m.sqrt((a-b)**2+4*a*b*t)
        check('radial cdf',2/m.pi*m.asin(m.sqrt(t)),1-m.acos((x*x-a*a-b*b)/(2*a*b))/m.pi)
# Inverse moment asymptotic: finite delta trend, not an exact identity.
for s in [m.mpf('1.5'),m.mpf('2'),m.mpf('3')]:
    target=m.gamma((s-1)/2)/(2*m.sqrt(m.pi)*m.gamma(s/2))
    errs=[]
    for d in [m.mpf('0.01'),m.mpf('0.001'),m.mpf('0.0001')]:
        a=1;b=1-d
        actual=d**(s-1)*m.sqrt(a*b)*2/m.pi*m.quad(lambda u:(d*d+4*a*b*m.sin(u)**2)**(-s/2),[0,d,m.sqrt(d),m.pi/2])
        errs.append(abs(actual-target))
    assert errs[2]<errs[1]<errs[0] and errs[2]<m.mpf('.01'),errs
    checks['asymptotic trend']+=1
print(dict(checks));print('total',sum(checks.values()),'max relative-scaled identity error',m.nstr(worst,8))
