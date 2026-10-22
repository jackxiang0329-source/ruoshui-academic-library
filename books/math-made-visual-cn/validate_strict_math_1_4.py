#!/usr/bin/env python3
"""Exact-arithmetic regression tests for independently proven results in chapters 1–4.

Finite tests supplement, and do not replace, the published proofs in the text.
"""
from fractions import Fraction


def triangular(n: int) -> int:
    return n * (n + 1) // 2


def fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


for n in range(1, 101):
    t = triangular
    assert t(n - 1) + t(n) == n * n
    assert 8 * t(n) + 1 == (2 * n + 1) ** 2
    assert t(2*n) == 3*t(n) + t(n - 1)
    assert t(2*n+1) == 3*t(n) + t(n + 1)
    assert t(3*n+1) - t(n) == (2*n+1)**2
    assert t(n - 1) + 6*t(n) + t(n+1) == (2*n+1)**2
    assert sum((-1) ** (k+1) * k * k for k in range(1,n+1)) == (-1) ** (n+1) * t(n)
    assert n*(n+1)*(n+2)*(n+3) == (n*n+3*n+1)**2 - 1
    assert sum(n*n+k for k in range(n+1)) == sum(n*n+n+k for k in range(1,n+1))

for m in range(0, 15):
    k = (3 ** (m+1) - 1) // 2
    assert sum(9**j for j in range(m+1)) == triangular(k)

for n in range(2, 35):
    fn, fm, fp = fibonacci(n),fibonacci(n-1),fibonacci(n+1)
    assert fp**3 == fn**3+fm**3+3*fm*fn*fp
    assert sum(fibonacci(j)**2 for j in range(1,n+1)) == fn*fp
    if n >= 3:
        prev = fibonacci(n-2)
        assert fp**2 == 4*fn*fm + prev**2
        assert fp**2 == 2*fn**2 + 2*fm**2 - prev**2
        assert fp**2 == 4*fm**2 + 4*fm*prev + prev**2
        assert fp**2 == 4*fn**2 - 4*fm*prev - 3*prev**2

for n in range(1, 20):
    assert sum(i+j-1 for i in range(1,n+1) for j in range(1,n+1)) == n**3
    assert sum(j*j for j in range(1,n+1)) == n*(n+1)*(2*n+1)//6
    assert sum(triangular(j) for j in range(1,n+1)) == n*(n+1)*(n+2)//6

for p in range(1, 21):
    for q in range(1, 21):
        assert Fraction(q,p+q)+Fraction(p,p+q) == 1

print("Strict math QA 1/6 OK: exact triangular, power, Fibonacci,")
print("  integer block and double-sum identities; integral coefficients.")
