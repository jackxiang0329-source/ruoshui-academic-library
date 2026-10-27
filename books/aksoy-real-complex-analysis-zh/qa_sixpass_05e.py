"""Aksoy 第5/6轮续审：p329-330 图3.29-3.30、习题3/8/9 的定点数值回归。

这不是对一般数学命题的形式证明，也不是全书TeX编译。
"""
import cmath
import math
import random

rng = random.Random(20261025)
checks = 0

def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1

def near(a, b, eps=1e-9):
    return abs(a-b) <= eps

# 习题8：三点对应与行列式非退化。
maps = [
    (lambda z: 1j*z, (0j, 1j, "inf")),
    (lambda z: 2*z/(z+1), (0j, 1+0j, 2+0j)),
    (lambda z: (z+1j)/(z-1), (-1j, None, 1+0j)),
    (lambda z: (z+1)/(z-1), (-1+0j, None, 1+0j)),
]
for idx, (f, expected) in enumerate(maps):
    for z, w in [(0j, expected[0]), (1+0j, expected[1])]:
        if w is None:
            check(abs(f(1+1e-8))>1e7, f'8/{idx}/pole')
            continue
        check(near(f(z), w), f'8/{idx}/finite')
    check(abs(f(1e10))>1e9 if expected[2]=='inf' else near(f(1e10), expected[2]), f'8/{idx}/infinity')

# 习题3：实轴、半径2的圆、虚轴。
for k in range(200):
    x = rng.uniform(-9, 9)
    if abs(x+1) < 1e-5:
        continue
    w = (x-1)/(x+1)
    check(abs(w.imag if isinstance(w, complex) else 0) < 1e-12 and not near(w, 1), '3/real')
    z = 2*cmath.exp(2j*math.pi*rng.random())
    w = (z-1)/(z+1)
    check(near(abs(w-5/3), 4/3), '3/circle')
    z = 1j*rng.uniform(-20, 20)
    w = (z-1)/(z+1)
    check(near(abs(w), 1) and not near(w, 1), '3/imaginary')

# 习题9：开圆盘内各像域，及边界除去极点后的几何方程。
for k in range(300):
    r = math.sqrt(rng.random())*0.999
    t = 2*math.pi*rng.random()
    z = 2+r*cmath.exp(1j*t)
    w = z-2j
    check(abs(w-(2-2j)) < 1, '9a/interior')
    w = 3j*z
    check(abs(w-6j) < 3, '9b/interior')
    w = (z-2)/(z-1)
    check(w.real < 0.5, '9c/interior')
    w = (z-4)/(z-3)
    check(w.real > 1.5, '9d/interior')
    w = 1/z
    check(abs(w-2/3) < 1/3, '9e/interior')
for k in range(200):
    t = 2*math.pi*(k+0.35)/200
    z = 2+cmath.exp(1j*t)
    check(near(abs((z-2j)-(2-2j)), 1), '9a/boundary')
    check(near(abs(3j*z-6j), 3), '9b/boundary')
    check(near(((z-2)/(z-1)).real, 0.5), '9c/boundary')
    check(near(((z-4)/(z-3)).real, 1.5), '9d/boundary')
    check(near(abs(1/z-2/3), 1/3), '9e/boundary')

# 图3.29：0<|z|<1、0<arg z<pi 的主值对数像。
for k in range(250):
    r = 0.001+0.998*rng.random()
    theta = 0.001+(math.pi-0.002)*rng.random()
    z = r*cmath.exp(1j*theta)
    w = cmath.log(z)
    check(w.real < 0, '3.29/left')
    check(0 < w.imag < math.pi, '3.29/strip')
    check(near(cmath.exp(w), z), '3.29/inverse')

# 图3.30：Q -> 上半圆盘 -> 第一象限 -> 上半平面。
for k in range(250):
    r = 0.001+0.998*rng.random()
    theta = 0.001+(math.pi/2-0.002)*rng.random()
    z = r*cmath.exp(1j*theta)
    u = z*z
    v = (1+u)/(1-u)
    w = v*v
    check(abs(u)<1 and u.imag>0, '3.30/square1')
    check(v.real>0 and v.imag>0, '3.30/cayley')
    check(w.imag>0, '3.30/square2')

print(f'PASS: {checks} targeted deterministic numerical assertions')
