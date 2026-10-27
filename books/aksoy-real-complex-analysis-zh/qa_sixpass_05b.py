#!/usr/bin/env python3
"""Aksoy pass 5 follow-up: root-of-unity edge cases and Lagrange identity.

Numerical regression only: not a substitute for the written proof.
"""
import mpmath as mp
mp.mp.dps = 60
count = 0
for n in range(1, 13):
    for k in range(n):
        z = mp.exp(2j * mp.pi * k / n)
        assert abs(z**n - 1) < mp.mpf('1e-55'), (n,k)
        count += 1
assert [mp.exp(2j*mp.pi*k/1) for k in range(1)] == [1]
assert all(abs(mp.exp(2j*mp.pi*k/2)-z) < mp.mpf('1e-55') for k,z in enumerate([1,-1]))
count += 2
for n in range(16):
    for k in range(1, 19):
        theta = 2*mp.pi*k/19
        lhs = mp.fsum(mp.cos(j*theta) for j in range(n+1))
        rhs = mp.mpf('0.5') + mp.sin((n+mp.mpf('0.5'))*theta)/(2*mp.sin(theta/2))
        assert abs(lhs-rhs) < mp.mpf('1e-54'), (n,k,lhs,rhs)
        count += 1
print(f'PASS: {count} targeted checks (roots and Lagrange identity)')
