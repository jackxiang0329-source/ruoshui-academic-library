from collections import Counter
from math import comb, factorial
import mpmath as m
m.mp.dps=45
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y,tol='1e-25'):
    global worst
    err=abs(x-y)/max(1,abs(y)); worst=max(worst,err)
    assert err < m.mpf(tol),(kind,err)
    checks[kind]+=1
for k in (1,2,3):
    p=2*k
    for l in range(1,p):
        assert sum((-1)**j*comb(p,j)*j**l for j in range(1,p+1))==0
        checks['integer cancellation']+=1
        low=m.quad(lambda u:2*u**(-1-2*l)*(-m.expm1(-u*u))**p,[0,1])
        high=m.quad(lambda u:2*u**(2*l-1)*(-m.expm1(-1/(u*u)))**p,[0,1])
        exact=m.mpf((-1)**(l+1))/factorial(l)*sum((-1)**j*comb(p,j)*m.mpf(j)**l*m.log(j) for j in range(1,p+1))
        check('integer Mellin',low+high,exact)
for p in map(m.mpf,['-1','.5','1','2']):
    for T in (4,10,20):
        actual=m.quad(lambda x:x**(-p),[1,T])
        exact=m.log(T) if p==1 else (T**(1-p)-1)/(1-p)
        check('log-weight model',actual,exact)
# Critical heat constant for a model spectral density dr/r on [1,infty).
# Exact heat integral = E1(tau)/2, hence finite part -Euler/2.
for t in map(m.mpf,['.01','.001','.0001']):
    heat=m.expint(1,t)/2
    residual=heat+m.log(t)/2+m.euler/2
    assert 0<residual<t/2
    checks['heat finite-part bound']+=1
# Unit exponential logarithmic moment via a squared variable at zero.
check('Euler logarithmic moment',m.quad(lambda u:4*u*m.exp(-u*u)*m.log(u),[0,1])+m.quad(lambda v:m.exp(-v)*m.log(v),[1,m.inf]),-m.euler)
print(dict(checks)); print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,12))
