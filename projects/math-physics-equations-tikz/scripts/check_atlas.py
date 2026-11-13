#!/usr/bin/env python3
"""Check the editable drawing inventory and selected identities in the captions."""
from math import atan, cos, cosh, erf, exp, fsum, isclose, log, pi, sin, sinh, sqrt
from pathlib import Path
import re

project = Path(__file__).resolve().parents[1]
main = (project / "main.tex").read_text(encoding="utf-8")
names = re.findall(r"^\\AtlasFigure\{([^{}]+)\}", main, re.MULTILINE)
assert [int(name[:3]) for name in names] == list(range(1, 101))
assert sorted(path.stem for path in (project / "figures").glob("*.tex")) == names
for name in names:
    tex = (project / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert tex.count(r"\begin{tikzpicture}") == tex.count(r"\end{tikzpicture}") == 1
    assert r"\includegraphics" not in tex
    assert main.count("{" + name + "}") == 2

# 001–003: discriminants and the two families of wave characteristics.
for y in (-1, 0, 1):
    assert isclose(sqrt(1+y*y)**2-y*y, 1)
    assert isclose(y*y-sqrt(1+y*y)**2, -1)
for a, b, c, expected in ((1,0,1,-1), (2,0,0,0), (-4,0,1,4)):
    assert b*b-a*c == expected
for t in (0, .5, 1.3):
    assert isclose((.2+2*t)-2*t, .2)
    assert isclose((.2-2*t)+2*t, .2)

# 004–007: conservation, normals, and boundary signs.
kappa, a, b = .7, .1, 1.2
assert isclose(2*kappa*(b-a), (-2*kappa*a)-(-2*kappa*b))
L, left, right = 2, .5, 1.5
assert left+(right-left)*0/L == left and left+(right-left)*L/L == right
assert all(abs(-pi*sin(pi*x/L)/(2*L)) < 1e-14 for x in (0,L))
conductivity, h, excess = 2, .7, .5
gradient = -h*excess/conductivity
assert gradient < 0 and isclose(-conductivity*gradient,h*excess)

# 008–012: wave translation, characteristic dependence, and endpoint conditions.
for x in (-1,0,.5,1.7):
    assert isclose(exp(-((x+2)-2)**2), exp(-x*x))
speed, t0, x0 = 1.5, 2, .4
assert isclose(x0-speed*t0, -2.6) and isclose(x0+speed*t0, 3.4)
for t in (.1,.8,2):
    for x in (-3,-1,0,1,3):
        overlap = max(0, min(x+t,1)-max(x-t,-1))
        assert (overlap > 0) == (abs(x) < 1+t)
for t in (0,.5,2):
    incident = lambda x: exp(-(x+t)**2)
    reflected = lambda x: -exp(-(t-x)**2)
    assert incident(0)+reflected(0) == 0
    assert incident(1) == -reflected(-1)
for n in (1,2,3):
    assert all(abs(sin(n*pi*(j*L/n)/L)) < 1e-14 for j in range(n+1))

# 013–017: mode decay, kernel mass, step and pulse convolution, and steady limit.
assert all(isclose(exp(-t),a) for t,a in ((0,1),(log(2),.5),(log(4),.25)))
for t in (.25,1):
    dx = .004
    values = [exp(-(i*dx)**2/(4*t))/sqrt(4*pi*t) for i in range(-2500,2501)]
    assert isclose(fsum(values)*dx,1,abs_tol=1e-10)
assert isclose(sqrt(2)/sqrt(.5),2)
assert isclose((1+erf(0))/2,.5)
for x in (-1, 0, 1):
    dx = 10/4096
    kernel_integral = dx*fsum(exp(-(x-(j+.5)*dx)**2)/sqrt(pi) for j in range(4096))
    assert isclose(kernel_integral, (1+erf(x))/2, abs_tol=3e-7, rel_tol=0)
for x in (-1,0,1,1.68,2.5):
    expected = (erf(x+1)-erf(x-1))/2
    dx = 2/4096
    actual = dx*fsum(exp(-(x-(-1+(i+.5)*dx))**2)/sqrt(pi) for i in range(4096))
    assert expected > 0 and isclose(actual,expected,abs_tol=2e-8)
for t in (0,log(2)/pi**2,2):
    amplitude = exp(-pi*pi*t)/4
    assert isclose(.5+amplitude*sin(pi/2)-.5,amplitude,abs_tol=1e-14)

# 018–023: eigenvalues, mode normalization, and weighted orthogonality.
def midpoint(function, a, b, count=16384):
    width = (b-a)/count
    return width*fsum(function(a+(j+.5)*width) for j in range(count))


assert all(isclose(sin(k), expected, abs_tol=1e-14)
           for k, expected in ((pi/2, 1), (pi, 0), (3*pi/2, -1)))
for n in range(4):
    k = (n+.5)*pi
    assert abs(k*cos(k)) < 1e-13
    assert isclose(sin(k), (-1)**n)
for n in range(1, 4):
    assert abs(midpoint(lambda x: cos(n*pi*x), 0, 1)) < 1e-14
for root, low, high in ((2.02876, pi/2, pi), (4.91318, 3*pi/2, 2*pi)):
    assert low < root < high
    assert isclose(-root*cos(root)/sin(root), 1, abs_tol=5e-5)
for m in range(1, 4):
    for n in range(1, 4):
        product = lambda x: sin(m*pi*x)*sin(n*pi*x)
        assert isclose(midpoint(product, 0, 1), .5 if m == n else 0, abs_tol=1e-14)
        def weighted_product(x):
            s = x+x*x/2
            return (1+x)*sin(m*pi*s/1.5)*sin(n*pi*s/1.5)
        assert isclose(midpoint(weighted_product, 0, 1), .75 if m == n else 0, abs_tol=1e-10)
node = sqrt(2.5)-1
assert isclose(node+node*node/2, .75)

# 024–029: Fourier coefficients, projection, Gibbs and selective damping.
for n in range(1, 7):
    b = 2*midpoint(lambda x: x*sin(n*pi*x), 0, 1)
    a = 2*midpoint(lambda x: x*cos(n*pi*x), 0, 1)
    assert isclose(b, 2*(-1)**(n+1)/(n*pi), abs_tol=1e-8)
    assert isclose(a, 2*((-1)**n-1)/(n*pi)**2, abs_tol=1e-8)
basis = [lambda x: sqrt(2)*sin(pi*x), lambda x: sqrt(2)*sin(2*pi*x)]
coeffs = [midpoint(lambda x: x*e(x), 0, 1) for e in basis]
def residual(x):
    return x - sum(a*e(x) for a,e in zip(coeffs,basis))

for e in basis:
    assert abs(midpoint(lambda x: residual(x)*e(x), 0, 1)) < 1e-12
assert isclose(midpoint(lambda x: residual(x)**2,0,1)+sum(a*a for a in coeffs),
               midpoint(lambda x: x*x,0,1), abs_tol=1e-12)
gibbs_limit = 2/pi*midpoint(lambda t: sin(t)/t, 0, pi)
assert isclose((gibbs_limit-1)/2, .08949, abs_tol=1e-5)
for count in (3, 15):
    peak_location = pi/(2*count)
    peak = 4/pi*sum(sin((2*j+1)*peak_location)/(2*j+1) for j in range(count))
    assert peak > 1 and abs(peak-gibbs_limit) < .02
def finite_series(x):
    return sin(pi*x)+.5*sin(2*pi*x)+.25*sin(3*pi*x)

assert isclose(midpoint(lambda x: finite_series(x)**2,0,1),21/32)
t = log(2)/8
assert isclose(exp(-t), .917004, abs_tol=1e-6)
assert isclose(exp(-9*t)/exp(-t), .5)

# 030–034: heat modes, forcing, wave periods, and the membrane nodal set.
t = log(2)/pi**2
assert isclose(.5*exp(-pi**2*t), .25) and isclose(-.25*exp(-4*pi**2*t), -1/64)
assert isclose(midpoint(lambda x: 1+.25*cos(pi*x)-cos(2*pi*x)/64,0,1),1)
for t in (.5,1):
    assert t*0 == 0 and t*1 == t
assert isclose(midpoint(lambda s: exp(s-2),0,2),1-exp(-2),abs_tol=1e-9)
for t in (.2,.4,1):
    assert isclose(cos(pi*(t+2)),cos(pi*t))
    assert isclose(cos(2*pi*(t+1)),cos(2*pi*t))
for i in range(2):
    for j in range(3):
        x, y = (i+.5)/2, (j+.5)/3
        assert isclose(sin(2*pi*x)*sin(3*pi*y),(-1)**(i+j))
assert abs(sin(2*pi*.5)) < 1e-14
assert all(abs(sin(3*pi*y)) < 1e-14 for y in (1/3,2/3))


# 035–040: harmonic means, radial solutions, source terms, and total flux.
for r in (.4, 1, 1.5):
    def circle_value(theta):
        return (1+r*cos(theta))**2-(r*sin(theta))**2

    assert isclose(midpoint(circle_value, 0, 2*pi)/(2*pi), 1)
assert isclose(log(sqrt(2))/log(2), .5)
assert isclose(.53+2.37*(sqrt(2)-1), 1.5117, abs_tol=4e-5)
for j in range(6):
    assert abs(cos(3*(pi/6+j*pi/3))) < 1e-14
    assert isclose(cos(j*pi), (-1)**j)
for r, value in ((.5,.75), (sqrt(3)/2,.25), (1,0)):
    assert isclose(1-r*r, value, abs_tol=1e-14)

def minus_laplacian(function, x, y, h=1e-3):
    return (4*function(x,y)-function(x+h,y)-function(x-h,y)
            -function(x,y+h)-function(x,y-h))/h**2

for x,y in ((0,0),(.3,.6),(.4,.7)):
    assert isclose(minus_laplacian(lambda x,y: x**3-3*x*y*y, x,y),0,abs_tol=1e-8)
    assert isclose(minus_laplacian(lambda x,y: 1-x*x-y*y, x,y),4)
    assert isclose(minus_laplacian(lambda x,y: x*(1-x)*y*(1-y), x,y),
                   2*(x*(1-x)+y*(1-y)))
assert isclose(midpoint(lambda r: 8*pi*r,0,1),midpoint(lambda t: 2,0,2*pi))

# 041–045: boundary extremes, comparison, and Neumann compatibility.
assert max(cos(j*pi/16) for j in range(33)) == 1
assert min(cos(j*pi/16) for j in range(33)) == -1
for r in (0,.2,.8):
    assert 1-r*r > 0 and abs(.12*r) <= .12
    assert isclose(midpoint(lambda theta: 4,0,2*pi)/(2*pi),4)
assert isclose(minus_laplacian(lambda x,y:x*x+y*y+3,.3,.4),-4)
assert isclose(midpoint(lambda r: 8*pi*r,0,1),midpoint(lambda theta: 2,0,2*pi))

# 046–051: recover disk modes and rectangle boundary data.
def poisson(r,t):
    return (1-r*r)/(1-2*r*cos(t)+r*r)

for r, peak in ((0,1),(.5,3),(.8,9)):
    assert isclose(poisson(r,0),peak)
    assert isclose(midpoint(lambda t: poisson(r,t),-pi,pi)/(2*pi),1)
    for n in (1,2,4):
        theta = .47
        actual = midpoint(lambda phi: poisson(r,theta-phi)*cos(n*phi),-pi,pi)/(2*pi)
        assert isclose(actual,r**n*cos(n*theta),abs_tol=1e-12)
    weight = midpoint(lambda t: poisson(r,t),-pi/2,pi/2)/(2*pi)
    assert isclose(weight,.5+2*atan(r)/pi,abs_tol=1e-9)

def rectangle_solution(x,y):
    return sin(pi*x)*sinh(pi*y)/sinh(pi)

for x,y in ((.3,.6),(.4,.7),(.5,.5)):
    assert abs(minus_laplacian(rectangle_solution,x,y)) < 5e-5
assert isclose(rectangle_solution(.5,.5),1/(2*cosh(pi/2)))
assert isclose(1.27/(2*cosh(pi/2)),.2531,abs_tol=5e-5)
for y in (.1,.5,.8,.98):
    a1,a2,a3 = [sinh(n*pi*y)/sinh(n*pi) for n in (1,2,3)]
    assert 0 < a3 < a2 < a1 < 1


# 052–057: source normalization, convolution, and the derivative jump.
for radius in (.25, 1, 2.5):
    assert isclose((1/(2*pi*radius))*(2*pi*radius), 1)
    assert isclose((1/(4*pi*radius**2))*(4*pi*radius**2), 1)
    assert abs(minus_laplacian(lambda x,y: -log(sqrt(x*x+y*y))/(2*pi),
                               radius,0,h=5e-5)) < 5e-7
for epsilon in (.5,.25,.01):
    assert isclose(midpoint(lambda x: 1/(2*epsilon),-epsilon,epsilon),1)
    pairing = midpoint(lambda x: (1+x*x)/(2*epsilon),-epsilon,epsilon)
    assert isclose(pairing,1+epsilon**2/3,abs_tol=1e-9)
for x in (-1.7,-1,-.4,0,.4,1,1.7):
    actual = midpoint(lambda s: -abs(x-s)/2,-1,1)
    expected = -(1+x*x)/2 if abs(x)<=1 else -abs(x)
    assert isclose(actual,expected,abs_tol=1e-9)
    assert abs(expected) >= .5
for epsilon in (.5, .2, .03):
    average = midpoint(lambda theta: 2+epsilon*cos(theta),0,2*pi)/(2*pi)
    assert isclose(average,2)

def green_interval(x,source):
    return min(x,source)*(1-max(x,source))

for source in (.2,1/3,.75):
    assert green_interval(0,source) == green_interval(1,source) == 0
    epsilon = 1e-4
    left_slope = (green_interval(source,source)-green_interval(source-epsilon,source))/epsilon
    right_slope = (green_interval(source+epsilon,source)-green_interval(source,source))/epsilon
    assert isclose(right_slope-left_slope,-1)

# 058–063: reciprocity, boundary cancellation, and circular inversion.
assert green_interval(.25,.75) == green_interval(.75,.25) == 1/16
for a in (.3,1,2):
    for s in (-2,0,.9):
        distance = sqrt(s*s+a*a)
        assert isclose(abs(complex(s,-a)),distance)
        assert isclose(abs(complex(s,a)),distance)
        epsilon = 1e-5
        def potential(y, source_height):
            return -log(abs(complex(s,y-source_height)))/(2*pi)

        source_outward = (potential(-epsilon,a)-potential(epsilon,a))/(2*epsilon)
        image_outward = (potential(-epsilon,-a)-potential(epsilon,-a))/(2*epsilon)
        assert source_outward < 0 < image_outward
        assert isclose(source_outward,-a/(2*pi*(s*s+a*a)),abs_tol=2e-9)
        assert isclose(source_outward+image_outward,0,abs_tol=1e-12)
for a in (.5,.4+.3j):
    image = a/abs(a)**2
    for angle in (0,.6,2,4):
        q = complex(cos(angle),sin(angle))
        assert isclose(abs(q-a),abs(a)*abs(q-image))
        assert isclose(abs(1-a.conjugate()*q),abs(q-a))
    for z in (0,.2+.1j,-.7,.1-.7j):
        difference = abs(1-a.conjugate()*z)**2-abs(z-a)**2
        assert difference > 0
        assert isclose(difference,(1-abs(z)**2)*(1-abs(a)**2))
for k, center_drawing, radius_drawing in ((.5,.512,.512),(.25,.60952,.24381)):
    a = .5
    denominator = 1-a*a*k*k
    center = a*(1-k*k)/denominator
    radius = k*(1-a*a)/denominator
    assert isclose(1.28*center,center_drawing,abs_tol=5e-6)
    assert isclose(1.28*radius,radius_drawing,abs_tol=5e-6)
    for angle in (0,.4,2,4):
        z = center+radius*complex(cos(angle),sin(angle))
        assert isclose(abs(z-a),k*abs(1-a*z))
assert -log(.25) > -log(.5) > -log(1) == 0

# 064–068: representation, boundary weights, and half-plane Poisson integrals.
for x in (.25,.35,.5,.75):
    area = midpoint(lambda source: green_interval(x,source),0,x)
    area += midpoint(lambda source: green_interval(x,source),x,1)
    assert isclose(area,x*(1-x)/2)
    assert isclose(green_interval(x,.001)/.001,1-x)
    assert isclose(green_interval(x,.999)/.001,x)
    assert isclose((1-x)+x,1)
    u = lambda x: 2*(1-x)+3*x+x*(1-x)/2
    assert isclose((2*u(x)-u(x+.001)-u(x-.001))/.001**2,1,abs_tol=1e-8)

def half_plane_poisson(y,s):
    return y/(pi*(s*s+y*y))

for y in (.5,1,2):
    for s in (-y,y):
        assert isclose(half_plane_poisson(y,s),half_plane_poisson(y,0)/2)
    radius = 10
    assert isclose(midpoint(lambda s: half_plane_poisson(y,s),-radius,radius),
                   2*atan(radius/y)/pi,abs_tol=1e-9)
for x,y in ((0,1),(.3,.7),(1.2,.4)):
    expected = (atan((1-x)/y)-atan((-1-x)/y))/pi
    assert isclose(midpoint(lambda s: half_plane_poisson(y,x-s),-1,1),expected,abs_tol=1e-9)
assert isclose((atan(1)-atan(-1))/pi,.5)


# 069–074: wave cones, spherical and disk means, and mode geometry.
from cmath import exp as complex_exp

for c,t0 in ((1,1.45), (2,1.3), (.7,.9)):
    for t in (0,t0/2,t0):
        s = c*(t0-t)
        assert isclose(s+c*t,c*t0)
        assert isclose(-s-c*t,-c*t0)
    radius = c*t0
    spherical_area = 4*pi*radius**2
    assert isclose(spherical_area/(4*pi*c*c*t0),t0)
    # Use r = ct sin(theta) to remove the integrable endpoint singularity.
    disk_integral = midpoint(lambda theta: radius*sin(theta),0,pi/2)/c
    assert isclose(disk_integral,t0,abs_tol=1e-9)
for t in (1,2):
    def radial_pulse(r):
        return max(1-4*(r-t)**2,0)**3/r

    assert isclose(radial_pulse(t),1/t)
    assert radial_pulse(t-.5) == radial_pulse(t+.5) == 0
    assert radial_pulse(t-.025) > radial_pulse(t)
assert 1**2+2**2 == 2**2+1**2 == 5
assert abs(sin(2*pi*.5)) < 1e-14
for x,y in ((.25,.25),(.75,.25),(.25,.75),(.75,.75)):
    assert (sin(pi*x)*sin(2*pi*y)>0) == (y<.5)
    assert (sin(2*pi*x)*sin(pi*y)>0) == (x<.5)
normal = (1.80,.86)
tangent = (.86,-1.80)
assert isclose(normal[0]*tangent[0]+normal[1]*tangent[1],0)

# 075–080: kernel mass, spreading, images, and heat-mode decay.
for t in (.25,1):
    def planar_radial_mass(r):
        return r*exp(-r*r/(4*t))/(2*t)

    assert isclose(midpoint(planar_radial_mass,0,14,count=65536),1,abs_tol=1e-8)
    def one_dimensional_kernel(x):
        return exp(-x*x/(4*t))/sqrt(4*pi*t)

    variance = midpoint(lambda x: x*x*one_dimensional_kernel(x),-14,14)
    assert isclose(variance,2*t)
    assert isclose(midpoint(lambda x: x*one_dimensional_kernel(x),-14,14),0,abs_tol=1e-14)
assert (4*pi*.25)/(4*pi) == .25
assert sqrt(4/1) == 2
for a,b in ((1.74,.87),(.94,.47)):
    for theta in (.3,1,2):
        assert isclose((a*cos(theta))**2/4+(b*sin(theta))**2,b*b)
for t in (.2,.9,2):
    assert isclose(1+2*.5*t,1+t)
    for a in (.4,1):
        def heat_profile(y,center):
            return exp(-(y-center)**2/(4*t))/sqrt(4*pi*t)

        assert heat_profile(0,a)-heat_profile(0,-a) == 0
        epsilon = 1e-5
        derivative = sum(heat_profile(epsilon,b)-heat_profile(-epsilon,b) for b in (a,-a))/(2*epsilon)
        assert isclose(derivative,0,abs_tol=1e-12)
    mass = exp(-2*pi*pi*t)*(midpoint(lambda x: sin(pi*x),0,1)**2)
    assert isclose(mass,(4/pi**2)*exp(-2*pi*pi*t),rel_tol=5e-9)
    for tau in (.2,1):
        assert 0 < exp(-8*tau) < exp(-5*tau) < exp(-2*tau) < 1

# 081–084: phase convention, resonance, radiation, and cutoff.
assert (1+1j)*(-1j) == 1-1j
for n in (1,2,3):
    assert abs(sin(n*pi)) < 1e-14
for r in (.4,1,3):
    k = 2.3
    phase_factor = complex_exp(1j*k*r)
    g = phase_factor/(4*pi*r)
    dg = g*(1j*k-1/r)
    assert abs(r*(dg-1j*k*g)+g) < 1e-15
    assert abs(g.real) <= 1/(4*pi*r)
kc = pi
for k in (2,4):
    longitudinal_exponent = -sqrt(kc*kc-k*k) if k<kc else 1j*sqrt(k*k-kc*kc)
    assert abs(longitudinal_exponent**2+(k*k-kc*kc)) < 1e-14


# 085–090: Bessel series, zeros, weighted orthogonality and mode signs.
from math import factorial


def bessel_j(order, x):
    term = (x/2)**order/factorial(order)
    terms = [term]
    for m in range(1, 45):
        term *= -(x*x/4)/(m*(m+order))
        terms.append(term)
    return fsum(terms)


def bessel_y0(x):
    harmonic, term = 0.0, 1.0
    terms = []
    for m in range(1, 45):
        harmonic += 1/m
        term *= -(x*x/4)/(m*m)
        terms.append(-harmonic*term)
    return (2/pi)*((log(x/2)+.5772156649015329)*bessel_j(0,x)+fsum(terms))


def bisect_zero(function, left, right):
    sign = function(left) > 0
    assert sign != (function(right) > 0)
    for _ in range(50):
        middle = (left+right)/2
        if (function(middle) > 0) == sign:
            left = middle
        else:
            right = middle
    return (left+right)/2


assert [bessel_j(m,0) for m in range(3)] == [1,0,0]
assert bessel_y0(1e-6) < bessel_y0(1e-3) < bessel_y0(.08)
j01, j02, j03 = (bisect_zero(lambda x:bessel_j(0,x),a,b)
                 for a,b in ((2,3),(5,6),(8,9)))
for root, reference in zip((j01,j02,j03),(2.4048255577,5.5200781103,8.6537279129)):
    assert isclose(root,reference,abs_tol=1e-10)
    assert abs(bessel_j(0,root)) < 2e-13
weighted = lambda r:r*bessel_j(0,j01*r)*bessel_j(0,j02*r)
split = j01/j02
positive = midpoint(weighted,0,split)
negative = midpoint(weighted,split,1)
assert positive > 0 > negative
assert isclose(positive+negative,0,abs_tol=2e-9)
j21, j22 = (bisect_zero(lambda x:bessel_j(2,x),a,b) for a,b in ((5,6),(8,9)))
assert isclose(j21/j22,.610131085208,abs_tol=2e-9)
for angle in (pi/4,3*pi/4,5*pi/4,7*pi/4):
    assert abs(cos(2*angle)) < 1e-14
for radius, sign in ((.25,1),(.8,-1)):
    for angle in (0,pi/2,pi,3*pi/2):
        assert sign*cos(2*angle)*bessel_j(2,j22*radius)*cos(2*angle) > 0
i0 = lambda x:fsum((x*x/4)**n/factorial(n)**2 for n in range(20))
k0 = lambda x:midpoint(lambda s:exp(-x*cosh(s)),0,10)
assert i0(0)==1 < i0(1) < i0(2)
assert k0(.1) > k0(1) > k0(2) > 0

# 091–095: Legendre identities, normalizations and spherical radial powers.
legendre = (
    lambda x:1,
    lambda x:x,
    lambda x:(3*x*x-1)/2,
    lambda x:(5*x**3-3*x)/2,
)
first = (lambda x:0,lambda x:1,lambda x:3*x,lambda x:(15*x*x-3)/2)
second = (lambda x:0,lambda x:0,lambda x:3,lambda x:15*x)
for n, pn in enumerate(legendre):
    assert pn(1) == 1
    for x in (-.9,-.2,0,.25,.86):
        assert isclose(pn(-x),(-1)**n*pn(x),abs_tol=1e-14)
        assert abs((1-x*x)*second[n](x)-2*x*first[n](x)+n*(n+1)*pn(x)) < 1e-14
    for m, pm in enumerate(legendre):
        expected = 2/(2*n+1) if n==m else 0
        assert isclose(midpoint(lambda x:pn(x)*pm(x),-1,1,count=32768),expected,abs_tol=4e-9)
for z in (-1/sqrt(3),1/sqrt(3)):
    assert abs(legendre[2](z)) < 1e-14
for theta, value in ((0,0),(pi/4,-1.5),(pi/2,0),(3*pi/4,1.5),(pi,0)):
    assert isclose(-3*cos(theta)*sin(theta),value,abs_tol=1e-14)
for p in (2,-3):
    assert p*(p-1)+2*p-6 == 0

# 096–100: independent checks of boundary data and time amplitudes.
for t, amplitude in ((0,1),(log(2),.5),(log(4),.25)):
    assert isclose(exp(-t),amplitude)
    assert abs(amplitude*bessel_j(0,j01)) < 1e-13
j11 = bisect_zero(lambda x:bessel_j(1,x),3,4)
assert isclose(j11,3.8317059702,abs_tol=1e-10)
for amplitude in (.7,.35):
    assert abs(-amplitude*j11*bessel_j(1,j11)) < 1e-13
    mean = 2*midpoint(lambda r:r*(1+amplitude*bessel_j(0,j11*r)),0,1)
    assert isclose(mean,1,abs_tol=1e-8)
a = .45
annulus_det = lambda k:bessel_j(0,k*a)*bessel_y0(k)-bessel_y0(k*a)*bessel_j(0,k)
k = bisect_zero(annulus_det,5,6)
assert isclose(k,5.6676,abs_tol=5e-5)
annulus_mode = lambda r:bessel_j(0,k*a)*bessel_y0(k*r)-bessel_y0(k*a)*bessel_j(0,k*r)
assert abs(annulus_mode(a)) < 1e-14 and abs(annulus_mode(1)) < 1e-13
assert 2*pi/sqrt(k*k+1/(4*a*a)) > 1-a  # No room for two nodal intervals.
assert all(annulus_mode(a+(1-a)*i/100)>0 for i in range(1,100))
for h in (1,3):
    factor = 1/(1+h)
    for x in (-1,-.5,0,.7,1):
        assert isclose(factor*x+h*factor*x,x,abs_tol=1e-14)
assert isclose(cos(pi),-1) and isclose(cos(2*pi),1)
assert 0 < exp(-2*pi) < exp(-pi) < 1

print(f"PASS: {len(names)} ordered editable TikZ drawings and mathematical checks.")
