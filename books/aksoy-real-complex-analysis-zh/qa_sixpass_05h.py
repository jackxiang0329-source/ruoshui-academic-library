#!/usr/bin/env python3
"""Aksoy 第5/6轮：第3.5节习题1、2的映射和反函数回归。
数学证明在 aksoy_solutions_330_1_2.tex；本脚本只是抽样回归。
"""
import cmath
import random
import sympy as sp

z, w = sp.symbols('z w')
P = 2*z/(1-z*z)
Phi = (P-1)/(P+1)
assert sp.factor(Phi - (z*z+2*z-1)/(1+2*z-z*z)) == 0
assert sp.simplify(P.subs(z,w/(1+sp.sqrt(1+w*w))) - w) == 0
count = 2
rng = random.Random(20261025)
for _ in range(2500):
    x, y = rng.uniform(.001,.999), rng.uniform(-.999,.999)
    if x*x+y*y >= 1:
        continue
    zz = complex(x,y)
    ww = 2*zz/(1-zz*zz)
    assert ww.real > 0
    v = (ww-1)/(ww+1)
    assert abs(v) < 1
    assert abs(v-(zz*zz+2*zz-1)/(1+2*zz-zz*zz)) < 1e-12
    assert abs(ww/(1+cmath.sqrt(1+ww*ww))-zz) < 1e-10
    count += 1
for _ in range(2500):
    ww = complex(rng.uniform(.001,4),rng.uniform(-4,4))
    zz = ww/(1+cmath.sqrt(1+ww*ww))
    assert abs(zz)<1 and zz.real>0
    assert abs(2*zz/(1-zz*zz)-ww)<1e-10
    count += 1
for _ in range(2500):
    zz = complex(rng.uniform(.001,.999),rng.uniform(.001,.999))
    if abs(zz)>=1:
        continue
    F = ((1+zz*zz)/(1-zz*zz))**2
    assert F.imag>0
    assert abs((F-1j)/(F+1j))<1
    count += 1
print(f"PASS: {count} checks (2 symbolic identities + sampled domain/inverse checks)")
