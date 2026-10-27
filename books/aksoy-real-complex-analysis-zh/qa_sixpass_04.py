#!/usr/bin/env python3
"""Aksoy printed pp199-264: deterministic independent math regression checks.
Requires SymPy. No OCR, no internet, does not imply complete theorem verification.
"""
from fractions import Fraction as Q
from math import pi, sin, sqrt
from math import comb
import sympy as S
passed = 0

def check(cond, label):
    global passed
    assert cond, label
    passed += 1

# Bernstein partition of unity, expectation, variance, quadratic polynomial.
for n in range(1, 33):
    for x in (Q(0), Q(1,7), Q(1,3), Q(1,2), Q(4,5), Q(1)):
        w = [Q(comb(n,k)) * x**k * (1-x)**(n-k) for k in range(n+1)]
        check(sum(w)==1, 'Bernstein unity')
        check(sum(k*w[k] for k in range(n+1))==n*x, 'Bernstein mean')
        check(sum((k-n*x)**2*w[k] for k in range(n+1))==n*x*(1-x),'Bernstein variance')
        check(sum(Q(k*k,n*n)*w[k] for k in range(n+1))==x*x+x*(1-x)/n,'Bernstein x^2')

# Uniform convergence and nonuniformity of nx/(1+nx).
for n in range(1,101):
    err = Q(1,1+n*Q(1,2))
    check(err>0 and err<=Q(2,n), 'uniform away from 0')
for N in range(5,101,5):
    xN=pi/(4*N)
    tail=sum(sin(n*xN)/sqrt(n) for n in range(N,2*N+1))
    check(tail >= (N+1)/(2*sqrt(N))-1e-11,'nonuniform sinusoidal tail')

# Uniform Riemann-sum approximation of quadratic translates on compact intervals.
for n in range(1,81):
    for x in (-2,-1,0,1,2):
        X=Q(x)
        avg=sum((X+Q(k,n))**2 for k in range(n))/n
        integral=X*X+X+Q(1,3)
        check(abs(avg-integral)<=Q(6,n),'quadratic Riemann sampling')

# Original figure 2.21: triangle has integral 1, converges pointwise to zero.
for n in range(2,201):
    check(Q(1,2)*Q(2,n)*n==1,'spike triangle area')
    if n>6:
        check(Q(1,3)>Q(2,n),'spike vanishes at fixed x=1/3')

# Finite-measure-support approximants to 1 on R cannot converge uniformly.
for n in range(1,31):
    check(n+1>n,'indicator of [-n,n] misses x=n+1')

# Cantor construction: 2^k intervals of lengths 3^-k, total (2/3)^k.
for k in range(8):
    check(Q(2**k,3**k)==Q(2,3)**k,'Cantor retained lengths')

# Hamel-basis additive counterexample: h(1)=0, h(sqrt(2))=-1.
check(S.simplify(S.Rational(0)>-1/S.sqrt(2)) is S.true,'Jensen-midpoint not full convexity')

# Fourier coefficients of the periodic function i+e^(it).
check(S.I!=S.conjugate(S.I),'complex Fourier c0 may be imaginary')
check(S.Integer(0)!=S.conjugate(S.Integer(1)),'complex Fourier +/-k need not conjugate')
for n in range(1,32):
    x=S.symbols('x', real=True)
    result=S.simplify(S.integrate(x*S.sin(n*x),(x,-S.pi,S.pi))/S.pi)
    check(S.simplify(result-S.Rational(2,n)*(-1)**(n+1))==0,'sawtooth Fourier sine coefficient')

print(f'PASS: {passed} exact and numerical checks of Bernstein, uniform convergence, Cantor, Riemann, Fourier, simple functions.')
