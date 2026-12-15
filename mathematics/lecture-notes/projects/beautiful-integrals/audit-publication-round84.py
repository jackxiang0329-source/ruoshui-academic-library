"""Finite regression for Carlson RJ, RD and singular p limits."""
import mpmath as mp
from itertools import permutations
mp.mp.dps = 70
tol = mp.mpf('1e-48')
checks = 0
maxerr = mp.mpf(0)
def equal(a,b):
    global checks,maxerr
    err=abs(a-b)/max(1,abs(b))
    assert err < tol,(a,b,err)
    maxerr=max(maxerr,err)
    checks+=1
def check(ok):
    global checks
    assert ok
    checks+=1
for raw in [('1','1','1'),('1','2','3'),('0.01','2','5'),('0','1','1'),('0','0.02','3')]:
    x,y,z=map(mp.mpf,raw)
    for p in map(mp.mpf,('2','0.1','1e-4','1e-8','1e-16')):
        J=mp.elliprj(x,y,z,p)
        for v in set(permutations((x,y,z))):
            equal(mp.elliprj(*v,p),J)
        equal(mp.elliprj(4*x,4*y,4*z,4*p),J/8)
        check(mp.elliprj(x,y,z,2*p)<J)
        if x>0:
            m=min(x,y,z); g0=1/mp.sqrt(x*y*z)
            L=mp.mpf('1.5')*g0*mp.log1p(m/p)
            check(L-9*g0/4-tol <= J <= L+m**(-mp.mpf('1.5'))+tol)
        else:
            m=min(y,z); w0=1/mp.sqrt(y*z)
            L=3*mp.pi*w0/(2*mp.sqrt(p))
            check(-tol <= L-J <= 6*w0/mp.sqrt(m)+tol)
    equal(mp.elliprj(x,y,z,z),mp.elliprd(x,y,z))
for q in map(mp.mpf,('1','0.9','0.1','1e-4')):
    r=q*q; k2=1-r; K=mp.ellipk(k2)
    for n in map(mp.mpf,('-2','0','0.3','0.9','0.9999','0.99999999')):
        p=1-n; J=mp.elliprj(0,r,1,p)
        P=mp.ellippi(n,k2)
        equal(K+n*J/3,P)
        if n>=0:
            L=mp.pi/(2*q*mp.sqrt(p))
            check(K-L*mp.sqrt(p)**2-2*n/(q*mp.sqrt(r))-tol <= P-L <= K-L*mp.sqrt(p)**2+tol)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
