#!/usr/bin/env python3
"""Independent finite numerical regression for Chapter 6 contour examples.

The exact mathematical proofs are in qc-ch06-core-contours-20261101.md.
Numerical quadrature is only an independent guard, not proof or a PDF build.
"""
from pathlib import Path
import cmath
import math

ROOT = Path(__file__).resolve().parents[1]
part1 = (ROOT / "chapters/ch06-intro-real-complex.tex").read_text(encoding="utf-8")
contour = (ROOT / "chapters/ch06-contour-integration.tex").read_text(encoding="utf-8")
main = (ROOT / "main.tex").read_text(encoding="utf-8")


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


for path in ("ch06-intro-real-complex", "ch06-paths-contours",
             "ch06-combining-domains", "ch06-contour-integration",
             "ch06-exercises"):
    check(r"\input{chapters/" + path + "}" in main,
          f"chapter 6 main input missing {path}")

for marker in (r"\int_{\gamma_1}\frac{dz}{z}", "2.618i", "3.665i",
               r"\int_\gamma z^2\,dz", r"\gamma^*",
               r"\frac1{(z-a)^2}", r"20\,000\,000\,000\,000"):
    check(marker in contour, "chapter 6 contour source marker lost: " + marker)

check("第二种建议的折线经过了一个函数无定义的点" in part1,
      "6.1 warning about the invalid path through zero was lost")

def midpoint_complex(fn, a, b, count=4000):
    h = (b - a)/count
    return h*sum((fn(a + (k + 0.5)*h) for k in range(count)), 0j)

def circle_arc(t0, t1):
    def integrand(t):
        z = 2*cmath.exp(1j*t)
        dz = 2j*cmath.exp(1j*t)
        return dz/z
    return midpoint_complex(integrand, t0, t1)

short = circle_arc(math.pi/2, -math.pi/3)
long = circle_arc(math.pi/2, 5*math.pi/3)
check(abs(short+5j*math.pi/6)<1e-11, "6.1 shorter arc sign/angle")
check(abs(long-7j*math.pi/6)<1e-11, "6.1 longer arc sign/angle")
check(abs((long-short)-2j*math.pi)<1e-11, "6.6.11 winding difference")
check(abs(short.imag+2.618)<5e-4, "6.1 short arc printed decimal")
check(abs(long.imag-3.665)<5e-4, "6.1 long arc printed decimal")

# 6.6.5 piecewise linear path 0 -> 1 -> 1+i -> i.
points = [0j,1+0j,1+1j,1j]
total = 0j
for a, b in zip(points, points[1:]):
    total += midpoint_complex(lambda t: ((1-t)*a+t*b)**2*(b-a),0,1)
check(abs(total+1j/3)<2e-8, "6.6.5 triple segment numerical integral")
check(abs((points[-1]**3-points[0]**3)/3+1j/3)<1e-12,
      "6.6.5 independent primitive check")

# 6.2.7 full value, as opposed to the author's partial solution.
def real_parameter_integrand(t):
    return cmath.exp(1j*t)*(t+1j*math.sin(t))
I = midpoint_complex(real_parameter_integrand,0,math.pi)
expected = -2-math.pi/2+1j*math.pi
check(abs(I-expected)<4e-7, "6.2.7 integral from 0 to pi mismatch")

# One full anticlockwise traversal of a circle.
a = 2-1j
r = 1.3
def circular_integrand(t,power):
    z = a+r*cmath.exp(2j*math.pi*t)
    dz = 2j*math.pi*r*cmath.exp(2j*math.pi*t)
    return dz/(z-a)**power
check(abs(midpoint_complex(lambda t:circular_integrand(t,1),0,1)
          -2j*math.pi)<1e-11, "6.6.3 simple pole")
check(abs(midpoint_complex(lambda t:circular_integrand(t,2),0,1))
          <1e-11, "6.6.3 double pole derivative")

print("Chapter 6 contour values, direction, path endpoints and source markers: PASS")
