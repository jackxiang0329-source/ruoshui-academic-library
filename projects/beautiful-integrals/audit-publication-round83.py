"""Finite regression for symmetric/Legendre/hypergeometric representations."""
import mpmath as mp
mp.mp.dps = 90
tol = mp.mpf('1e-48')
checks = 0
maxerr = mp.mpf(0)

def equal(a, b):
    global checks, maxerr
    err = abs(a-b)/max(1, abs(b))
    assert err < tol, (a,b,err)
    maxerr = max(maxerr, err)
    checks += 1

def check(ok):
    global checks
    assert ok
    checks += 1

# Positive-parameter Appell integral and triangular partial sums.
cs = [mp.mpf(1)]
for j in range(1,33):
    cs.append(cs[-1]*(mp.mpf(j)-mp.mpf('.5'))/j)
for raw in [('1','1','1'),('1','2','3'),('0.8','0.9','1'),('0.2','0.7','1'),('3','4','8'),('0.01','0.5','1'),('100','200','400')]:
    x,y,M = sorted(map(mp.mpf,raw))
    p,q = 1-x/M,1-y/M
    rho = max(p,q)
    ref = mp.elliprf(x,y,M)
    integral = mp.quad(lambda s: 1/mp.sqrt((1-p*s*s)*(1-q*s*s)), [0,mp.mpf('.5'),1])/mp.sqrt(M)
    equal(integral,ref)
    prev = mp.mpf(0)
    for N in (0,1,2,4,8,16,32):
        S = sum(sum(cs[j]*cs[n-j]*p**j*q**(n-j) for j in range(n+1))/(2*n+1) for n in range(N+1))/mp.sqrt(M)
        B = rho**(N+1)/((2*N+3)*(1-rho)*mp.sqrt(M))
        check(prev-tol <= S <= ref+tol)
        check(ref-S <= B+tol)
        prev = S
        equal(sum(cs[j]*cs[N-j] for j in range(N+1)),1)
    equal(mp.elliprf(M,y,x),ref)

# Boundary reduction, K/E Euler kernels, RD and cancellation-free E identity.
for raw in ('1','0.95','0.8','0.5','0.1','0.01','1e-4','1e-8','1e-12'):
    q=mp.mpf(raw); m=1-q*q
    K,E=mp.ellipk(m),mp.ellipe(m)
    RF=mp.elliprf(0,q*q,1)
    RD=mp.elliprd(0,q*q,1)
    RD2=mp.elliprd(0,1,q*q)
    equal(RF,K)
    equal(mp.pi/2*mp.hyp2f1(mp.mpf('.5'),mp.mpf('.5'),1,m),K)
    equal(mp.pi/2*mp.hyp2f1(-mp.mpf('.5'),mp.mpf('.5'),1,m),E)
    equal(RF-m*RD/3,E)
    equal(q*q*RF+m*q*q*RD2/3,E)
    equal(mp.elliprf(0,4*q*q,4),K/2)
    check(0<E<=K+tol)
    check(q*q*K<=E+tol)
# E has finite endpoint, unlike K; do not evaluate RF at double zero.
equal(mp.pi/2*mp.hyp2f1(-mp.mpf('.5'),mp.mpf('.5'),1,1),1)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,10)}')
