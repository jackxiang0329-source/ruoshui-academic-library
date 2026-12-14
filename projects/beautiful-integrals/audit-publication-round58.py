"""Shifted spectral products, twisted resolvents and path determinant corrections."""
from itertools import product
import mpmath as mp
mp.mp.dps = 50

half = 0
for a,b in product(map(mp.mpf,('0.2','0.5','1','2.3','5')), map(mp.mpf,('0.01','0.2','1','3'))):
    N = 128
    logprod = mp.fsum(mp.log1p(b*b/(a+j)**2) for j in range(N))
    target = 2*(mp.loggamma(a).real-mp.loggamma(a+1j*b).real)
    # Decreasing positive summands: tail bounded by b^2 times an integral.
    assert 0 < target-logprod <= b*b/(N+a-1)
    finite = 2*(mp.loggamma(N+a+1j*b).real-mp.loggamma(N+a).real)+target
    assert abs(finite-logprod)<mp.mpf('1e-45')
    deriv = mp.diff(lambda u: 2*(mp.loggamma(a).real-mp.loggamma(a+1j*mp.sqrt(u)).real), b*b)
    trace = mp.fsum(1/((a+j)**2+b*b) for j in range(N))
    assert 0 < deriv-trace <= 1/(N+a-1)
    assert abs(deriv-mp.im(mp.digamma(a+1j*b))/b)<mp.mpf('1e-45')
    half += 4

twist = 0
for a,L,m in product(map(mp.mpf,('0.05','0.2','0.5','0.9')),map(mp.mpf,('0.7','2','5')),map(mp.mpf,('0.01','0.4','2'))):
    b=m*L/(2*mp.pi)
    target=2*(mp.cosh(m*L)-mp.cos(2*mp.pi*a))
    gamma=4*mp.pi**2/abs(mp.gamma(a+1j*b)*mp.gamma(1-a-1j*b))**2
    assert abs(gamma/target-1)<mp.mpf('1e-45')
    trace=L*mp.sinh(m*L)/(2*m*(mp.cosh(m*L)-mp.cos(2*mp.pi*a)))
    partial=mp.fsum(1/((2*mp.pi/L)**2*(n+a)**2+m*m) for n in range(-128,129))
    assert 0 < trace-partial <= 2*(L/(2*mp.pi))**2/127
    d=mp.diff(lambda u: mp.log(2*(mp.cosh(mp.sqrt(u)*L)-mp.cos(2*mp.pi*a))),m*m)
    assert abs(d-trace)<mp.mpf('1e-44')*max(1,abs(trace))
    twist += 3
for L in map(mp.mpf,('0.7','2','5')):
    assert abs(2*(mp.cosh(mp.mpf('1e-12')*L)-1)/mp.mpf('1e-24')-L*L)<mp.mpf('1e-21')
    twist += 1

path=0
for L,m in product(map(mp.mpf,('0.5','1.7','3')),map(mp.mpf,('0.2','1','2.5'))):
    x=m*L
    continuous=mp.log(mp.sinh(x)/x)
    c2=-m**3*L*mp.coth(x)/24-m*m/8
    c4=3*m**5*L*mp.coth(x)/640-m**6*L**2/(1152*mp.sinh(x)**2)+m**4/64
    last=mp.mpf('-inf')
    for N in (1,2,4,8,16,32,64,128,256):
        h=L/(N+1)
        theta=2*mp.asinh(m*h/2)
        logR=mp.log(mp.sinh((N+1)*theta)/((N+1)*mp.sinh(theta)))
        a,b=mp.mpf(1),2+m*m*h*h
        for _ in range(1,N): a,b=b,(2+m*m*h*h)*b-a
        assert abs(mp.log(b/(N+1))-logR)<mp.mpf('1e-44')
        assert last < logR < continuous
        last=logR
        path+=2
        if N>=64:
            assert abs((logR-continuous-c2*h*h)/h**4-c4)<mp.mpf('0.01')*max(1,abs(c4))
            path+=1
print(f'Half-line spectral checks: {half}; twisted spectrum: {twist}; path determinant: {path}; total: {half+twist+path}')
