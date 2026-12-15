"""Independent Pollaczek quadrature and exact Richardson moment certificates."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
import mpmath as mp

mp.mp.dps = 35
count = 0
for lam, phi in [(mp.mpf('0.5'), mp.pi/2), (mp.mpf('1.5'), mp.pi/3), (mp.mpf('0.75'), 2*mp.pi/3), (mp.mpf('2'), mp.pi/4)]:
    s, c = mp.sin(phi), mp.cos(phi)
    def weight(t):
        return mp.exp((2*phi-mp.pi)*t)*abs(mp.gamma(lam+1j*t))**2*(2*s)**(2*lam)/(2*mp.pi*mp.gamma(2*lam))
    u = [mp.quad(lambda t: t**j*weight(t), [-mp.inf, 0, mp.inf]) for j in range(7)]
    for v, w in [(u[0], 1), (u[1], -lam*c/s), (u[2]-u[1]**2, lam/(2*s*s))]:
        assert abs(v-w) < mp.mpf('1e-27')
        count += 1
    pol = [[mp.mpf(1)], [lam*c/s, mp.mpf(1)]]
    for n in range(1, 3):
        p = [mp.mpf(0)] + pol[n]
        for j, v in enumerate(pol[n]): p[j] += (n+lam)*c/s*v
        for j, v in enumerate(pol[n-1]): p[j] -= n*(n+2*lam-1)/(4*s*s)*v
        pol.append(p)
    for n in range(4):
        for m in range(n+1):
            val = sum(a*b*u[i+j] for i,a in enumerate(pol[n]) for j,b in enumerate(pol[m]))
            want = 0 if n != m else factorial(n)*mp.rf(2*lam,n)/(4*s*s)**n
            assert abs(val-want) < mp.mpf('1e-26')*max(1, abs(want))
            count += 1
print(f'Pollaczek quadrature assertions: {count}')
rich = 0
for k, h, x in product(range(1,9), [F(1,100),F(1,10),F(1,2),F(2)], [F(0),F(1,7),F(1,3),F(2,3),F(1)]):
    def A(step):
        return sum((-1)**j*comb(k,j)/(1+j*step*x) for j in range(k+1))/(factorial(k)*step**k)
    a, b = A(h), A(h/2)
    assert a == x**k/prod(1+j*h*x for j in range(k+1))
    assert b == x**k/prod(1+j*h*x/2 for j in range(k+1))
    err = x**k-2*b+a
    B = F(sum(range(k+1))**2+sum(j*j for j in range(k+1)),2)
    assert 0 <= err <= B*h*h*x**(k+2)/2
    weights = [F(0)]*(2*k+1)
    for j in range(k+1):
        weights[j] += 2**(k+1)*(-1)**j*comb(k,j)
        weights[2*j] -= (-1)**j*comb(k,j)
    assert sum(weights[j]/(1+j*h*x/2) for j in range(2*k+1))/(factorial(k)*h**k) == 2*b-a
    assert sum(abs(w) for w in weights) <= (2**(k+1)+1)*2**k
    rich += 5
print(f'Richardson exact assertions: {rich}; total: {count+rich}')
