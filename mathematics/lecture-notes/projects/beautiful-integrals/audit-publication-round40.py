"""Exact Fourier spectral moments and rank-two spherical root-weight checks."""
from fractions import Fraction as F
from math import comb, factorial

fourier = sphere = 0
for n in range(1, 101):
    weights = [comb(n,m)**2 for m in range(n+1)]
    frequencies = [2*m-n for m in range(n+1)]
    z = sum(weights)
    assert z == comb(2*n,n)
    assert sum(w*k for w,k in zip(weights,frequencies)) == 0
    assert F(sum(w*k*k for w,k in zip(weights,frequencies)), z) == F(n*n,2*n-1)
    fourier += 3

# On S^1, x=sin(theta)^2 in each quadrant yields
# 2*integral_0^1 x^(a-1)*(1-x)^(a-1)*(1-2*x)^(2*g) dx.
for a in range(1,13):
    for g in range(9):
        direct = 2*sum(F(comb(2*g,j)*(-2)**j*factorial(a+j-1)*factorial(a-1),factorial(2*a+j-1)) for j in range(2*g+1))
        product = F(2*factorial(a-1)*factorial(a+g-1)*factorial(2*g),factorial(g)*factorial(2*a+2*g-1))
        assert direct == product > 0
        sphere += 1
print(f'I112 exact spectral assertions: {fourier}; I241 rank-two exact integral assertions: {sphere}; total: {fourier+sphere}')
