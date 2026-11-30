#!/usr/bin/env python3
"""Check the editable figure inventory and reproduce the caption examples."""
from cmath import exp, log, phase, sin, sqrt as complex_sqrt
from math import asinh, atan2, cosh, factorial, fsum, isclose, pi, sinh, sqrt, tau
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
figures = re.findall(r"(?m)^\\ComplexFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\ComplexFigure.+\}\{([^{}]+)\}$", main)
assert [int(name[:3]) for name in figures] == list(range(1, 101))
assert len(labels) == len(set(labels)) == len(figures)
import hashlib
import sys

pattern = re.compile(
    r"^% BEGIN ([\w-]+) sha=([a-f0-9]{40}) bytes=(\d+)\n"
    r"\\expandafter\\def\\csname AtlasSource@\1\\endcsname\{%\n"
    r"(.*?)^\}% END \1\n", re.M | re.S)
bundles = ["001-017", "018-034", "035-051", "052-068", "069-084", "085-100"]
assert sorted(p.name for p in (ROOT / "figures").glob("*.tex")) == [
    f"batch-{key}.tex" for key in bundles]
assert re.findall(r"\\input\{figures/batch-([^{}]+)\.tex\}", main) == bundles
assert r"\csname AtlasSource@#1\endcsname" in main
sources = {}
for key in bundles:
    text = (ROOT / "figures" / f"batch-{key}.tex").read_bytes().decode("utf-8")
    matches = list(pattern.finditer(text))
    first, last = map(int, key.split("-"))
    assert [int(m[1][:3]) for m in matches] == list(range(first, last + 1))
    assert text[matches[0].start():] == "".join(m[0] for m in matches)
    for match in matches:
        name, sha, size, source = match.groups()
        raw = source.encode("utf-8")
        digest = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
        assert len(raw) == int(size) and digest == sha, name
        assert name not in sources, name
        assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
        assert r"\includegraphics" not in source, name
        sources[name] = source
assert list(sources) == figures
if len(sys.argv) > 1:
    if len(sys.argv) == 3 and sys.argv[1] == "--extract" and sys.argv[2] in sources:
        sys.stdout.buffer.write(sources[sys.argv[2]].encode("utf-8"))
        sys.exit(0)
    raise SystemExit("Usage: check_atlas.py [--extract FIGURE_NAME]")

# 001--006: plane geometry, principal argument, and regions.
z = 3+2j
assert isclose(abs(z)**2, 13)
assert isclose(phase(z), atan2(2,3))
assert isclose(phase(z)*180/pi, 33.69, abs_tol=.001)
z = 2+1j
assert (z+z.conjugate())/2 == 2 and abs(z) == abs(z.conjugate())
assert isclose(phase(-1-1j), -3*pi/4)
assert abs(exp(-3j*pi/4)-exp(5j*pi/4)) < 1e-12
a, b = -1+1j, 3+1j
for x in (-2, 0, 1, 2, 3):
    for y in (-1, 0, 2):
        z = complex(x,y)
        assert isclose(abs(z-a)**2-abs(z-b)**2, 8*(x-1), abs_tol=1e-12)
assert isclose(abs(1+2j-a)**2, 5)
assert abs(2+1j-(1+1j)) == 1
assert [1 < abs(z) < 2 for z in (1j, 1.5j, 2j)] == [False, True, False]
assert [(z.imag > 0) for z in (-1j, 1, 1j)] == [False, False, True]

# 007--013: operations and the regular polygons formed by roots.
assert (2+1j)+(1+2j) == 3+3j
assert (3+2j)-(1+1j) == 2+1j
a = 1.5*exp(1j*pi/3)
assert abs(2*a-(1.5+1.5*sqrt(3)*1j)) < 1e-12
assert isclose(abs(2*a), 3)
assert 2j/(1+1j) == 1+1j
assert isclose(phase(2j)-phase(1+1j), pi/4)
for n, radius, target in ((3,1,1),(4,2,16)):
    roots = [radius*exp(2j*pi*k/n) for k in range(n)]
    assert all(abs(z**n-target)<1e-12 for z in roots)
    sides = [abs(b-a) for a,b in zip(roots, roots[1:]+roots[:1])]
    assert all(isclose(side,2*radius*sqrt((1-exp(2j*pi/n).real)/2)) for side in sides)
assert all(z*z == -1 for z in (1j,-1j))

# 014--017: affine maps, power, exponential, and reciprocal.
assert (1+1j)*1+2 == 3+1j
for theta in (0,pi/8,pi/4):
    for radius in (.25,1):
        z = radius*exp(1j*theta)
        w = (1+1j)*z+2
        assert isclose(abs(w-2),sqrt(2)*radius)
        assert isclose(abs(z*z),radius**2)
        assert isclose(phase(z*z),2*theta,abs_tol=1e-12)
for y in (0,pi/4,pi/2):
    assert isclose(abs(exp(1j*y)),1)
    assert isclose(phase(exp(1j*y)),y)
assert abs(exp(1j*pi/2)-1j)<1e-12
for y in (-2,-1,0,1,2):
    w = 1/(1+1j*y)
    assert w != 0
    assert isclose(abs(w-.5),.5)
    assert isclose((1/w).real,1)
assert 1/(1+1j) == .5-.5j


# 018--022: path limits, continuous extension, and the modulus estimate.
def path_ratio(z, numerator):
    return numerator(z.real, z.imag) / (z.real**2 + z.imag**2)


for t in (-.3, .001, .6):
    assert path_ratio(t, lambda x, y: x*x) == 1
    assert path_ratio(1j*t, lambda x, y: x*x) == 0
    assert path_ratio(t, lambda x, y: x*y) == 0
    assert path_ratio(1j*t, lambda x, y: x*y) == 0
    assert path_ratio(t*(1+1j), lambda x, y: x*y) == .5
for radius in (.01, .2, 1):
    for theta in (0, pi/6, -pi/4, pi):
        z = radius*exp(1j*theta)
        assert abs(z**2/z.conjugate() - radius*exp(3j*theta)) < 1e-12
        assert isclose(abs(z**2/z.conjugate()), radius)
for h in (.3, .05j, .12-.2j):
    z = 1+h
    assert abs((z*z-1)/(z-1)-(z+1)) < 1e-12
    assert isclose(abs((z+1)-2), abs(z-1))
    assert abs(abs(z)-1) <= abs(z-1) + 1e-12
for w in (.51, .75, 1, 1.25, 1.49):
    assert abs(w-1) < .5 and abs(w) == w

# 023--028: difference quotients, Cauchy--Riemann equations, and level curves.
z0 = 1+1j
assert 2*z0 == 2+2j and 2*z0*1j == -2+2j
for h in (.2, -.25, .3j, -.15j, .2+.3j):
    assert abs(((z0+h)**2-z0**2)/h-(2*z0+h)) < 1e-12
    assert abs((abs(h)**2/h)-h.conjugate()) < 1e-12
    expected = z0.conjugate()+z0*h.conjugate()/h+h.conjugate()
    assert abs((abs(z0+h)**2-abs(z0)**2)/h-expected) < 1e-12
for t in (.2, -.4):
    assert t/t == 1 and (1j*t).conjugate()/(1j*t) == -1
assert (z0.conjugate()+z0)-(z0.conjugate()-z0) == 2*z0
assert (1+.5j)**2 == .75+1j
assert 2*2+1*1 == 5 and 2*(-1)+1*2 == 0
for t in (-.3, .125):
    for z, quotient in ((t, 1), (1j*t, 1), (t+1j*t, .5)):
        f = (z.real**3+1j*z.imag**3)/(z.real**2+z.imag**2)
        assert abs(f/z-quotient) < 1e-12
assert 2*1 == 2 and (1**2-2**2)/2 == -1.5
assert (1*(-2)+2*1) == 0

# 029--034: image sets, branch endpoints, and sine conics.
for w in (.2+.4j, 1-2j, 2+0j):
    z = log(w)
    assert -pi/2 < z.imag < pi/2 and abs(exp(z)-w) < 1e-12
for theta in (-pi/4, 0, pi/4):
    for r in (1, exp(1).real):
        assert abs(log(r*exp(1j*theta))-complex(log(r).real, theta)) < 1e-12
for radius in (.5, 2, 4):
    for side in (-1, 1):
        theta = side*(pi-1e-5)
        z = radius*exp(1j*theta)
        assert abs(log(z)-complex(log(radius).real, theta)) < 1e-12
        w = complex_sqrt(z)
        assert w.real > 0 and abs(w*w-z) < 1e-12
        assert abs(w-side*1j*sqrt(radius)) < 2e-5
a = asinh(1)
A, B = cosh(a), sinh(a)
assert isclose(A, sqrt(2)) and isclose(B, 1)
for x in (0, pi/4, pi/2, pi, 3*pi/2, 2*pi):
    w = sin(x+1j*a)
    assert isclose((w.real/A)**2+(w.imag/B)**2, 1)
assert sin(1j*a).imag > 0 and sin(pi/4+1j*a).real > 0
assert abs(sin(pi/2+1j*a)-A) < 1e-12
samples = [sin(pi/4+1j*y) for y in (-2, -1, 0, 1, 2)]
assert all(w.real > 0 and isclose(w.real**2-w.imag**2, .5) for w in samples)
assert all(left.imag < right.imag for left, right in zip(samples, samples[1:]))
assert abs(samples[2]-1/sqrt(2)) < 1e-12


# 035--051: check the illustrated integrals using the composite midpoint rule.

def midpoint_sum(sample, start, stop, intervals=4096):
    width = (stop-start)/intervals
    terms = [sample(start+(j+.5)*width) for j in range(intervals)]
    return width * complex(
        fsum(term.real for term in terms),
        fsum(term.imag for term in terms),
    )


def integrate_segment(function, start, stop):
    delta = stop-start
    return midpoint_sum(lambda t: function(start+delta*t)*delta, 0, 1)


def integrate_polygon(function, vertices):
    return sum(integrate_segment(function, a, b) for a, b in zip(vertices, vertices[1:]))


def integrate_circle(function, center, radius, turn=1, angle=2*pi):
    def integrand(t):
        displacement = radius*exp(turn*1j*t)
        return function(center+displacement)*turn*1j*displacement

    return midpoint_sum(integrand, 0, angle)


def check_integral(value, expected):
    assert abs(value-expected) < 5e-7, (value, expected)


def conjugate(z):
    return z.conjugate()


def reciprocal(z):
    return 1/z
check_integral(integrate_segment(lambda z: z, 0, 1+1j), 1j)
for turn in (1, -1):
    check_integral(integrate_circle(reciprocal, 0, 1, turn), turn*2j*pi)
check_integral(integrate_segment(conjugate, 0, 1+1j), 1)
check_integral(integrate_polygon(conjugate, [0, 1, 1+1j]), 1+1j)
quarter_arc = integrate_circle(conjugate, 0, 1, angle=pi/2)
check_integral(quarter_arc, 1j*pi/2)
check_integral(quarter_arc+integrate_segment(conjugate, 1j, 0), -.5+1j*pi/2)
assert abs(2-3) == 1
assert all(abs(2*exp(1j*t)-3) >= 1 for t in (0, .2, 1, pi/2, pi))
assert abs(integrate_circle(lambda z: 1/(z-3), 0, 2, angle=pi)) <= tau
def upper_curve(t):
    points = (-1+0j, -.93+1.64j, .22+1.52j, 1+1j)
    a, b, c, d = points
    z = (1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*d
    dz = 3*((1-t)**2*(b-a) + 2*t*(1-t)*(c-b) + t*t*(d-c))
    return 2*z*dz


check_integral(midpoint_sum(upper_curve, 0, 1), -1+2j)
check_integral(integrate_polygon(lambda z: 2*z, [-1, 1, 1+1j]), -1+2j)
square = [0, 2, 2+2j, 2j, 0]
first_triangle = [0, 2, 2+2j, 0]
second_triangle = [0, 2+2j, 2j, 0]
for triangle in (first_triangle, second_triangle):
    assert sum((a.conjugate()*b).imag for a, b in zip(triangle, triangle[1:])) > 0
check_integral(integrate_polygon(conjugate, first_triangle) +
               integrate_polygon(conjugate, second_triangle), integrate_polygon(conjugate, square))
rectangle = [-1-.75j, 1-.75j, 1+.75j, -1+.75j, -1-.75j]
assert max(map(abs, rectangle)) == 1.25 < 2
check_integral(integrate_polygon(lambda z: 1/(z-2), rectangle), 0)
check_integral(integrate_circle(reciprocal, 0, 2), 2j*pi)
check_integral(integrate_circle(reciprocal, 0, 1, turn=-1), -2j*pi)
check_integral(integrate_circle(reciprocal, 2, 1), 0)
check_integral(integrate_circle(reciprocal, .5, 1), 2j*pi)
assert .5 < 1 and .5+1 < 2
a = 1+1j
assert abs(a) < 2
check_integral(integrate_circle(lambda z: (z*z+1)/(z-a), 0, 2)/(2j*pi), 1+2j)
check_integral(integrate_circle(lambda z: (z*z+1)/(z-2), 0, 1), 0)
check_integral(integrate_circle(lambda z: z*z/(z-1), 0, 2), 2j*pi)
check_integral(integrate_circle(lambda z: 1/(z-1), 1, .41/.745), 2j*pi)
f = lambda z: z*z+1
a, radius = .5+.25j, 1.2
average = midpoint_sum(lambda t: f(a+radius*exp(1j*t)), 0, tau)/tau
check_integral(average, f(a))
check_integral(integrate_circle(lambda z: z*z/(z-1)**2, 1, 1), 4j*pi)
check_integral(integrate_circle(lambda z: 1/(z-1)**2, 1, 1), 0)
assert factorial(2)*4/2**2 == 2


# 052--068: compare partial sums and coefficient integrals with closed forms.
def check_series(value, expected):
    assert abs(value-expected) < 1e-10, (value, expected)


for z in (0, .5+.4j, -1, 1.2j):
    q = z/2
    check_series(sum(n*q**n for n in range(1, 150)), q/(1-q)**2)
    assert abs(abs(9*(z/2)**9)-9*(abs(z)/2)**9) < 1e-12
assert abs(9*(1j)**9) == 9

for z in (-1, 1j, exp(1j*.48)):
    for count in (1, 5, 60):
        powers = sum(z**n for n in range(1, count+1))
        check_series(powers, z*(1-z**count)/(1-z))
        assert abs(powers) <= 2/abs(1-z)+1e-12
    assert isclose(abs(z**60/60), 1/60)
    assert isclose(abs(z**60/60**2), 1/60**2)

for rho in (.2, .5, .8):
    for z in (.4*rho, rho, -rho*1j):
        for n in (0, 4, 12):
            tail = 1/(1-z)-sum(z**j for j in range(n+1))
            assert abs(tail) <= rho**(n+1)/(1-rho)+1e-12
            check_series(tail, z**(n+1)/(1-z))

for z in (-1, .5+.4j, 3j):
    check_series(sum(z**n/factorial(n) for n in range(70)), exp(z))
    for n in (0, 4, 8):
        assert isclose(abs((z**(n+1)/factorial(n+1))/(z**n/factorial(n))), abs(z)/(n+1))
        assert isclose(abs((factorial(n+1)*z**(n+1))/(factorial(n)*z**n)), (n+1)*abs(z))
z = .4+.3j
derivative = sum(z**(n-1)/n for n in range(1, 100))
check_series(derivative, -log(1-z)/z)
for z in (-.8, .2+.4j, .3j):
    value = sum(z**n/n for n in range(1, 200))
    check_series(value, -log(1-z))
    check_integral(integrate_segment(lambda zeta: 1/(1-zeta), 0, z), value)

for h in (-1.3, .3+.2j, 1.2j):
    check_series(sum((-1)**n*h**n/2**(n+1) for n in range(100)), 1/(2+h))
for z in (.4+.4j, .55, -.6j):
    check_series(sum((-z*z)**n for n in range(100)), 1/(1+z*z))
assert 1+1j**2 == 0 and 1+(-1j)**2 == 0
for a, points in ((0, (.2j, .3, -.4)), (-.5, (.2j, .3, -.4, -1.5))):
    for z in points:
        q = (z-a)/(1-a)
        check_series(sum(q**n/(1-a) for n in range(100)), 1/(1-z))
assert abs(-1.5+.5) < 1.5 and abs(-1.5) > 1
assert abs(1+.5) == 1.5 and abs(1) == 1

for radius in (.5, 1, 2):
    integrand = lambda z: z**3/(z-1)**3
    check_series(integrate_circle(integrand, 1, radius)/(2j*pi), 3)
for z in (0, .1, .7+.4j, 3j):
    value = sum((-1)**n*z**(2*n)/factorial(2*n+1) for n in range(40))
    check_series(value, sin(z)/z if z else 1)
for z in (.3, -.5, .4j):
    r, rho = .8, .5
    maximum = 1/(1-r)
    for n in (1, 5, 20):
        error = abs(1/(1-z)-sum(z**j for j in range(n+1)))
        assert error <= maximum*(rho/r)**(n+1)/(1-rho/r)

for z in (.5, .3+.6j, -.6j):
    check_series(sum(z**(n-1) for n in range(120)), 1/(z*(1-z)))
for z in (1.4, -1.5, 1.6j, 1.25+.75j):
    expected = 1/(z-1)+1/(z-2)
    value = sum(z**(-n-1)-z**n/2**(n+1) for n in range(140))
    check_series(value, expected)
for z in (2.5, -3, 2.4j):
    expected = 1/(z-1)+1/(z-2)
    value = sum((1+2**n)*z**(-n-1) for n in range(145))
    check_series(value, expected)
assert isclose((1+2**40)/2**41, .5)

for n, expected in ((-3, 1), (-2, 1), (-1, 1), (0, -.5), (1, -.25), (2, -.125)):
    def coefficient_integrand(z):
        return (1/(z-1)+1/(z-2))/z**(n+1)

    for rho in (1.24, 1.71):
        check_series(integrate_circle(coefficient_integrand, 0, rho)/(2j*pi), expected)
alpha, beta = 1.2, 1.8
for radius in (alpha, 1.5, beta):
    for n in (0, 5, 12):
        for theta in (0, 1.3, 2.4):
            z = radius*exp(1j*theta)
            assert abs(z**(-n-1)) <= alpha**(-n-1)+1e-12
            assert abs(z**n/2**(n+1)) <= .5*(beta/2)**n+1e-12


# 069--084: singularities, winding numbers, and contour applications.
for z in (.2, .3j, -.1+.2j, -.4):
    check_series(sum(z**n/factorial(n+1) for n in range(40)), (exp(z)-1)/z)
for radius in (.2, .5, .7):
    lower, upper = (1-radius)/radius**2, (1+radius)/radius**2
    for angle in (0, .34, 1.56, pi, 4.93):
        z = radius*exp(1j*angle)
        assert lower-1e-12 <= abs((1+z)/z**2) <= upper+1e-12
    assert isclose(abs((1-radius)/(-radius)**2), lower)
    assert isclose(abs((1+radius)/radius**2), upper)
assert exp(100).real > 1e40 and exp(-100).real < 1e-40
for k in (-10, -5, -2, -1, 1, 2, 5, 10):
    z = 1/(k*pi)
    assert abs(sin(1/z)) < 1e-13
    assert abs(exp(1j/z).real/z**2) > 0
for z in (.2j, 1.2, -3j):
    assert (abs(z) > 1) == (0 < abs(1/z) < 1)
    assert abs(1/(1/z)-z) < 1e-12
    assert abs((1/z)**2-1/z**2) < 1e-12

for radius in (.5, 1.2, 2):
    check_integral(integrate_circle(lambda z: z**-2+3/z+2+z, 0, radius), 6j*pi)
    check_integral(integrate_circle(lambda z: exp(z)/(z-1)**2, 1, radius), 2j*pi*exp(1))
for pole in (1j, -1j):
    check_series(integrate_circle(lambda z: 1/(z*z+1), pole, .3)/(2j*pi), 1/(2*pole))
check_integral(integrate_circle(lambda z: 1/z+2/(z-1)+4/(z-3), 0, 2), 6j*pi)
check_integral(integrate_circle(lambda z: 3/z, 0, 1)/(2j*pi), 3)

def rational_function(z):
    return (z-1)**2*(z+1)/(z+.5)


rational_image = [rational_function(1.5*exp(1j*tau*j/1024)) for j in range(1025)]
winding_angle = fsum(phase(b/a) for a, b in zip(rational_image, rational_image[1:]))
assert isclose(winding_angle, 4*pi)
log_derivative = lambda z: 2/(z-1)+1/(z+1)-1/(z+.5)
check_series(integrate_circle(log_derivative, 0, 1.5)/(2j*pi), 2)

radius = 4
for a in (-1.2, 0, 1.2):
    turn = 1 if a >= 0 else -1
    function = lambda z: exp(1j*a*z)/(1+z*z)
    real_segment = integrate_segment(function, -radius, radius)
    arc = integrate_circle(function, 0, radius, turn=turn, angle=pi)
    check_integral(real_segment+arc, pi*exp(-abs(a)))
    assert abs(arc) <= pi*radius/(radius**2-1)

for epsilon in (.1, .01, .001):
    small_arc = midpoint_sum(lambda t: -1j*exp(1j*epsilon*exp(1j*(pi-t))), 0, pi)
    assert abs(small_arc+1j*pi) <= pi*epsilon*exp(epsilon).real
radius = 10
large_arc = integrate_circle(lambda z: exp(1j*z)/z, 0, radius, angle=pi)
assert abs(large_arc) <= pi/radius
trig_integral = midpoint_sum(lambda t: 1/(2+exp(1j*t).real), 0, tau)
check_series(trig_integral, 2*pi/sqrt(3))

for s in (.25, .5, .75):
    phase_jump = 1-exp(2j*pi*s)
    residue = exp(1j*pi*(s-1))
    expected = pi/sin(pi*s)
    check_series(2j*pi*residue/phase_jump, expected)
    # Map each half of the real integral to [0, 1] with a power substitution.
    first = midpoint_sum(lambda t: 1/(s*(1+t**(1/s))), 0, 1)
    second = midpoint_sum(lambda t: 1/((1-s)*(1+t**(1/(1-s)))), 0, 1)
    check_integral(first+second, expected)


# 085--100: verify derivatives, domains, boundary values, and inverse maps.
a = 1+1j
first_tangent, second_tangent = 1, 1+1j
assert 2*a*first_tangent == 2+2j and 2*a*second_tangent == 4j
assert isclose(phase(second_tangent/first_tangent),
               phase((2*a*second_tangent)/(2*a*first_tangent)))
for r in (.25, .5, 1):
    for theta in (0, pi/12, pi/6):
        w = (r*exp(1j*theta))**3
        assert isclose(abs(w), r**3)
        assert isclose(phase(w), 3*theta, abs_tol=1e-12)
for x in (0, log(2).real/2, log(2).real):
    for y in (-pi/3, 0, pi/3):
        w = exp(complex(x, y))
        assert isclose(abs(w), exp(x).real)
        assert isclose(phase(w), y)
        assert isclose((w.conjugate()*1j*w).real, 0, abs_tol=1e-12)
for w in (1j, 1+2j, -1+.5j):
    z = complex_sqrt(w)
    assert z.real > 0 and z.imag > 0
    check_series(z*z, w)
    z = exp(complex(w.real, w.imag))
    assert 0 < w.imag < pi and z.imag > 0
    check_series(log(z), w)
for radius in (.25, 1, 3):
    assert abs(log(radius*exp(1j*1e-7)).imag) < 2e-7
    assert abs(log(radius*exp(1j*(pi-1e-7))).imag-pi) < 2e-7

for theta in (.2, pi/2, 4.0):
    z = 1+exp(1j*theta)
    assert isclose((1/z).real, .5)
    z = 2+exp(1j*theta)
    assert isclose(abs(1/z-2/3), 1/3)
assert 1/(1+1j) == .5-.5j and 1/2 != 2/3

def cayley(z):
    return 1j*(1+z)/(1-z)


def inverse_cayley(w):
    return (w-1j)/(w+1j)


for z in (0, .35+.4j, -.8j):
    w = cayley(z)
    assert isclose(w.imag, (1-abs(z)**2)/abs(1-z)**2)
    assert w.imag > 0
    check_series(inverse_cayley(w), z)
assert cayley(-1) == 0 and cayley(1j) == -1
for a in (.5, -.25+.3j):
    for z in (0, .15+.37j, .6, -.8j, a):
        image = (z-a)/(1-a.conjugate()*z)
        check_series(1-abs(image)**2, (1-abs(a)**2)*(1-abs(z)**2)/abs(1-a.conjugate()*z)**2)
        check_series((image+a)/(1+a.conjugate()*image), z)
    if a == .5:
        assert all((z-a)/(1-a*z) == z for z in (-1, 1))

def normalized(z):
    return z/(2-z)


assert normalized(0) == 0 and normalized(1) == 1
assert abs(normalized(2-1e-6)) > 1e6
for z in (.5j, 1+1j):
    w = normalized(z)
    check_series(2*w/(1+w), z)

for t in (0, pi, tau, 2*tau):
    z = exp(1j*t)
    continuous_log = 1j*t
    continuous_sqrt = exp(1j*t/2)
    check_series(exp(continuous_log), z)
    check_series(continuous_sqrt**2, z)
check_series(exp(1j*tau/2), -1)
check_series(exp(1j*tau), 1)
for z in (1j, -1j, -2+1j, 2-1j):
    principal = log(z)
    positive_branch = complex(log(abs(z)).real, phase(z) % tau)
    check_series(positive_branch-principal, 0 if z.imag > 0 else 1j*tau)
    root = exp(principal/3)
    assert -pi/3 < phase(root) < pi/3
    assert isclose(abs(root), abs(z)**(1/3))
    check_series(root**3, z)

for w in (2, 1j, .2+.4j, -1.5):
    discriminant = complex_sqrt(w*w-1)
    roots = (w+discriminant, w-discriminant)
    check_series(roots[0]*roots[1], 1)
    assert sum(abs(z) > 1 for z in roots) == 1
    for z in roots:
        check_series((z+1/z)/2, w)
for t in (0, .4, 1.2, pi):
    z = exp(1j*t)
    check_series((z+1/z)/2, z.real)
for z in (-1+1.2j, .4+2j, 1+1j*pi/2, 1j*pi/2):
    zeta = exp(z)
    w = inverse_cayley(zeta)
    assert zeta.imag > 0 and abs(w) < 1
    check_series(log(cayley(w)), z)
    if isclose(z.imag, pi/2):
        check_series(w, (exp(z.real)-1)/(exp(z.real)+1))
check_series(inverse_cayley(exp(1j*pi/2)), 0)

print(f"PASS: {len(figures)} ordered editable TikZ figures and complex-variable checks.")
