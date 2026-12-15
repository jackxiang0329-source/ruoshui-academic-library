from collections import Counter
from itertools import product
from math import factorial
import mpmath as m
m.mp.dps=35
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); worst=max(worst,e)
    assert e<m.mpf('1e-27'),(kind,e)
    checks[kind]+=1
def moment(a,k):
    p=[m.mpf(1)]+[m.mpf(0)]*k
    for x in a:
        p=[sum(p[j-l]*x**(2*l)/factorial(l)**2 for l in range(j+1)) for j in range(k+1)]
    return p[k]*factorial(k)**2
for a in [(1,2),(1,2,3),(2,3,4,5)]:
    for k in range(1,5):
        N=k+1; z=[m.exp(2j*m.pi*l/N) for l in range(N)]
        v=sum(abs(a[0]+sum(x*z[l] for x,l in zip(a[1:],idx)))**(2*k) for idx in product(range(N),repeat=len(a)-1))/N**(len(a)-1)
        check('integer moments',v,moment(a,k))
for a in [(1,2),(1,1,1),(1,2,3)]:
    for t in [m.mpf('.025'),m.mpf('.08')]:
        v=m.quad(lambda u:2*u*m.exp(-u*u)*m.fprod(m.besselj(0,2*m.sqrt(t)*x*u) for x in a),[0,1,3,6,10,m.inf])
        series=sum((-t)**k*moment(a,k)/factorial(k) for k in range(70))
        check('Gaussian transform',v,series)
def ball(a,b,c,e,tangent):
    lo=(a-b)**2; hi=(a+b)**2
    def kernel(r,dr,edge):
        # edge is hi-r*r, evaluated without cancellation at tangent endpoint
        return 2*r/(m.pi*m.sqrt((r*r-lo)*edge))*2/m.pi*m.asin(m.sqrt(max(m.mpf(0),e*e-(r-c)**2)/(4*r*c)))*dr
    if tangent:
        def f(v):
            if v==0: return 2*m.sqrt(e)*m.sqrt(c)/(m.pi*m.sqrt(2*a*b))*2/m.pi*m.asin(e/(2*c))
            r=c-e*v*v
            return kernel(r,2*e*v,e*v*v*(c+r))
        return m.quad(f,[0,1])
    return m.quad(lambda v:kernel(c+e*v,e,hi-(c+e*v)**2),[-1,0,1])
for a,b,c in [(1,1,1),(2,3,4),(3,4,5),(1,2,3),(2,3,5),(3,4,7)]:
    a,b,c=map(m.mpf,(a,b,c)); tangent=c==a+b
    power=m.mpf('1.5') if tangent else 2
    target=m.beta(m.mpf('.25'),m.mpf('1.5'))/(2*m.pi**2*m.sqrt(2*a*b*c)) if tangent else 1/(m.pi*m.sqrt((c*c-(a-b)**2)*((a+b)**2-c*c)))
    errs=[abs(ball(a,b,c,e,tangent)/e**power/target-1) for e in map(m.mpf,['.02','.005','.001'])]
    assert errs[2]<errs[1]<errs[0] and errs[2]<m.mpf('.002'),(a,b,c,errs)
    checks['tangent trend' if tangent else 'strict triangle trend']+=1
print(dict(checks)); print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,8))
