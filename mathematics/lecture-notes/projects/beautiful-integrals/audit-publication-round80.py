"""Landen ratio interval regression; not directed-rounding certification."""
import mpmath as mp
mp.mp.dps = 80
tol = mp.mpf('1e-70')
checks = 0
for q in map(mp.mpf, ('1','0.99','0.8','0.5','0.1','0.01','1e-4','1e-8','1e-12')):
    k = mp.sqrt(1-q*q)
    ks = [k]
    for _ in range(8):
        x = ks[-1]
        ks.append(x*x/(1+mp.sqrt(1-x*x))**2)
    exact = mp.ellipe(k*k)/mp.ellipk(k*k)
    prev = mp.inf
    for n in range(9):
        lo, hi = 1-ks[n]**2, mp.mpf(1)
        width = ks[n]**2
        for j in range(n,0,-1):
            h = ks[j]
            a,b = 2/(1+h)**2, (1-h)/(1+h)
            lo,hi = a*lo-b,a*hi-b
            width *= a
        assert lo-tol <= exact <= hi+tol
        assert abs(hi-lo-width) < tol
        assert width <= 2**n*k**(2**(n+1))+tol
        assert width <= prev+tol
        prev = width
        checks += 4
        # Intersect with the elementary ratio interval and use AGM bounds.
        lo,hi = max(lo,q*q),min(hi,1)
        A,B = mp.mpf(1),q
        for _ in range(n):
            A,B = (A+B)/2,mp.sqrt(A*B)
        assert lo*mp.pi/(2*A)-tol <= mp.ellipe(k*k) <= hi*mp.pi/(2*B)+tol
        checks += 1
print(f'{checks}/{checks} finite regression assertions passed; dps={mp.mp.dps}, tolerance={tol}')
