#!/usr/bin/env python3
"""PD020：用整数平方不等式对照分块公式，并核对聚点构造。"""
from fractions import Fraction as Q
from math import isqrt, sqrt

checks=0
observed=0
# Independent enumerator: compare 2 sqrt(n) to the odd integer 2 floor(sqrt(n))+1.
for N in range(1,31001):
    K=isqrt(N);r=N-K*K
    observed+=(4*N < (2*K+1)**2)
    exact=(K*K+K-2)//2+min(r+1,K+1)
    assert exact==observed, N
    assert 2*observed-N==K+min(r,2*K-r)
    checks+=2
for numerator in range(0,33):
    v=Q(numerator,32)
    for K in (10,100,1000,10000):
        r=(K*v.numerator)//v.denominator
        N=K*K+r
        assert 0<=r<=K and isqrt(N)==K
        value=(K+min(r,2*K-r))/(2*sqrt(N))
        assert abs(value-float((1+v)/2))<2/K
        checks+=2
for K in (1,2,3,16,100,505):
    for r in (0,K-1,K,K+1,2*K):
        N=K*K+r
        assert isqrt(N)==K
        # Lower and upper envelopes of the numerator across the terminal block.
        exact=K+min(r,2*K-r)
        assert K<=exact<=2*K
        checks+=2
print(f"PD020：{checks} 项整数计数及数值有限检查通过")
