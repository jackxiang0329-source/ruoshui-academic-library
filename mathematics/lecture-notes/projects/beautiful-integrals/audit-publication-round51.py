"""Radial Talenti moments and arbitrary-order Stieltjes extrapolation."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
import mpmath as mp

mp.mp.dps = 45
radial = 0
for d, q in product(range(3, 9), [F(-1, 2), F(0), F(1, 4), F(3, 4)]):
    a = mp.mpf(d)/2
    q = mp.mpf(q.numerator)/q.denominator
    for shift in (0, 1):
        if not -a-shift < q < a-shift:
            continue
        # Direct radial quadrature, divided by its unweighted integral.
        f = lambda r: r**(d-1+2*shift)/(1+r*r)**d
        v = mp.quad(lambda r: r**(2*q)*f(r), [0, 1, mp.inf])/mp.quad(f, [0, 1, mp.inf])
        want = mp.beta(a+shift+q, a-shift-q)/mp.beta(a+shift, a-shift)
        assert abs(v-want) < mp.mpf('1e-20')*max(1, abs(want)), (d,q,shift,v,want)
        radial += 1

# Check the conformal operator on constant and zonal linear spherical modes.
conformal = 0
for d, z in product(range(3, 11), [mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf(1), mp.mpf(2), mp.mpf(5)]):
    om = 2/(1+z*z)
    for ell in (0, 1):
        v = lambda r: mp.mpf(1) if ell == 0 else (r*r-1)/(1+r*r)
        u = lambda r: (2/(1+r*r))**(mp.mpf(d-2)/2)*v(r)
        lhs = -mp.diff(u,z,2)-(d-1)/z*mp.diff(u,z)
        rhs = om**(mp.mpf(d+2)/2)*(ell*(ell+d-1)+mp.mpf(d*(d-2))/4)*v(z)
        assert abs(lhs-rhs) < mp.mpf('1e-39')*max(1,abs(rhs))
        conformal += 1

exact = 0
for k, p, h, x in product(range(1,7), range(1,6), [F(1,100),F(1,3),F(2)], [F(0),F(1,5),F(3,4),F(1)]):
    ratios = [F(1,2**i) for i in range(p)]
    lam = [prod((-b/(a-b) for j,b in enumerate(ratios) if j != i), start=F(1)) for i,a in enumerate(ratios)]
    for r in range(p):
        assert sum(w*a**r for w,a in zip(lam,ratios)) == int(r==0)
        exact += 1
    def A(t):
        return x**k/prod(1+j*t*x for j in range(k+1))
    R = sum(w*A(h*a) for w,a in zip(lam,ratios))
    # Complete homogeneous symmetric polynomials by multiplying geometric series.
    H = [1]+[0]*p
    for j in range(1,k+1):
        for r in range(1,p+1):
            H[r] += j*H[r-1]
    bias = x**k-R
    cap = H[p]*x**(k+p)*h**p*prod(ratios)
    assert 0 <= bias <= cap
    exact += 1
    coeff = [F(0)]*(k*2**(p-1)+1)
    for i,(w,a) in enumerate(zip(lam,ratios)):
        for j in range(k+1):
            coeff[j*2**(p-1-i)] += w*a**(-k)*(-1)**j*comb(k,j)
    step = h/2**(p-1)
    actual = sum(c/(1+j*step*x) for j,c in enumerate(coeff))/(factorial(k)*h**k)
    assert actual == R
    assert sum(abs(c) for c in coeff) <= 2**k*sum(abs(w)*a**(-k) for w,a in zip(lam,ratios))
    assert sum(c*(1 if c>=0 else -1) for c in coeff) == sum(abs(c) for c in coeff)
    exact += 3
print(f'Talenti radial quadratures: {radial}; conformal mode checks: {conformal}; exact extrapolation assertions: {exact}; total: {radial+conformal+exact}')
