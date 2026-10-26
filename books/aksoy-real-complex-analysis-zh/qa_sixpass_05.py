#!/usr/bin/env python3
"""Aksoy QC pass 5: targeted independent numeric/exact checks, not a full proof audit."""
from fractions import Fraction
from random import Random
import mpmath as mp

mp.mp.dps = 40
passed = 0

def check(condition, label):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1

# For g(x)=exp(-abs(x)), tail over R\[-N,N] equals 2exp(-N).
for N in range(1, 13):
    left = mp.quad(lambda x: mp.exp(x), [-mp.inf, -N])
    right = mp.quad(lambda x: mp.exp(-x), [N, mp.inf])
    check(abs(left + right - 2*mp.exp(-N)) < mp.mpf('1e-36'),
          f'DCT tail N={N}')

# Example f=x^(-1/2) on (0,1]: L1 finite (integral 2), L2 divergent.
for m in range(1, 15):
    a = mp.mpf(10)**(-m)
    check(0 < 2*(1-mp.sqrt(a)) < 2, f'L1 truncation m={m}')
    check(abs(-mp.log(a) - m*mp.log(10)) < mp.mpf('1e-35'),
          f'L2 divergent truncation m={m}')

# Exact rational tests: every segment of two disk points stays within disk.
rng = Random(265330)
for i in range(50):
    while True:
        x1,y1,x2,y2=[Fraction(rng.randint(-90,90),100) for _ in range(4)]
        if x1*x1+y1*y1<1 and x2*x2+y2*y2<1:
            break
    for j in range(11):
        t=Fraction(j,10)
        x,y=(1-t)*x1+t*x2,(1-t)*y1+t*y2
        check(x*x+y*y<1,f'disk convexity {i}/{j}')

z1=(Fraction(9,10),Fraction(1,10))
z2=(Fraction(1,10),Fraction(9,10))
check(sum(a*a for a in z1)<1 and sum(a*a for a in z2)<1,'endpoints in disk')
check(Fraction(9,10)**2+Fraction(9,10)**2>1,'naive L-corner outside disk')
print(f'PASS: {passed} actual targeted tests')
