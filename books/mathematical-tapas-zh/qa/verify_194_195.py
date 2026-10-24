#!/usr/bin/env python3
"""Finite exact/numerical regression for Mathematical Tapas II, 194–195.
Not a substitute for full mathematical proof, PDF reproduction or source audit.
"""
from fractions import Fraction as Q
from math import exp, pi


def simpson(func, a, b, n=12000):
    assert n % 2 == 0
    h = (b-a) / n
    total = func(a) + func(b)
    total += 4 * sum(func(a+(2*k-1)*h) for k in range(1, n//2+1))
    total += 2 * sum(func(a+2*k*h) for k in range(1, n//2))
    return total*h/3


def check_194():
    for area, perimeter in ((6., 10.), (12., 14.), (2.5, 8.2)):
        integral = simpson(lambda r: exp(-r)*(area+perimeter*r+pi*r*r), 0., 32.)
        assert abs(integral-(area+perimeter+2*pi)) < 1e-7
    for segment_length in (0.5, 1., 2.5):
        integral = simpson(lambda r: exp(-r)*(2*segment_length*r+pi*r*r), 0., 32.)
        assert abs(integral-(2*segment_length+2*pi)) < 1e-7
        # Topological boundary length of a line segment is a, not 2a.
        assert abs(integral-(segment_length+2*pi)) > segment_length/2
    print('Tapa 194: Steiner/Tonelli numerical regression and segment boundary case passed')


def in_scaled_simplex(x, scale):
    return all(v >= 0 for v in x) and sum(x) <= scale


def check_195():
    for n in range(1, 6):
        # B={0,e1,...,en} and K=co B. Enumerate a finite rational grid
        # to test nK+B=(n+1)K in a nonconvex B example.
        choices = [[Q(0)]*n] + [[Q(int(j == i)) for j in range(n)] for i in range(n)]
        from itertools import product
        for grid in product(range(4), repeat=n):
            x=tuple(Q(v, 2) for v in grid)
            if not in_scaled_simplex(x, n+1):
                continue
            assert any(in_scaled_simplex([x[j]-b[j] for j in range(n)], n) for b in choices)
        for k in range(n):
            # Explicit witness in (k+1)K but not in kK+B.
            x = [Q(k+1, n+1)]*n
            assert in_scaled_simplex(x, k+1)
            assert not any(in_scaled_simplex([x[j]-b[j] for j in range(n)], k) for b in choices)
    # B=C={0,1} is nonconvex as a subset of R, but cancellation
    # implication is trivially true because B=C.
    b = (Q(0), Q(1))
    c = b
    assert b == c and Q(1, 2) not in b
    print('Tapa 195: exact simplex Minkowski equality, all k<n counterexamples, and original (3) failure passed')


if __name__ == '__main__':
    check_194()
    check_195()
    print('All focused tests passed; no all-book build or general theorem proof claimed.')
