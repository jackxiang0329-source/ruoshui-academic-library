"""Finite high-precision checks of Stirling remainder and increment bounds."""
import mpmath as mp
mp.mp.dps = 85
tol = mp.mpf('1e-60')
counts = {}
maxerr = mp.mpf(0)
def check(name, ok):
    assert ok, name
    counts[name] = counts.get(name, 0) + 1
def equal(name, a, b):
    global maxerr
    err = abs(a-b)/max(1,abs(b))
    check(name, err < tol)
    maxerr = max(maxerr,err)
def K(n,j):
    return 2*mp.factorial(2*n+j)*mp.zeta(2*n+2)/(2*mp.pi)**(2*n+2)
def R(x):
    return mp.loggamma(x)-(x-mp.mpf('.5'))*mp.log(x)+x-mp.log(2*mp.pi)/2
def E(n,x):
    return (-1)**n*(R(x)-sum((-1)**k*K(k,0)*x**(-2*k-1) for k in range(n)))
def G(n,y):
    x=1/mp.sqrt(y)
    return x**(2*n+1)*E(n,x)
def moment(n,j,x):
    # Differentiate the log-Gamma expression, independent of the positive kernel.
    return (-1)**j*mp.diff(lambda t:E(n,t),x,j)
for raw in ('.15','.5','1','2.5','10','40'):
    x=mp.mpf(raw); y=x**-2
    for n in range(4):
        g=G(n,y)
        for m in (1,2,3):
            P=sum((-y)**k*K(n+k,0) for k in range(m))
            equal('finite Stieltjes identity',g,P+(-y)**m*G(n+m,y))
            check('Stieltjes signed remainder',0<(-1)**m*(g-P)<y**m*K(n+m,0))
        for j in range(4):
            v=moment(n,j,x)/(K(n,j)*x**(-2*n-j-1))
            check('derivative Jensen bracket',1/(1+K(n+1,j)/(K(n,j)*x*x))<v<1)
        for r in (0,1):
            H=mp.matrix([[moment(n,r+i+j,x) for j in range(3)] for i in range(3)])
            check('Hankel positive determinant',mp.det(H)>0)
        for hr in ('.001','.5','3','100'):
            h=mp.mpf(hr)
            U=lambda k:K(k,0)*(x**(-2*k-1)-(x+h)**(-2*k-1))
            D=E(n,x)-E(n,x+h)
            check('increment Jensen bracket',U(n)**2/(U(n)+U(n+1))<D<U(n))
            equal('increment recurrence',D+E(n+1,x)-E(n+1,x+h),U(n))
            check('increment monotone concave',moment(n,1,x+h)>0 and moment(n,2,x+h)>0)
# Independent quadrature of the N=0 Binet kernel, and increment difference.
def kernel(t):
    if not t: return mp.mpf(1)/12
    return (mp.mpf('.5')+1/mp.expm1(t)-1/t)/t
# Avoid cancellation near zero with the convergent local power series.
def safe_kernel(t):
    if abs(t)<mp.mpf('.05'):
        return sum(mp.bernoulli(2*k)*t**(2*k-2)/mp.factorial(2*k) for k in range(1,30))
    return kernel(t)
for raw in ('.5','1','3'):
    x=mp.mpf(raw)
    equal('Binet direct quadrature',mp.quad(lambda t:mp.exp(-x*t)*safe_kernel(t),[0,mp.mpf('.05'),1,mp.inf]),E(0,x))
    for hr in ('.1','2'):
        h=mp.mpf(hr)
        equal('increment direct quadrature',mp.quad(lambda t:mp.exp(-x*t)*(-mp.expm1(-h*t))*safe_kernel(t),[0,mp.mpf('.05'),1,mp.inf]),E(0,x)-E(0,x+h))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
