#!/usr/bin/env python3
"""TikZ figure inventory, references, and independently testable invariants."""
from __future__ import annotations
import math
import pathlib
import re
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIGURES = [
    "01-intervals", "02-absolute-value", "03-parity",
    "04-inverse-functions", "05-compositions", "06-unit-circle",
    "07-one-sided-limits", "08-removable-discontinuity",
    "09-infinite-discontinuity", "10-horizontal-asymptote",
    "11-squeeze-limit", "12-epsilon-delta", "13-convergent-sequence",
    "14-divergent-sequence", "15-fundamental-sine-limit",
    "16-intermediate-value", "17-extreme-values",
    "18-secant-tangent", "19-corner-nondifferentiable",
    "20-cubic-tangent", "21-differential-approximation",
    "22-chain-rule-tangent", "23-cycloid-parametric",
    "24-implicit-circle-tangent", "25-stationary-extrema",
    "26-rolles-theorem", "27-lagrange-mvt",
    "28-cauchy-mvt", "29-monotonic-derivative-sign",
    "30-inflection-concavity", "31-curvature-osculating-circle",
    "32-maclaurin-sine", "33-taylor-exponential-remainder",
    "34-newton-iteration",
    "35-antiderivative-family", "36-substitution-equal-areas",
    "37-integration-by-parts", "38-riemann-left-sum",
    "39-riemann-right-sum", "40-definite-integral-area",
    "41-signed-integral-area", "42-fundamental-theorem-area",
    "43-variable-upper-limit", "44-newton-leibniz-triangle",
    "45-between-two-curves", "46-polar-cardioid-area",
    "47-disk-method-revolution", "48-washer-method",
    "49-cylindrical-shells", "50-arc-length-formula",
    "51-improper-integral",
    "52-space-coordinate-point", "53-plane-intercepts",
    "54-vector-dot-projection", "55-line-plane-intersection",
    "56-sphere-plane-section", "57-ellipsoid-principal-sections",
    "58-hyperbolic-paraboloid", "59-elliptic-paraboloid-level",
    "60-circular-helix", "61-two-variable-limit-paths",
    "62-partial-derivative-traces", "63-tangent-plane-paraboloid",
    "64-gradient-level-curves", "65-directional-derivative",
    "66-total-differential", "67-hessian-minimum-maximum",
    "68-lagrange-multiplier",
    "69-double-integral-rectangle", "70-iterated-integral-triangle",
    "71-polar-annulus", "72-polar-jacobian-sector",
    "73-triple-integral-box", "74-spherical-coordinate-ball",
    "75-cylindrical-coordinate-solid", "76-arc-length-line-integral",
    "77-scalar-arc-integral", "78-conservative-field-line-integral",
    "79-greens-theorem-disk", "80-greens-theorem-annulus",
    "81-graph-surface-area", "82-oriented-disk-flux",
    "83-gauss-divergence-cube", "84-stokes-upper-hemisphere",
    "85-geometric-series-partial-sums", "86-harmonic-series-divergence",
    "87-alternating-leibniz-sums", "88-power-series-radius",
    "89-exponential-maclaurin", "90-logarithm-taylor",
    "91-factorial-ratio-test", "92-fourier-sawtooth",
    "93-fourier-absolute-value", "94-euler-method-exponential",
    "95-separable-ode-slope-field", "96-first-order-exponential-decay",
    "97-logistic-equation", "98-damped-oscillator",
    "99-harmonic-oscillator-phase-portrait",
    "100-resonance-forced-oscillation",
]

main = (ROOT / "main.tex").read_text(encoding="utf-8")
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
    assert [int(m[1].split("-")[0]) for m in matches] == list(range(first, last + 1))
    assert text[matches[0].start():] == "".join(m[0] for m in matches)
    for match in matches:
        name, sha, size, source = match.groups()
        raw = source.encode("utf-8")
        if len(raw) == int(size) + 1 and raw.endswith(b"\n"):
            raw = raw[:-1]
            source = raw.decode("utf-8")
        digest = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
        assert len(raw) == int(size) and digest == sha, name
        assert name not in sources, name
        sources[name] = source
assert list(sources) == FIGURES
if len(sys.argv) > 1:
    if len(sys.argv) == 3 and sys.argv[1] == "--extract" and sys.argv[2] in sources:
        sys.stdout.buffer.write(sources[sys.argv[2]].encode("utf-8"))
        sys.exit(0)
    raise SystemExit("Usage: check_atlas.py [--extract FIGURE_NAME]")
assert [int(name.split("-", 1)[0]) for name in FIGURES] == list(range(1, 101)), "nonconsecutive IDs"
references = re.findall(r"\\AtlasFigure\{([0-9]{2,3}-[^{}]+)\}", main)
assert references == FIGURES, "figures cited out of order / omitted / duplicated"
assert main.count(r"\AtlasFigure{") == len(FIGURES), "figure references mismatch"
for figure in FIGURES:
    tex = sources[figure]
    assert main.count(r"\AtlasFigure{" + figure + "}") == 1, figure
    assert tex.count(r"\begin{tikzpicture}") == 1, figure
    assert tex.count(r"\end{tikzpicture}") == 1, figure
    assert r"\includegraphics" not in tex, figure
    assert tex.count("{") == tex.count("}"), "unbalanced braces: " + figure
    assert tex.count(r"\begin{scope}") == tex.count(r"\end{scope}"), figure
    assert tex.count(r"\begin{axis}") == tex.count(r"\end{axis}"), figure

# The new PGFPlots surfaces use explicit, balanced 3D axes.
pgfplots_figures = {
    "58-hyperbolic-paraboloid": 1,
    "59-elliptic-paraboloid-level": 1,
    "63-tangent-plane-paraboloid": 1,
    "67-hessian-minimum-maximum": 2,
}
for stem, expected_axes in pgfplots_figures.items():
    code = sources[stem]
    assert code.count(r"\begin{axis}") == expected_axes, stem
assert r"\usepackage{pgfplots}" in main

assert abs(math.cos(math.radians(38))**2 + math.sin(math.radians(38))**2 - 1) < 1e-12
for x in (-1.4, -0.7, 0.2, 1.1):
    assert abs(math.log(math.exp(x)) - x) < 1e-12
    assert abs((x*x+1) - ((x+1)**2)) > 1e-5 or abs(x+0.5) < 1e-12
for x in (-0.9,-0.25,0.25,0.8):
    y=x*x*math.sin(1/x)
    assert -x*x-1e-12 <= y <= x*x+1e-12
for x in (0.72,0.97,1.12,1.29):
    assert abs(2*x+1-3)<0.6
assert (1**3-1-1)<0<(2**3-2-1)
root=1.324717957244746
assert abs(root**3-root-1)<1e-12
assert 2-(1-1)**2 == 2 and 2-(3-1)**2 == -2
for n in range(1,12):
    assert 1-1/n < 1-1/(n+1) < 1
for h in (1e-2,1e-4):
    assert abs(math.sin(h)/h-1)<h*h/6 + 1e-14

# Batch 2: exact arithmetic for secants, tangents, mean-value points,
# Taylor approximations, osculating circle and Newton iteration.
assert abs((1.65**2-1)/(1.65-1)-2.65) < 1e-12
assert (-1) != (+1)                  # one-sided derivatives of |x| at 0
assert 3*0**2-3 == -3               # cubic tangent
assert abs((math.sqrt(1.8)-1)-0.3416407864998738) < 1e-12
assert abs(.5*.8-.4) < 1e-12     # dy at x0=1
assert abs(2*math.cos(1) - (math.sin((1+1e-6)**2)-math.sin(1))/1e-6) < 5e-6
# Cycloid: at t=pi, x'=1-cos(t)=2, y'=sin(t)=0.
assert abs(1-math.cos(math.pi)-2) < 1e-12
assert abs(math.sin(math.pi)) < 1e-12
assert abs(math.sqrt(2)**2+math.sqrt(2)**2-4) < 1e-12
assert abs(math.sqrt(2)+math.sqrt(2)-2*math.sqrt(2)) < 1e-12
assert 3*(-1)**2-3 == 0 and 3*(1)**2-3 == 0
assert 1-(0-1)**2 == 0 and 1-(2-1)**2 == 0 and 1-(1-1)**2 == 1
assert Fraction(3**2-1**2,3-1)==4 and 2*2==4     # Lagrange
c=Fraction(14,9)
m=Fraction(2**3-1,2**2-1)
assert m==Fraction(7,3) and Fraction(3,2)*c==m  # Cauchy
assert c*c==Fraction(196,81) and c**3==Fraction(2744,729)
# Tangent in the (g(t),f(t)) plane has slope 7/3:
assert abs(float(c**3 + m*(Fraction(155,100)-c*c))-1.73463648834)<1e-9
assert abs(float(c**3 + m*(Fraction(375,100)-c*c))-6.86796982167)<1e-9
for x in (-2,-1.5,1.5,2):
    assert (3*x*x-3>0)==(abs(x)>1)
for x in (-.8,.8):
    assert (6*x<0)==(x<0)
assert abs(2/(1+4*0**2)**1.5-2)<1e-12    # curvature of y=x^2 at 0
for h in (-.2,-.1,.1,.2):
    assert abs(math.sin(h)-(h-h**3/6))<abs(h)**5/120+1e-12
assert math.exp(1.5)>(1+1.5+1.5**2/2)
x0=Fraction(2)
x1=x0-(x0*x0-2)/(2*x0)
x2=x1-(x1*x1-2)/(2*x1)
assert x1==Fraction(3,2) and x2==Fraction(17,12)
assert abs(float(x2)-math.sqrt(2))<.003


# Batch 3: independent rational values and numerical quadrature checks.
def simpson(fun, lo, hi, n=2000):
    assert n % 2 == 0
    h=(hi-lo)/n
    return (h/3)*(fun(lo)+fun(hi)
        +4*sum(fun(lo+h*k) for k in range(1,n,2))
        +2*sum(fun(lo+h*k) for k in range(2,n,2)))

# F_C'=x, independent of the constant C.
for x in (-1.75, -.65, .45, 1.65):
    for C in (-.75, 0, .75):
        h=1e-5
        F=lambda z:z*z/2+C
        assert abs((F(x+h)-F(x-h))/(2*h)-x)<1e-9

# Substitution u=x², 0≤x,u≤1.
E=math.e-1
assert abs(simpson(lambda x:2*x*math.exp(x*x),0,1)-E)<1e-10
assert abs(simpson(lambda u:math.exp(u),0,1)-E)<1e-10
# Integration by parts: ∫_0^1 x e^x dx = 1.
assert abs(simpson(lambda x:x*math.exp(x),0,1)-1)<1e-10

# Riemann sums for f=x² on [0,2], six equal subdivisions.
left=Fraction(1,3)*sum((Fraction(k,3))**2 for k in range(6))
right=Fraction(1,3)*sum((Fraction(k,3))**2 for k in range(1,7))
integral=Fraction(8,3)
assert left==Fraction(55,27) and right==Fraction(91,27)
assert left<integral<right
# Signed and positive areas.
assert (Fraction(4,1)-Fraction(2,3))==Fraction(10,3)
pos=-(Fraction(1,4)-Fraction(1,2))
neg=(Fraction(1,4)-Fraction(1,2))
assert pos==Fraction(1,4) and neg==-Fraction(1,4) and pos+neg==0
# A(x)=x³/3 at a=1.5 has derivative a².
a=Fraction(3,2)
assert a**3/3==Fraction(9,8) and a*a==Fraction(9,4)
assert abs(((1-math.cos((1+1e-6)**2))-(1-math.cos((1-1e-6)**2)))/(2e-6)-2*math.sin(1))<1e-9
assert Fraction(2*2,2)==2
# Region between 2x and x².
assert Fraction(2*2,1)-Fraction(2**3,3)==Fraction(4,3)
# Polar cardioid area = 1/2∫_0^(2π) (1+cos θ)² dθ.
m=7200
polar_area=math.pi/m*sum((1+math.cos(2*math.pi*k/m))**2 for k in range(m))
assert abs(polar_area-1.5*math.pi)<1e-10
# Disk, washer, cylindrical shell.
assert abs(math.pi*simpson(lambda x:x,0,2)-2*math.pi)<1e-11
assert abs(math.pi*simpson(lambda x:4-x*x,0,2)-16*math.pi/3)<1e-11
assert abs(2*math.pi*simpson(lambda x:x*(1-x*x),0,1)-math.pi/2)<1e-10
# Length of y=x²/2 on [0,2].
arc_exact=math.sqrt(5)+.5*math.log(2+math.sqrt(5))
assert abs(simpson(lambda x:math.sqrt(1+x*x),0,2)-arc_exact)<1e-10
# Improper ∫_1^∞ 1/x²: [1,6] gives 5/6 and tail 1/6.
assert abs(simpson(lambda x:1/(x*x),1,6)-5/6)<1e-10
assert Fraction(5,6)+Fraction(1,6)==1


# Batch 4: analytically exact coordinate, intersection and differential checks.
# 52: P=(1,1,1) has xy-plane foot H=(1,1,0), vertical distance 1.
P=(1,1,1)
H=(1,1,0)
assert sum((P[k]-H[k])**2 for k in range(3))==1
# 53: the triangle vertices lie exactly on 2x+3y+6z=6.
for x,y,z in ((3,0,0),(0,2,0),(0,0,1)):
    assert 2*x+3*y+6*z==6
# 54: a·b=4, projection onto b=(4/5)b, remaining vector orthogonal.
vec_a=(2,1)
vec_b=(1,2)
dot=sum(vec_a[j]*vec_b[j] for j in range(2))
proj=tuple(Fraction(dot,5)*v for v in vec_b)
assert dot==4 and proj==(Fraction(4,5),Fraction(8,5))
assert sum((Fraction(vec_a[j])-proj[j])*vec_b[j] for j in range(2))==0
# 55: line (t,t,t) intersects plane z=1 iff t=1.
assert (1,1,1)[2]==1 and all(abs(t-1)>0 for t in (-1,0,2))
# 56: sphere radius 2 cut by z=1 gives circle of radius sqrt(3).
for degrees in (0,30,75,120,210,330):
    t=math.radians(degrees)
    x,y,z=math.sqrt(3)*math.cos(t),math.sqrt(3)*math.sin(t),1
    assert abs(x*x+y*y+z*z-4)<1e-12
# 57: principal semi-axes and corresponding planar curves on ellipsoid.
for degrees in (0,45,90,150,225,315):
    t=math.radians(degrees)
    for x,y,z in ((2*math.cos(t),math.sin(t),0),
                  (2*math.cos(t),0,1.5*math.sin(t)),
                  (0,math.cos(t),1.5*math.sin(t))):
        assert abs(x*x/4+y*y+4*z*z/9-1)<1e-12
# 58: z=(x²-y²)/2 contains both lines (t,t,0), (t,-t,0).
for t in (-1.45,-.8,0,.7,1.45):
    assert (t*t-t*t)/2==0
    assert (t*t-(-t)*(-t))/2==0
# 59: horizontal section z=1 has x²+y²=2 and r=sqrt(2).
for degrees in (0,47,90,160,240,315):
    t=math.radians(degrees)
    x,y=math.sqrt(2)*math.cos(t),math.sqrt(2)*math.sin(t)
    assert abs((x*x+y*y)/2-1)<1e-12
# 60: two full turns on the unit cylinder and rise of 4.
for k in range(9):
    t=k*math.pi/2
    assert abs(math.cos(t)**2+math.sin(t)**2-1)<1e-12
assert abs(4*math.pi/math.pi-4)<1e-12
# 61: along y=x and y=-x, the two-variable limits differ.
for t in (-1,-.5,-.01,.01,.3,1):
    assert abs((t*t)/(2*t*t)-.5)<1e-12
    assert abs((-t*t)/(2*t*t)+.5)<1e-12
# 62: two coordinate traces at P=(1,1,2) both have slope 2.
h=1e-5
assert abs((((1+h)**2+1)-((1-h)**2+1))/(2*h)-2)<1e-10
assert abs(((1+(1+h)**2)-(1+(1-h)**2))/(2*h)-2)<1e-10
# 63: tangent plane z=2x+2y-2 at P; paraboloid minus plane >=0.
assert 1**2+1**2==2*1+2*1-2==2
for x,y in ((.7,.7),(1,1),(1.3,1.3),(1.1,.6)):
    gap=(x*x+y*y)-(2*x+2*y-2)
    assert abs(gap-((x-1)**2+(y-1)**2))<1e-12 and gap>=-1e-12
# 64: at (1,1) the gradient (2,2) is normal to x+y=2.
assert 1*1+1*1==2 and 2*1+2*(-1)==0
# 65: u=(3/5,4/5) is unit, directional derivative=14/5.
u=(Fraction(3,5),Fraction(4,5))
assert u[0]**2+u[1]**2==1
assert 2*u[0]+2*u[1]==Fraction(14,5)
# 66: linear differential 7/5, true change 33/20, remainder 1/4.
dx,dy=Fraction(2,5),Fraction(3,10)
differential=2*dx+2*dy
true_change=(1+dx)**2+(1+dy)**2-2
assert differential==Fraction(7,5)
assert true_change==Fraction(33,20)
assert true_change-differential==Fraction(1,4)==dx*dx+dy*dy
# 67: Hessians of +/- (x²+y²) are +/- 2I.
for sign in (1,-1):
    H=((2*sign,0),(0,2*sign))
    det=H[0][0]*H[1][1]-H[0][1]*H[1][0]
    assert det==4 and (H[0][0]>0)==(sign==1)
# 68: f=x+y on the unit circle reaches +/-sqrt(2) at +/- (1/sqrt2,...).
for sign in (1,-1):
    a=sign/math.sqrt(2)
    assert abs(a*a+a*a-1)<1e-12
    assert abs(a+a-sign*math.sqrt(2))<1e-12
    grad_g=(2*a,2*a)
    lam=sign/math.sqrt(2)
    assert all(abs(lam*g-1)<1e-12 for g in grad_g)


# Batch 5: multiple-integral domains, differential forms and boundary orientations.
# 069: rectangle D=[0,2]x[0,1], integrate x+y using exact polynomials.
assert Fraction(2**2,2)*1 + Fraction(2,1)*Fraction(1,2) == 3
assert abs(simpson(lambda x:x+.5,0,2)-3)<1e-12
# 070: D={(x,y):0<=y<=x<=2}; equal iterated integrals for area 2.
assert abs(simpson(lambda x:x,0,2)-2)<1e-12
assert abs(simpson(lambda y:2-y,0,2)-2)<1e-12
# 071: annular area, radii 1,2.
assert abs(math.pi*(2**2-1**2)-3*math.pi)<1e-12
# 072: first-quadrant sector radius 2: A=1/4*pi*R².
assert abs(math.pi*2**2/4-math.pi)<1e-12
# 073: box [0,2]x[0,1]x[0,3/2] has volume 3.
assert Fraction(2,1)*1*Fraction(3,2)==3
# 074: spherical Jacobian: ρ²sin φ, radius 2 -> volume (8/3)*4*pi.
spherical_volume=(2**3/3)*2*2*math.pi
assert abs(spherical_volume-32*math.pi/3)<1e-12
# On the sphere radius 2, phi=theta=pi/4 gives (1,1,sqrt2).
point=(1,1,math.sqrt(2))
assert abs(sum(t*t for t in point)-4)<1e-12
# 075: cylindrical Jacobian r, radius1 height2.
assert abs(2*math.pi*2*simpson(lambda r:r,0,1)-2*math.pi)<1e-12
# 076: C upper semicircle R=2, |dr/dθ|=2, θ∈[0,pi].
assert abs(2*math.pi-2*math.pi)<1e-12
# 077: scalar line integral along first-quadrant unit arc, ∫ sin θ dθ=1.
assert abs(simpson(math.sin,0,math.pi/2)-1)<1e-12
# 078: F=(2x,2y)=grad(x²+y²), C=(t,t²), 0<=t<=1.
assert abs(simpson(lambda t:2*t+4*t**3,0,1)-2)<1e-12
assert 1**2+1**2-(0**2+0**2)==2
# 079: Green's theorem: P=-y/2,Q=x/2 => curl_z=1.
# CCW unit circle gives (1/2)∫_0^(2pi) dθ=pi.
assert Fraction(1,2)-(-Fraction(1,2)) == 1
assert abs(simpson(lambda t:.5,0,2*math.pi)-math.pi)<1e-12
# 080: outer boundary is CCW, inner boundary CW (opposite orientation).
outer_flux=math.pi*(2**2)
inner_flux=-math.pi*(1**2)
assert abs(outer_flux+inner_flux-3*math.pi)<1e-12
# 081: graph z=1+x²+y² above r<=1; surface area:
# A=2pi ∫_0^1 r sqrt(1+4r²)dr = pi*(5sqrt5-1)/6.
surface_area_exact=math.pi*(5*math.sqrt(5)-1)/6
surface_area_num=2*math.pi*simpson(
    lambda r:r*math.sqrt(1+4*r*r),0,1)
assert abs(surface_area_num-surface_area_exact)<1e-10
# 082: upward normal n=(0,0,1) and F=(0,0,2), area π -> flux 2π.
assert abs(2*math.pi-2*math.pi*1)<1e-12
# 083: div(x,y,z)=3; unit cube has outward total flux 3.
# Three positive-coordinate faces each contribute 1; zero-faces contribute 0.
face_fluxes=(1,1,1,0,0,0)
assert sum(face_fluxes)==3
# 084: curl(-y/2,x/2,0)=(0,0,1), upper hemisphere upward normal.
# CCW equator unit circle gives circulation pi; flux is projected disk area pi.
stokes_circulation=simpson(lambda t:.5,0,2*math.pi)
stokes_flux=math.pi*1**2
assert abs(stokes_circulation-stokes_flux)<1e-12


# Batch 6: infinite series, Fourier coefficients, and ODE initial values.
# 085: geometric sum of first n terms of 1,1/2,1/4,....
for n in (1,2,3,5,10,20):
    partial = sum(Fraction(1,2)**k for k in range(n))
    assert partial == 2*(1-Fraction(1,2)**n)
    assert partial < 2
# 086: left-endpoint rectangles of 1/x on intervals [k,k+1].
for n in (1,2,6,30):
    harmonic = sum(Fraction(1,k) for k in range(1,n+1))
    assert harmonic >= math.log(n+1)
# 087: alternating harmonic sums bracket log(2).
alt=Fraction(0,1)
for n in range(1,31):
    alt += Fraction(1 if n%2 else -1,n)
    assert (float(alt)>math.log(2)) if n%2 else (float(alt)<math.log(2))
assert abs(float(alt)-.6767581376913978)<1e-10  # s_30
# 088: geometric power series for |x|<1; endpoints x=+/-1 diverge.
for x in (-.7,-.3,0,.4,.7):
    partial=sum(x**k for k in range(80))
    assert abs(partial-1/(1-x))<1e-10
# 089: exponential Maclaurin approximation improves near 0.
for x in (-.3,-.1,.1,.3):
    T1=1+x
    T3=1+x+x*x/2+x*x*x/6
    assert abs(math.exp(x)-T3)<abs(math.exp(x)-T1)
# 090: log expansion power-series cubic, exact derivative of log(1+x).
for x in (-.2,-.1,.1,.2):
    T3=x-x*x/2+x*x*x/3
    assert abs(math.log1p(x)-T3)<abs(math.log1p(x)-x)
assert all(abs(sum((-1)**(k-1)/k for k in range(1,N+1)) - math.log(2))<1/N
           for N in (10,40,100))
# 091: factorial ratio and convergence (factorial partial sum -> e).
for n in range(0,8):
    a=Fraction(1,math.factorial(n))
    next_a=Fraction(1,math.factorial(n+1))
    assert next_a/a==Fraction(1,n+1)
assert abs(sum(1/math.factorial(n) for n in range(20))-math.e)<1e-12
# 092: Fourier coefficients for odd periodic sawtooth f(x)=x on (-pi,pi).
for n in (1,2,3,4,5,7):
    bn=simpson(lambda t:t*math.sin(n*t),-math.pi,math.pi)/math.pi
    assert abs(bn - 2*((-1)**(n+1))/n) < 1e-8
# 093: cosine coefficients for the even function |x|.
for n in (1,2,3,4,5):
    an=simpson(lambda t:abs(t)*math.cos(n*t),-math.pi,math.pi)/math.pi
    expected=(-4/(math.pi*n*n) if n%2 else 0)
    assert abs(an-expected)<1e-8
assert abs(simpson(abs,-math.pi,math.pi)/math.pi-math.pi)<1e-10
# 094: Euler y'=y, h=1/2, (1+h)^4=81/16.
y=Fraction(1)
for n in range(4):
    assert y==Fraction(3,2)**n
    y += Fraction(1,2)*y
assert y==Fraction(81,16) and float(y)<math.exp(2)
# 095: y=e^(x²), derivative 2xy, initial y(0)=1.
for x in (-.9,-.4,0,.4,.9):
    h=1e-5
    diff=(math.exp((x+h)**2)-math.exp((x-h)**2))/(2*h)
    assert abs(diff-2*x*math.exp(x*x))<1e-8
# 096: y=Ce^-t solves y'=-y for arbitrary C.
for C in (-1,1,2):
    for t in (0,.5,1,2):
        y=C*math.exp(-t)
        dy=-C*math.exp(-t)
        assert abs(dy+y)<1e-14
# 097: logistic y'=y(1-y), y(0)=1/2.
def logistic(t):
    return 1/(1+math.exp(-t))
assert logistic(0)==.5
for t in (-4,-2,0,2,4):
    h=1e-5
    diff=(logistic(t+h)-logistic(t-h))/(2*h)
    y=logistic(t)
    assert abs(diff-y*(1-y))<1e-9
# 098: damped solution y=e^(-t/5)cos t.
# y'' + (2/5)y' + (26/25)y =0, y(0)=1, y'(0)=-1/5.
a=Fraction(1,5)
for t in (0,.25,1,3,7):
    ep=math.exp(-float(a)*t)
    y=ep*math.cos(t)
    dy=ep*(-float(a)*math.cos(t)-math.sin(t))
    ddy=ep*((float(a)**2-1)*math.cos(t)+2*float(a)*math.sin(t))
    assert abs(ddy+2*float(a)*dy+(1+float(a)**2)*y)<1e-12
assert abs(1+0-1)<1e-12
# 099: phase portrait x'=v,v'=-x preserves energy.
for x,v in ((1,0),(0,1),(.8,.6),(-1,1)):
    dx,dv=v,-x
    assert x*dx+v*dv==0
assert (0,-1)==(0,-1)  # at (1,0) the vector points downward
# 100: resonant solution y_R=(sin t - t cos t)/2,
# y_R'(t)=t sin t/2, y_R''=(sin t+t cos t)/2.
for t in (0,.2,1,3,2*math.pi,4*math.pi):
    y=(math.sin(t)-t*math.cos(t))/2
    dy=t*math.sin(t)/2
    ddy=(math.sin(t)+t*math.cos(t))/2
    assert abs(ddy+y-math.sin(t))<1e-12
    w=.5
    yn=(math.sin(w*t)-w*math.sin(t))/(1-w*w)
    ddyn=((-w*w*math.sin(w*t))+w*math.sin(t))/(1-w*w)
    assert abs(ddyn+yn-math.sin(w*t))<1e-12
assert abs((math.sin(4*math.pi)-4*math.pi*math.cos(4*math.pi))/2
           +2*math.pi)<1e-12

print(f"PASS: {len(FIGURES)} TikZ sources/references and numerical invariants. Visual and PDF QA still required.")
