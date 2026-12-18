#!/usr/bin/env python3
"""第48批独立交叉核验：有限导数、积分尾差与双槽功。数值抽检不替代解析证明。"""
import mpmath as mp
import sympy as sp

x, u = sp.symbols("x u")
poly = u
for r in range(1, 17):
    coeffs = sp.Poly(poly, u)
    assert coeffs.degree() == r and coeffs.LC() > 0
    assert all(c >= 0 for c in coeffs.all_coeffs())
    poly = sp.expand((1 + u*u) * sp.diff(poly, u))
t = [sp.S.Zero, sp.S.One]
for k in range(2, 9):
    t.append(sum(t[i]*t[k-i] for i in range(1, k))/(2*k-1))
sinc = sum((-1)**j*x**(2*j)/sp.factorial(2*j+1) for j in range(9))
cosine = sum((-1)**j*x**(2*j)/sp.factorial(2*j) for j in range(9))
direct = sp.Poly(sp.series(sp.log(sinc) - sp.log(cosine), x, 0, 17).removeO(), x)
for k in range(1, 9):
    c = t[k]/(2*k)*(1-sp.Rational(1, 4**k-1))
    assert c > 0 and c == direct.nth(2*k)
    assert t[k] == sp.series(sp.tan(x), x, 0, 2*k).removeO().coeff(x, 2*k-1)

mp.mp.dps = 65
for m in range(1, 9):
    previous = mp.mpf(str(sp.N(direct.nth(2*m), 65)))
    for z in map(mp.mpf, (".07", ".3", ".8", "1.2", "1.56")):
        current = (mp.log(mp.tan(z)/z) - sum(
            mp.mpf(str(sp.N(direct.nth(2*k), 65)))*z**(2*k) for k in range(1, m)
        ))/z**(2*m)
        assert current > previous
        previous = current

alpha = 1/(3*mp.pi**3)
beta = mp.mpf(29)/(60*mp.pi**5) - alpha/2
def peak(k):
    b = (mp.mpf(k)+mp.mpf(".5"))*mp.pi
    # Solve the equivalent, nonsingular root equation in the small distance d.
    d = mp.findroot(lambda d: (b-d)*mp.sin(d)-mp.cos(d), (1/b, 2/b))
    assert 0 < d < mp.pi/2
    return b, mp.atan(mp.sin(d))

for k in (25, 50, 100, 250, 1000):
    b, a = peak(k)
    assert abs(b**5*(a-1/b-1/(6*b**3))-mp.mpf(29)/120) < 1/b**2
for n in (25, 50, 100):
    M = 4*n
    # Finite tail only: compare against the exact integral between cell endpoints.
    finite = 2*mp.fsum(a-1/b for b,a in (peak(k) for k in range(n, M)))
    predicted = alpha/2*(mp.mpf(n)**-2-mp.mpf(M)**-2) + beta/4*(mp.mpf(n)**-4-mp.mpf(M)**-4)
    assert abs(finite-predicted) < mp.mpf(".004")/n**6

r = (mp.sqrt(5)-1)/2
power = lambda q: mp.sqrt(q) + q - 1
recouped = -mp.quad(power, [0, r*r])
required = mp.quad(power, [r*r, 1])
tol = mp.mpf("1e-60")
assert abs(power(r*r)) < tol
assert abs(recouped-(4-5*r)/6) < tol
assert abs(required-(5-5*r)/6) < tol
assert abs(required-recouped-mp.mpf(1)/6) < tol
for j in range(1, 32):
    d = min(r*r, 1-r*r)*j/33
    assert power(r*r-d)<0<power(r*r+d)
print("第48批：16个导数多项式、16个系数、40个余项值；5个驻点高阶值、3个有限尾段；双槽积分与31组换向检查通过。")

