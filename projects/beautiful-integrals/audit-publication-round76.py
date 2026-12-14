"""Exact algebraic regression for Hurwitz Mellin subtraction (I133/I139)."""
from fractions import Fraction as F
from math import comb, factorial

M = 20
# Bernoulli numbers from the binomial recurrence.
B = [F(1)]
for n in range(1, M+1):
    B.append(-sum(comb(n+1,j)*B[j] for j in range(n))/(n+1))


def bern(n, a):
    return sum(comb(n,j)*B[j]*a**(n-j) for j in range(n+1))


def coeff(a):
    # Independent formal division: (e^t-1)/t times the regularized kernel.
    c = []
    for n in range(M+1):
        c.append((1-a)**n/factorial(n)-sum(c[j]/factorial(n-j+1) for j in range(n)))
    return c


checks = 0
for a in [F(i,j) for j in (1,2,3,5,7) for i in range(1,9)]:
    c = coeff(a)
    for n in range(M+1):
        assert c[n] == bern(n,1-a)/factorial(n)
        assert sum(c[j]/factorial(n-j+1) for j in range(n+1)) == (1-a)**n/factorial(n)
        assert bern(n,1-a) == (-1)**n*bern(n,a)
        checks += 3
    assert c[0] == 1 and c[1] == F(1,2)-a
    checks += 1
    for n in range(M):
        z = (-1)**n*factorial(n)*c[n+1]
        assert z == -bern(n+1,a)/(n+1)
        assert z+bern(n+1,a+1)/(n+1) == a**n
        checks += 2
        for d in (2,3,5):
            # Hurwitz multiplication identity at s=-n.
            assert sum(-bern(n+1,(a+j)/d)/(n+1) for j in range(d)) == F(d)**(-n)*z
            checks += 1
# Exact reference values and the half-integer specialization in I139.
assert B[:7] == [F(1),F(-1,2),F(1,6),F(0),F(-1,30),F(0),F(1,42)]
checks += 1
for n in range(M):
    z = -bern(n+1,F(1))/(n+1)
    assert -bern(n+1,F(1,2))/(n+1) == (F(2)**(-n)-1)*z
    checks += 1
# I137 at s=0: finite sum + boundary correction, independent of N.
for a in (F(1,3),F(1),F(5,2)):
    for N in range(21):
        assert F(N+1)-(N+a)-F(1,2) == coeff(a)[1]
        checks += 1
print(f'Hurwitz Mellin coefficients: {checks} exact rational assertions passed')
