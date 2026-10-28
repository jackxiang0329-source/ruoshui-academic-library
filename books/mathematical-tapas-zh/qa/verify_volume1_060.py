#!/usr/bin/env python3
"""Exact symbolic proof regression for Mathematical Tapas I, Tapa 60.

Uses a formal monomial pair a*x^p*log(x)+b*x^p with rational a,b.
Independent of SymPy or numerical differentiation. Source guards run only
inside a complete repository checkout; --math-only verifies the algebra.
"""
from fractions import Fraction as F
from pathlib import Path
import math
import sys

ROOT = Path(__file__).resolve().parents[1]

def falling(n,k):
    return math.factorial(n)//math.factorial(n-k)

def harmonic(n):
    return sum((F(1,j) for j in range(1,n+1)), F(0))

def check_math():
    for n in range(1,21):
        exponent=n
        log_coeff=F(1)
        plain_coeff=F(0)
        for k in range(0,n+6):
            if k<=n:
                factor=falling(n,k)
                assert exponent==n-k
                assert log_coeff==factor,(n,k,log_coeff)
                assert plain_coeff==factor*(harmonic(n)-harmonic(n-k)),(n,k)
            else:
                m=k-n
                assert exponent==-m
                assert log_coeff==0
                assert plain_coeff==(-1)**(m-1)*math.factorial(n)*math.factorial(m-1)
            # Differentiate a*x^p log(x)+b*x^p exactly.
            plain_coeff,log_coeff=(log_coeff+exponent*plain_coeff,
                                   exponent*log_coeff)
            exponent-=1
    assert all(harmonic(n)-F(1,n)==harmonic(n-1) for n in range(2,20))
    approximations=[float(harmonic(n))-math.log(n) for n in (10,100,1000,10000)]
    assert all(approximations[i]>approximations[i+1] for i in range(3))
    assert 0.577<approximations[-1]<0.578
    print('PASS Tapa60: 20 orders, all k<=n and five orders k>n, exact Fraction symbolic checks')
    print('PASS Tapa60: H_n-log(n) trends to Euler-Mascheroni constant')

def check_source():
    path=ROOT/'chapters/volume1-problems-001-074.tex'
    s=path.read_text(encoding='utf-8')
    assert '适用范围及完整归纳证明' in s
    assert r'(n)_{k+1}' in s
    assert r'f^{(n+m)}(x)' in s
    assert r'H_n-\log n' in s

if __name__=='__main__':
    check_math()
    if '--math-only' not in sys.argv:
        check_source()
    print('No claim of complete first-volume proof/PDF acceptance.')
