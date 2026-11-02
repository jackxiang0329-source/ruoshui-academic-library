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

# Original printed PDF pp139 and 144 show different figures:
# 6.6.5 has red 0->1->1+i->i steps inside a gray panel;
# 6.6.11 has two separate gray panels with clockwise and CCW arcs.
for needle in (
    "原PDF第139页三段折线",
    r"\draw[very thick,red!80!black,->](0,0)--(1,0)",
    r"\draw[very thick,red!80!black,->](1,0)--(1,1)",
    r"\draw[very thick,red!80!black,->](1,1)--(0,1)",
    "(-.47,-.30)rectangle(1.45,1.41)",
    "原PDF第144页分别有两幅灰框图",
    "(-2.35,-2.25)rectangle(2.62,2.38)",
    "(90:2)arc(90:-60:2)",
    "(90:2)arc(90:300:2)",
    r"\node[red!75!black,font=\scriptsize]at(1.20,.70){$\gamma_1$}",
    r"\node[red!75!black,font=\scriptsize]at(-.90,.67){$\gamma_2$}",
):
    check(needle in contour,
          "6.6 original red contour/double framed arcs source lost: " + needle)

check("第二种建议的折线经过了一个函数无定义的点" in part1,
      "6.1 warning about the invalid path through zero was lost")

# The original PDF pp123-124 contains THREE framed figures:
# four different routes (red chord, blue via zero, green via 1+2i,
# and black shorter arc), then separately the short and long arcs.
check(part1.count(r"\begin{tikzpicture}") == 3,
      "6.1 must preserve all three original p123-124 figures")
for mark in (
    "(90:2) arc (90:-60:2)",
    "(90:2) arc (90:300:2)",
    r"\draw[red!85!black,thick] (0,2)--(1,-1.7320508);",
    r"\draw[blue!75!black,thick] (0,2)--(0,0)--(1,-1.7320508);",
    r"\draw[green!55!black,thick] (0,2)--(1,2)--(1,-1.7320508);",
    "(-2.28,-2.28) rectangle (2.28,2.28)"
):
    check(mark in part1, "6.1 original four-route/arc geometry missing: " + mark)
# Four alternatives share the endpoint on |z|=2; only the blue one
# crosses the pole at z=0, while the two arc integrals differ by 2pi i.
z0 = complex(0,2)
z1 = complex(1,-math.sqrt(3))
check(abs(abs(z0)-2)<1e-12 and abs(abs(z1)-2)<1e-12,
      "6.1 illustrated short/long arcs do not share radius two")
check(abs(z1-2*cmath.exp(-1j*math.pi/3)) < 1e-12,
      "6.1 endpoint angle must be -pi/3")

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
