"""Carlson RF derivative and singular-boundary finite regressions."""
import mpmath as mp
from itertools import product
mp.mp.dps = 60
tol = mp.mpf('1e-43')
checks = 0
max_error = mp.mpf(0)

def equal(a, b):
    global checks, max_error
    err = abs(a-b)/max(1, abs(b))
    assert err < tol, (a,b,err)
    max_error = max(max_error, err)
    checks += 1

def kernel(u, v, alpha):
    return u**(2*sum(alpha))*mp.fprod((1+(x-1)*u*u)**(-mp.mpf('.5')-n) for x,n in zip(v,alpha))

for v in [(1,1,1), (1,2,3), (mp.mpf('.01'),2,10), (3,mp.mpf('.2'),1)]:
    v = tuple(map(mp.mpf,v))
    for alpha in [(a,b,c) for a,b,c in product(range(4),repeat=3) if a+b+c <= 3]:
        order = sum(alpha)
        coef = mp.fprod(mp.rf(mp.mpf('.5'),n) for n in alpha)
        positive = coef*mp.quad(lambda u: kernel(u,v,alpha),[0,mp.mpf('.5'),1])
        derivative = mp.diff(lambda x,y,z: mp.elliprf(x,y,z),v,alpha)
        equal((-1)**order*positive, derivative)
        assert positive > 0
        checks += 1
    grad = [mp.diff(lambda t: mp.elliprf(*(v[:i]+(t,)+v[i+1:])),v[i]) for i in range(3)]
    equal(sum(x*d for x,d in zip(v,grad)), -mp.elliprf(*v)/2)

for y,z in [(1,1),(1,3),('.01','2'),('10','.2')]:
    y,z = map(mp.mpf,(y,z))
    w0 = 1/mp.sqrt(y*z)
    m = min(y,z)
    base = mp.elliprf(0,y,z)
    for h in map(mp.mpf,('1','0.1','1e-3','1e-6','1e-12','1e-20')):
        d = base-mp.elliprf(h,y,z)
        lead = mp.sqrt(h)*w0
        assert -tol <= d <= lead+tol
        assert -tol <= lead-d <= h*w0/mp.sqrt(m)+tol
        checks += 2
        equal(d, h*mp.quad(lambda s: 1/(mp.sqrt(s*s+h)*(mp.sqrt(s*s+h)+s)*mp.sqrt((s*s+y)*(s*s+z))),[0,mp.sqrt(h),1,mp.inf]) if h != 1 else h*mp.quad(lambda s: 1/(mp.sqrt(s*s+h)*(mp.sqrt(s*s+h)+s)*mp.sqrt((s*s+y)*(s*s+z))),[0,1,mp.inf]))
    for i in range(2):
        a = (0,1,0) if i == 0 else (0,0,1)
        val = -mp.quad(lambda s: mp.fprod((s*s+x)**(-mp.mpf('.5')-n) for x,n in zip((y,z),a[1:])),[0,1,mp.inf])/2
        ref = mp.diff(lambda t: mp.elliprf(0,t,z) if i == 0 else mp.elliprf(0,y,t),(y,z)[i])
        equal(val,ref)
print(f'{checks}/{checks} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(max_error,8)}')
