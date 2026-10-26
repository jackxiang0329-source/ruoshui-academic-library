"""Aksoy 第5轮 p327-328 图3.25-3.27 映射定点回归。数值抽样不代替解析证明。"""
from math import pi, sin, cos
from random import Random
r = Random(20261025)
n = 0
for _ in range(250):
    radius = 0.001 + 0.998*r.random()
    angle = 0.001 + (pi/2 - 0.002)*r.random()
    z = radius*complex(cos(angle), sin(angle))
    w = z*z
    assert abs(w) < 1 and w.imag > 0
    assert abs(w**0.5-z) < 1e-11
    n += 2
for _ in range(250):
    radius = 0.001 + 100*r.random()
    angle = 0.001 + (pi/2 - 0.002)*r.random()
    z = radius*complex(cos(angle), sin(angle))
    w = z*z
    assert w.imag > 0
    assert abs(w**0.5-z) < 1e-10
    n += 2
for _ in range(250):
    radius = 0.001 + 0.998*r.random()
    angle = 0.001 + (pi-0.002)*r.random()
    z = radius*complex(cos(angle), sin(angle))
    w = (1+z)/(1-z)
    assert w.real > 0 and w.imag > 0
    assert abs((w-1)/(w+1)-z) < 1e-11
    assert abs(w.real - (1-abs(z)**2)/abs(1-z)**2) < 1e-10
    assert abs(w.imag - 2*z.imag/abs(1-z)**2) < 1e-10
    n += 4
print(f"PASS: {n} domain/inverse/coordinate assertions (fixed seed)")
