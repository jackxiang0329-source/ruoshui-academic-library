#!/usr/bin/env python3
"""Exact Hermite orthogonality and finite Fourier eigenvalue sanity checks.

Finite computational checks only; they do not establish L2 completeness.
"""
from fractions import Fraction as Q
from cmath import exp as cexp
from math import pi, exp, sqrt


def derive(p):
    return [Q(i)*p[i] for i in range(1, len(p))]


def hermites(limit):
    polynomials=[[Q(1)]]
    for n in range(limit):
        p=polynomials[-1]
        nextp=[Q(0)]+p
        deriv=derive(p)
        for i,v in enumerate(deriv):
            nextp[i]-=v
        polynomials.append(nextp)
    return polynomials


def value(p,x):
    return sum((coef*x**k for k,coef in enumerate(p)),Q(0))


def gaussian_moment(n):
    if n%2:return Q(0)
    r=Q(1)
    for k in range(1,n//2+1):r*=2*k-1
    return r


def polynomial_integral(p,q):
    return sum((a*b*gaussian_moment(i+j) for i,a in enumerate(p) for j,b in enumerate(q)),Q(0))


def check_orthogonality():
    ps=hermites(7)
    assert ps[6]==[Q(-15),0,Q(45),0,Q(-15),0,Q(1)]
    for i in range(7):
        for j in range(7):
            v=polynomial_integral(ps[i],ps[j])
            if i==j:
                factorial=Q(1)
                for k in range(1,i+1):factorial*=k
                assert v==factorial
            else:assert v==0
    print('Tapa208: H6 and exact Gaussian Hermite orthogonality n<=6 passed')


def simpson_integral(func,a,b,n=2400):
    h=(b-a)/n
    total=func(a)+func(b)
    for j in range(1,n):total+=(4 if j%2 else 2)*func(a+j*h)
    return total*h/3


def check_fourier():
    ps=hermites(4)
    for n in range(4):
        p=ps[n]
        def h(x):
            return (-2*sqrt(pi))**n*exp(-pi*x*x)*sum(float(coef)*(2*sqrt(pi)*x)**j for j,coef in enumerate(p))
        for frequency in (0,0.3,1.1):
            integral=simpson_integral(lambda x:cexp(-2j*pi*x*frequency)*h(x),-6,6)
            want=(-1j)**n*h(frequency)
            assert abs(integral-want)<5e-8,(n,frequency,integral,want)
    print('Tapa208: numerical Fourier eigenvalues n=0..3 and 3 frequencies passed')


if __name__=='__main__':
    check_orthogonality()
    check_fourier()
    print('Not a general proof of Plancherel, Fourier isometry, or L2 completeness.')
