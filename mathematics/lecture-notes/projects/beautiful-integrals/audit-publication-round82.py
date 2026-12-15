"""Finite regression of Carlson RF duplication and quadratic enclosure."""
import mpmath as mp
from itertools import permutations
mp.mp.dps = 70
tol = mp.mpf('1e-55')
checks = 0
maxerr = mp.mpf(0)
def equal(a,b):
    global checks,maxerr
    err = abs(a-b)/max(1,abs(b))
    assert err < tol, (a,b,err)
    maxerr = max(maxerr,err)
    checks += 1
def check(c):
    global checks
    assert c
    checks += 1
for raw in [('1','1','1'),('1','2','3'),('0','1','1'),('0','1e-8','1'),('1e-15','1','100'),('0.1','0.2','0.3'),('1e5','2e5','3e5')]:
    v=tuple(map(mp.mpf,raw)); exact=mp.elliprf(*v)
    for p in set(permutations(v)):
        equal(mp.elliprf(*p),exact)
    d0=max(v)-min(v)
    for n in range(11):
        m,M=min(v),max(v); A=sum(v)/3
        equal(mp.elliprf(*v),exact)
        equal(M-m,d0/4**n)
        check(1/mp.sqrt(M)-tol <= exact)
        if m>0:
            lo=1/mp.sqrt(A); err=sum((x-A)**2 for x in v)/(8*m**mp.mpf('2.5'))
            check(lo-tol <= exact <= lo+err+tol)
            check(exact <= 1/mp.sqrt(m)+tol)
            check(err <= 3*(M-m)**2/(8*m**mp.mpf('2.5'))+tol)
        a,b,c=map(mp.sqrt,v); lam=a*b+b*c+c*a
        nxt=tuple((x+lam)/4 for x in v)
        check(min(nxt)>=m-tol and max(nxt)<=M+tol and min(nxt)>0)
        v=nxt
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized error={mp.nstr(maxerr,10)}')
