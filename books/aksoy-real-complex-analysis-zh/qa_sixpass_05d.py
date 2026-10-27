#!/usr/bin/env python3
"""Aksoy pass 5: figure 3.28, sine map from upper half vertical strip to H.
Numerical regression only; does not replace proof or full manuscript compilation.
"""
import math
import random
import cmath

R = random.Random(20261025)
checks = 0

# For z in S = {-pi/2 < Re z < pi/2, Im z > 0}, Im(sin z)>0.
for _ in range(500):
    x = R.uniform(-1.55, 1.55)
    y = R.uniform(0.02, 4.0)
    w = cmath.sin(complex(x, y))
    assert w.imag > 0
    assert abs(w.imag - math.cos(x) * math.sinh(y)) < 2e-12
    checks += 2

# Solve sin(x+iy)=u+iv (v>0) by t=sinh(y)^2:
# t^2 + (1-u^2-v^2)t-v^2=0, unique positive root.
for _ in range(500):
    u = R.uniform(-12.0, 12.0)
    v = R.uniform(0.05, 12.0)
    b = 1-u*u-v*v
    t = (2*v*v)/(math.sqrt(b*b+4*v*v)+b) if b >= 0 else (-b+math.sqrt(b*b+4*v*v))/2
    assert t > 0
    y = math.asinh(math.sqrt(t))
    x = math.asin(u / math.sqrt(1+t))
    assert -math.pi/2 < x < math.pi/2 and y > 0
    assert abs(cmath.sin(complex(x,y)) - complex(u,v)) < 5e-11
    checks += 3

# Boundary images: lower edge maps into (-1,1), vertical edges to real rays.
for _ in range(100):
    x = R.uniform(-1.56, 1.56)
    y = R.uniform(0, 3)
    assert abs(cmath.sin(complex(x, 0)).imag) < 1e-14
    assert abs(cmath.sin(complex(math.pi/2, y)).imag) < 1e-12
    assert abs(cmath.sin(complex(-math.pi/2, y)).imag) < 1e-12
    checks += 3

print(f"PASS: {checks} numerical assertions (sine map and inverse, fig. 3.28)")
