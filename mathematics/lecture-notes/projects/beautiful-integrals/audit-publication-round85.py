"""Finite regression: RD duplication tail and RG degenerate faces."""
import mpmath as mp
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
for raw in [('1','1','1'),('1','2','3'),('0','1','2'),('1','0','1e-8'),('1e-8','2','1'),('100','2','0.01')]:
    v=tuple(map(mp.mpf,raw)); exact=mp.elliprd(*v); S=mp.mpf(0)
    prev=mp.inf
    for n in range(1,13):
        x,y,z=v; a,b,c=map(mp.sqrt,v); lam=a*b+b*c+c*a
        S+=4**(-(n-1))*3/(mp.sqrt(z)*(z+lam))
        v=tuple((u+lam)/4 for u in v)
        m,M=min(v),max(v)
        lo=S+mp.mpf(4)**(-n)*M**(-mp.mpf('1.5'))
        hi=S+mp.mpf(4)**(-n)*m**(-mp.mpf('1.5'))
        equal(S+mp.mpf(4)**(-n)*mp.elliprd(*v),exact)
        check(lo-tol<=exact<=hi+tol)
        check(hi-lo<=prev+tol)
        check(hi-lo<=mp.mpf('1.5')*mp.mpf(4)**(-n)*(M-m)/m**mp.mpf('2.5')+tol)
        prev=hi-lo
for x,y in [(1,1),(1,3),('0.01','2')]:
    x,y=map(mp.mpf,(x,y)); m=min(x,y); w=1/mp.sqrt(x*y)
    for z in map(mp.mpf,('1','0.1','1e-4','1e-10','1e-16')):
        lead=3*w/mp.sqrt(z)
        check(-tol<=lead-mp.elliprd(x,y,z)<=6*w/mp.sqrt(m)+tol)
for raw in [('1','2','3'),('0','1','2'),('0','0','2'),('0','0','0'),('1','1','1'),('1e-12','2','3')]:
    x,z,y=sorted(map(mp.mpf,raw)); M=y
    G=mp.elliprg(x,z,y)
    if z>0:
        equal(2*G,z*mp.elliprf(x,y,z)+(z-x)*(y-z)*mp.elliprd(x,y,z)/3+mp.sqrt(x*y/z))
    else:
        equal(G,mp.sqrt(M)/2)
    if M>0:
        # Direct integration after t=u^2; split at a finite positive point.
        def kernel(u):
            t=u*u
            return u*t*sum(v/(t+v) for v in (x,z,y) if v)/(2*mp.sqrt((t+x)*(t+z)*(t+y))) if u else mp.mpf(0)
        equal(mp.quad(kernel,[0,mp.sqrt(M),mp.inf]),G)
    check(0<=G<=mp.mpf('2.25')*mp.sqrt(M)+tol)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
