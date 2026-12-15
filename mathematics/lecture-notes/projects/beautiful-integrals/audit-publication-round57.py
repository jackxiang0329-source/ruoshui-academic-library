"""Lambert asymptotics and paired eta-product Mellin transforms."""
from fractions import Fraction as F
from math import factorial, comb
import mpmath as mp

mp.mp.dps = 55


def binomial_poly(s):
    a = [F(1)]
    for j in range(s-1):
        b = [F(0)]*(len(a)+1)
        for i,v in enumerate(a):
            b[i] -= j*v/(j+1)
            b[i+1] += v/(j+1)
        a = b
    return a


poly_checks = 0
for s in range(2, 13):
    a = binomial_poly(s)
    for l in range(0, 31):
        assert sum(v*l**p for p,v in enumerate(a)) == comb(l,s-1)
        poly_checks += 1


def c(p,r):
    j = 2*r-p
    if j < 0:
        return mp.mpf(0)
    return -mp.bernoulli(2*r)*mp.bernoulli(j)/(2*r*factorial(j))


def em(p,h,R):
    return factorial(p)*mp.zeta(p+1) - (h/2 if p==1 else 0) + sum(c(p,r)*h**(2*r) for r in range(1,R+1))


def asmp(s,h,R):
    a = binomial_poly(s)
    return sum(mp.mpf(a[p].numerator)/a[p].denominator*h**(s-p-1)*em(p,h,R) for p in range(1,s))


lambert_checks = 0
q_checks = 0
for den in (4,8,16,32):
    h = mp.mpf(1)/den
    U = [mp.mpf(j)*h for j in range(1,110*den+1)]
    inv = [1/mp.expm1(u) for u in U]
    D = {p:h*mp.fsum(u**p*v for u,v in zip(U,inv)) for p in range(1,9)}
    for p in D:
        for R in (1,2,3):
            # Numerical checks of the stated asymptotic scale, not a universal bound.
            assert abs(D[p]-em(p,h,R)) < 100*h**(2*R+2), (p,den,R)
            lambert_checks += 1
    for s in range(2,10):
        a = binomial_poly(s)
        direct = mp.fsum(h**s*mp.exp(-(s-1)*u)/(-mp.expm1(-u))**s for u in U)
        exact = sum(mp.mpf(a[p].numerator)/a[p].denominator*h**(s-p-1)*D[p] for p in range(1,s))
        assert abs(exact-direct) < mp.mpf('1e-32'), (s,den,exact-direct)
        q_checks += 1
        for R in (1,2,3):
            assert abs(direct-asmp(s,h,R)) < 100*h**(2*R+2), (s,den,R)
            q_checks += 1
        if s==2:
            assert abs(direct-(mp.zeta(2)-h/2+h*h/24)) < mp.mpf('1e-32')
            q_checks += 1


def eta(v):
    # Direct product at positive imaginary argument; exponential tail < exp(-145).
    q = mp.exp(-2*mp.pi*v)
    K = int(mp.ceil(145/(2*mp.pi*v)))
    return mp.exp(-mp.pi*v/12 + mp.fsum(mp.log1p(-q**j) for j in range(1,K+1)))


def Feta(u):
    return eta(u)**6*eta(9*u)**3/eta(3*u)**3


def Geta(u):
    return eta(9*u)**6*eta(u)**3/eta(3*u)**3


eta_checks = 0
for u in [mp.mpf(j)/30 for j in range(1,31)]+[mp.mpf(2),mp.mpf(5),mp.mpf(10)]:
    lhs = Feta(u)
    rhs = 3**(-mp.mpf(3)/2)*u**(-3)*Geta(1/(9*u))
    assert abs(lhs/rhs-1) < mp.mpf('1e-48'), u
    eta_checks += 1
    lhs = Geta(u)
    rhs = 3**(-mp.mpf(9)/2)*u**(-3)*Feta(1/(9*u))
    assert abs(lhs/rhs-1) < mp.mpf('1e-48'), u
    eta_checks += 1

# Independent composite trapezoidal rules on the log-coordinate interval.
# The two kernels use different grids. This is a double-precision integration
# check, separate from the high-precision pointwise product tests.
from math import exp, log1p, pi, ceil, fsum


def eta_float(v):
    q = exp(-2*pi*v)
    K = ceil(42/(2*pi*v))
    return exp(-pi*v/12 + fsum(log1p(-q**j) for j in range(1,K+1)))


def mellin_grid(order,partner):
    result = []
    for j in range(order+1):
        u = exp(-4+8*j/order)/3
        a,b,c = (eta_float(v) for v in (u,3*u,9*u))
        weight = (8/order)*(0.5 if j in (0,order) else 1)
        result.append((u,weight*(c**6*a**3 if partner else a**6*c**3)/b**3))
    return result


Fgrid = mellin_grid(512,False)
Ggrid = mellin_grid(640,True)
mellin_checks = 0
for s in (0,0.5,1,2,1+1j):
    mf = sum(w*u**s for u,w in Fgrid)
    mg = sum(w*v**(3-s) for v,w in Ggrid)
    assert abs(mf-3**(4.5-2*s)*mg) < 2e-12*max(1,abs(mf)), (s,mf,mg)
    mellin_checks += 1
print(f'Exact binomial checks: {poly_checks}; Lambert asymptotics: {lambert_checks}; q-zeta checks: {q_checks}; eta inversion: {eta_checks}; Mellin checks: {mellin_checks}; total: {poly_checks+lambert_checks+q_checks+eta_checks+mellin_checks}')
