#!/usr/bin/env python3
"""Check the figure inventory and recompute the atlas's geometric examples."""
from fractions import Fraction
from itertools import product
from math import cos, cosh, isclose, pi, sin, sinh, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
figures = re.findall(r"(?m)^\\GeometryFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\GeometryFigure.+\}\{([^{}]+)\}$", main)
assert [int(name[:3]) for name in figures] == list(range(1, 101))
assert len(labels) == len(set(labels)) == len(figures)
assert sorted(p.stem for p in (ROOT / "figures").glob("*.tex")) == figures
for name in figures:
    source = (ROOT / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
    assert r"\includegraphics" not in source, name

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))

def scale(a, k):
    return tuple(k*x for x in a)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)

# 001--005: coordinate planes, squared distances, and sphere sections.
point = (3, 2, 2)
assert add(add((3, 0, 0), (0, 2, 0)), (0, 0, 2)) == point
octants = set(product((-1, 1), repeat=3))
assert len(octants) == 8
for index, foot in enumerate(((0, 2, 2), (3, 0, 2), (3, 2, 0))):
    assert foot[index] == 0
    assert sub(point, foot) == tuple(point[index] if i == index else 0 for i in range(3))
ah, hb = (2, 3, 0), (0, 0, 6)
assert dot(ah, hb) == 0 and dot(ah, ah) == 13
assert dot(add(ah, hb), add(ah, hb)) == 49
assert [25-c*c for c in (0, 3, 5, 6)] == [25, 16, 0, -11]

# 006--011: operations on components and the orthogonal decomposition.
assert sub((2, 1), (0, 0)) == sub((3, 3), (1, 2)) == (2, 1)
assert add((3, 1), (1, 2)) == (4, 3)
assert scale((2, 1), 2) == (4, 2)
assert scale((2, 1), Fraction(-3, 2)) == (-3, Fraction(-3, 2))
assert tuple(dot(point, u) for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))) == point
a, b = (3, 0), (2, 2)
assert dot(a, b) == 6 and Fraction(dot(a, b)**2, dot(a, a)*dot(b, b)) == Fraction(1, 2)
v, u = (3, 2), (1, 0)
proj = scale(u, Fraction(dot(v, u), dot(u, u)))
assert proj == (3, 0) and dot(sub(v, proj), u) == 0

# 012--017: right-hand orientation, area, volume, and perpendicular feet.
assert cross((2, 0, 0), (0, 2, 0)) == (0, 0, 4)
assert cross((0, 2, 0), (2, 0, 0)) == (0, 0, -4)
assert cross((4, 0, 0), (Fraction(3, 2), Fraction(5, 2), 0)) == (0, 0, 10)
assert dot(cross((3, 0, 0), (0, 2, 0)), (1, Fraction(1, 2), 2)) == 12
assert cross((2, 3, 0), (1, 0, 0)) == (0, 0, -3)
assert dot(sub((2, 3, 0), (2, 0, 0)), (1, 0, 0)) == 0
assert sub((1, 1, 3), (1, 1, 0)) == scale((0, 0, 1), 3)
ab = (0, 0, 2)
assert dot(ab, (1, 0, 0)) == dot(ab, (0, 1, 0)) == 0
assert dot(ab, ab) == 4

# 018--024: parametric lines and their relative positions.
p0, u = (1, Fraction(-2, 5), Fraction(13, 10)), (2, 1, 1)
line18 = (ROOT / "figures/018-parametric-line.tex").read_text()
point_data = re.search(r"\\foreach \\x/\\y/\\z/\\label in \{(.+)\} \{", line18).group(1)
for t, match in zip((-1, 0, 1, 2), re.finditer(r"(-?[\d.]+)/(-?[\d.]+)/(-?[\d.]+)/\{[^}]+\}", point_data), strict=True):
    assert tuple(map(Fraction, match.groups())) == add(p0, scale(u, t))
for t in (-2, 0, 3):
    x, y, z = add((1, 0, 0), scale((0, 2, 1), t))
    assert x == 1 and y == 2*z
n1, n2 = (0, 1, 0), (1, 0, 0)
assert cross(n1, n2) == (0, 0, -1)
assert dot((0, 0, 1), n1) == dot((0, 0, 1), n2) == 0
u, v = (-1, 0, 0), (1, 1, 0)
assert dot(u, v) < 0 and Fraction(dot(u, v)**2, dot(u, u)*dot(v, v)) == Fraction(1, 2)
assert add((0, 1, 1), (1, 1, 0)) == add((0, 3, 1), (1, -1, 0)) == (1, 2, 1)
assert cross((1, 1, 0), (1, -1, 0)) != (0, 0, 0)
u, v = (1, 0, 0), (2, 0, 0)
assert cross(u, v) == cross((Fraction(12, 5), 0, 0), u) == (0, 0, 0)
assert cross((0, 2, 0), u) != (0, 0, 0)
assert dot((1, 1, 2), cross((1, 0, 0), (0, 1, 0))) == 2

# 025--030: plane equations, intersection direction, and plane angle.
p0, n = (0, 0, 2), (0, 0, 1)
assert dot(sub((1, Fraction(-4, 5), 2), p0), n) == 0
n = cross((2, 0, 0), (0, 2, 2))
assert n == (0, -4, 4)
assert dot(n, (2, 0, 0)) == dot(n, (0, 2, 2)) == 0
for axis, intercept in enumerate((2, 3, 4)):
    vertex = tuple(intercept if i == axis else 0 for i in range(3))
    assert dot(vertex, (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4))) == 1
assert dot(sub((0, 0, 2), (0, 0, 0)), (0, 0, 1)) == 2
assert scale((0, 0, 1), 2) == (0, 0, 2)
assert cross((0, 1, 0), (0, 0, 1)) == (1, 0, 0)
for x in (-2, 0, 3):
    point = (x, 0, 1)
    assert dot(point, (0, 1, 0)) == 0 and dot(point, (0, 0, 1)) == 1
n1, n2 = (0, 0, 1), (0, -1, 1)
assert cross(n1, n2) == (1, 0, 0)
assert Fraction(dot(n1, n2)**2, dot(n1, n1)*dot(n2, n2)) == Fraction(1, 2)

# 031--034: line-plane incidence, inclination, and orthogonal projection.
n = (0, 0, 1)
assert dot((0, 0, 1), n) != 0
assert dot((1, 0, 0), n) == 0
assert [dot(p, n) for p in ((0, 0, 1), (0, 0, 0))] == [1, 0]
p0, u = (0, 0, 2), (1, 0, -1)
t = Fraction(-dot(p0, n), dot(u, n))
assert t == 2 and add(p0, scale(u, t)) == (2, 0, 0)
u = (1, 0, 1)
assert Fraction(dot(u, n)**2, dot(u, u)*dot(n, n)) == Fraction(1, 2)
for t in (0, 1, Fraction(-1, 2)):
    point = (3*t, t, 1+Fraction(3, 2)*t)
    foot = sub(point, scale(n, dot(point, n)))
    assert foot == (3*t, t, 0)
    assert cross(sub(point, foot), n) == (0, 0, 0)

# 035--039: translations, rotations, and polar coordinates.
assert sub((5, 3), (2, 1)) == (3, 2)
# Work in units of 1/sqrt(2) for the rotated basis.
new_x, new_y = (1, 1), (-1, 1)
assert dot(new_x, new_y) == 0
assert dot(new_x, new_x) == dot(new_y, new_y) == 2
assert add(scale(new_x, 2), new_y) == (1, 3)

def quadratic(x, y):
    return 5*x*x-6*x*y+5*y*y

def rotated_quadratic(X, Y):
    return quadratic(X-Y, X+Y)/2

assert [rotated_quadratic(*p) for p in ((1,0), (0,1), (1,1))] == [2, 8, 10]
assert [rotated_quadratic(*p) for p in ((-2,0), (2,0), (0,-1), (0,1))] == [8]*4
assert dot((3, 4), (3, 4)) == 25
assert add(scale((3, 4), Fraction(1, 5)), (0, 0)) == (Fraction(3,5), Fraction(4,5))
# Polar circle, evaluated with the doubled-angle identities.
for theta in (0, pi/6, pi/3, pi/2, -pi/2, -pi/4):
    r = 2*cos(theta)
    x, y = r*cos(theta), r*sin(theta)
    assert isclose(x, 1+cos(2*theta), abs_tol=1e-12)
    assert isclose(y, sin(2*theta), abs_tol=1e-12)
    assert isclose((x-1)**2+y*y, 1)

# 040--044: standard circle equations, tangent, chord, radical axis.
for x, y in ((5,-1),(-1,-1),(2,-4),(2,2),(0,0)):
    assert (x-2)**2+(y+1)**2-9 == x*x+y*y-4*x+2*y-4
a, b, p = (-2,0), (2,2), (2,0)
assert scale(add(a, b), Fraction(1, 2)) == (0,1)
assert dot(sub(a, (0,1)), sub(a, (0,1))) == 5
assert dot(sub(p, a), sub(p, b)) == 0
p = (3,4)
assert dot(p, p) == 25 and dot(p, (4,-3)) == 0
for x, y in ((Fraction(-4,5),Fraction(137,20)),(7,1)):
    assert 3*x+4*y == 25
assert dot((-4,3), (-4,3)) == dot((4,3), (4,3)) == 25
assert scale(add((-4,3), (4,3)), Fraction(1,2)) == (0,3)
assert dot((0,3), (8,0)) == 0
for x in (-1,2,4):
    assert x*x-(x-4)**2 == 8*x-16
assert 25-2**2 == 25-(2-4)**2 == 21

# 045--051: focus distances, eccentricity, tangent and affine images.
p = (3, Fraction(16,5))
def ellipse_eq(x, y):
    return Fraction(x*x,25)+Fraction(y*y,16)
assert ellipse_eq(*p) == 1
d1, d2 = sub(p, (-3,0)), sub(p, (3,0))
assert dot(d1, d1) == Fraction(34,5)**2
assert dot(d2, d2) == Fraction(16,5)**2
assert Fraction(34,5)+Fraction(16,5) == 10
assert 5**2-4**2 == 3**2
for e, b_over_a in ((0,1),(Fraction(3,5),Fraction(4,5)),(Fraction(4,5),Fraction(3,5))):
    assert e**2+b_over_a**2 == 1
gradient = (2*p[0]/25, 2*p[1]/16)
assert dot(gradient, (5,-3)) == 0
assert dot(p, (3,5)) == 25
directrix = 5/Fraction(3,5)
assert directrix == Fraction(25,3)
assert dot(sub((0,4), (3,0)), sub((0,4), (3,0))) == 25
assert 5/directrix == Fraction(3,5)
u, v = .5, sqrt(3)/2
assert isclose(u*u+v*v, 1)
assert isclose((3*u)**2/9+(2*v)**2/4, 1)
for x, y in ((0,0),(1,2),(3,-5)):
    assert quadratic(x-1,y-2)-8 == quadratic(x,y)+2*x-14*y+5
for X, Y in ((-2,0),(2,0),(0,-1),(0,1)):
    x = 1+(X-Y)/sqrt(2)
    y = 2+(X+Y)/sqrt(2)
    assert isclose(quadratic(x-1,y-2), 8)

# 052--057: hyperbola focal data, asymptotes, tangent, and rotation.
p = (5, Fraction(16, 3))
def hyperbola_form(x, y):
    return x*x/9-y*y/16

assert hyperbola_form(*p) == 1
d1, d2 = sub(p, (-5, 0)), sub(p, (5, 0))
assert dot(d1, d1) == Fraction(34, 3)**2
assert dot(d2, d2) == Fraction(16, 3)**2
assert Fraction(34, 3)-Fraction(16, 3) == 6
assert 5**2 == 3**2+4**2
for x, y in product((-3, 3), (-4, 4)):
    assert hyperbola_form(x, y) == 0
for x in (10, 100, 1000):
    gap = Fraction(4, 3)*(x-sqrt(x*x-9))
    assert isclose(gap, 12/(x+sqrt(x*x-9)), rel_tol=1e-9)
    assert 0 < gap < 12/x
assert hyperbola_form(3, 0) == hyperbola_form(-3, 0) == 1
assert hyperbola_form(0, 4) == hyperbola_form(0, -4) == -1
assert dot(p, (5, -3)) == 9
assert dot((5, -3), (3, 5)) == 0
assert (Fraction(2*p[0], 9), -p[1]/8) == scale((5, -3), Fraction(2, 9))
e = Fraction(5, 3)
assert 3/e == Fraction(9, 5)
assert Fraction(5-3, 1)/(3-3/e) == e
for X, Y in ((2,-2), (-2,2), (1,-4), (4,-1)):
    assert Fraction((X-Y)**2-(X+Y)**2, 2) == -2*X*Y == 8

# 058--063: parabola distance, chord, translation, and reflected ray.
p = (4, 4)
assert dot(sub(p, (1, 0)), sub(p, (1, 0))) == (p[0]+1)**2 == 25
assert [y for y in (-3,-2,-1,0,1,2,3) if y*y == 4] == [-2, 2]
assert 2-(-2) == 4
assert add((2,1), (1,0)) == (3,1)
for x in (-2,0,4,9):
    assert (Fraction(x,2)+2)**2-4*x == Fraction((x-4)**2,4)
d, n = (-1,0), (-1,2)
reflected = sub(d, scale(n, Fraction(2*dot(d,n), dot(n,n))))
assert reflected == scale(sub((1,0), p), Fraction(1,5))
assert dot(reflected, reflected) == 1
for x in (1,2,3):
    assert sqrt(8*x)>sqrt(4*x)

# 064--068: classification, reductions, and plotted loci.
def focus_directrix_rhs(x, e):
    return e**2*(x+1)**2-(x-1)**2

for x in (Fraction(1,3), 3):
    assert focus_directrix_rhs(x, Fraction(1,2)) == 0
for x in (Fraction(-1,5), -5):
    assert focus_directrix_rhs(x, Fraction(3,2)) == 0
for t in (-.7,-.2,0,.4,.7):
    for s in (-1,1):
        x, y = s*3*cosh(t), 4*sinh(t)
        assert isclose(hyperbola_form(x,y), 1, abs_tol=1e-12)
        assert isclose(hyperbola_form(3*sinh(t), s*4*cosh(t)), -1, abs_tol=1e-12)
    x, y = -13/5+12/5*cosh(t), 6/sqrt(5)*sinh(t)
    assert isclose(focus_directrix_rhs(x, 1.5), y*y, abs_tol=1e-12)
    x, y = 5/3+4/3*cos(t), 2/sqrt(3)*sin(t)
    assert isclose(focus_directrix_rhs(x, .5), y*y, abs_tol=1e-12)
for x,y in ((0,0),(1,1),(-2,2),(3,-3)):
    assert x*x-y*y == (x-y)*(x+y) == 0
    assert (x*x+y*y==0) == (x==y==0)
for y in (-3,-1,0,1,3):
    assert (y*y==1) == (y in (-1,1))
    assert (y*y==0) == (y==0)
    assert y*y!=-1
for u in (Fraction(1,2), 1, 2, -1, -2):
    x, y = 1+u, -1+2/u
    assert x*y+x-y == 3
    assert isclose(((x-1+y+1)/sqrt(2))**2-((y+1-(x-1))/sqrt(2))**2, 4)
assert [B*B-4*A*C for A,B,C in ((1,0,4),(0,0,1),(1,0,-4))] == [-16,0,16]

# 069--073: generators and sections of cylinders and cones.
for theta in (0, pi/6, pi/2, 2*pi/3, pi):
    c, s = cos(theta), sin(theta)
    for h in (-1.7, -.5, 0, 1, 1.5):
        x, y, z = 2*c, 2*s, h
        assert isclose(x*x+y*y, 4)
        assert sub((x,y,z), (x,y,0)) == (0,0,h)
        x, y, z = c, c*c/2, h
        assert isclose(2*y, x*x)
        assert sub((x,y,z), (x,y,0)) == (0,0,h)
        x, y, z = 2*c+h, s, h
        assert isclose((x-z)**2/4+y*y, 1)
        assert all(isclose(v, w, abs_tol=1e-12)
                   for v,w in zip(sub((x,y,z), (2*c,s,0)), (h,0,h)))
        assert isclose((h*c)**2+(h*s)**2, h*h, abs_tol=1e-12)
        assert isclose((2*h*c)**2/4+(h*s)**2, h*h, abs_tol=1e-12)
assert [(2*h,h) for h in (Fraction(1,2),1,Fraction(3,2))] == [(1,Fraction(1,2)),(2,1),(3,Fraction(3,2))]

# 074--079: rotational substitution and elliptic sections.
for theta in (0, pi/6, pi/2, 2*pi/3, pi):
    c, s = cos(theta), sin(theta)
    for h in (-1,-.75,0,.4,.75,1):
        r = sqrt(4-h*h)
        assert isclose((r*c)**2+(r*s)**2+h*h, 4)
        u = sqrt(1-h*h)
        assert isclose((3*u*c)**2/9+(2*u*s)**2/4+h*h, 1)
        r = sqrt(1+h*h)
        assert isclose((r*c)**2+(r*s)**2-h*h, 1)
    for h in (0,.3,.8,1.4,2.05):
        r = sqrt(2*h)
        assert isclose(((r*c)**2+(r*s)**2)/2, h, abs_tol=1e-12)
    for t in (-2,-1,0,1,2):
        assert isclose(((t*c)**2+(t*s)**2)/2, t*t/2, abs_tol=1e-12)
        r, z = 3+cos(t), sin(t)
        x, y = r*c, r*s
        assert isclose((sqrt(x*x+y*y)-3)**2+z*z, 1)
assert sqrt(4-1) == sqrt(3)
assert {3+cos(t) for t in (0,pi)} == {2,4}
assert 1-1.1**2 < 0

# 080--084: straight rulings, separated sheets, and saddle sections.
for t in (-1.35,-1,0,1,1.35):
    for theta in (0, pi/6, pi/2, 2*pi/3, pi):
        c, s = cos(theta), sin(theta)
        for sign in (-1,1):
            x, y, z = c-t*s, s+t*c, sign*t
            assert isclose(x*x+y*y-z*z, 1)
            h = sign*sqrt(1+t*t)
            assert isclose(h*h-(t*c)**2-(t*s)**2, 1)
    assert isclose(cosh(t)**2-sinh(t)**2, 1)
    assert isclose(sinh(t)**2-cosh(t)**2, -1)
for h in (.35,.8,1.4,2.05):
    assert isclose((2*sqrt(h))**2/4, h)
    assert isclose(sqrt(h)**2, h)
assert (1.28**2-1)>0 and (1**2-1)==0 and (.75**2-1)<0
for t in (-1,0,1):
    assert (t*t-0**2) == t*t and (0**2-t*t) == -t*t
    assert t*t-t*t == t*t-(-t)**2 == 0

# 085--089: parameters, projections, tangent, and the cusp.
def helix(t, radius):
    return radius*cos(t), radius*sin(t), t/pi

for t in (0, pi/4, pi/2, pi, 2*pi, 4*pi):
    x, y, z = helix(t, 2)
    xx, yy, zz = helix(t+2*pi, 2)
    assert isclose(x*x+y*y, 4)
    assert isclose(xx,x,abs_tol=1e-12) and isclose(yy,y,abs_tol=1e-12)
    assert isclose(zz-z,2)
    x, y, z = helix(t,1)
    assert isclose(x*x+y*y,1) and isclose(x,cos(pi*z),abs_tol=1e-12)

for t in (-2,-1,0,1,2):
    x,y,z = t,t*t,t**3
    assert y == x*x and z == x*y
assert cross((-1,1,-1),(1,1,1)) == (2,0,-2)
assert dot((2,4,8),(2,0,-2)) != 0
h = 1e-5
assert isclose((cos(h)-cos(-h))/(2*h),0,abs_tol=1e-9)
assert isclose((sin(h)-sin(-h))/(2*h),1) and (h-(-h))/(2*h) == 1
for t in (Fraction(-1,4),Fraction(1,4),Fraction(1,2)):
    assert (t**3)/(t*t)==t
assert (2*0,3*0**2,0)==(0,0,0)

# 090--095: plane sections and two-surface intersections.
assert 9-1**2 == 8
assert dot((1,0,1),(1,0,1)) == 2
assert dot((1,0,1),(0,1,0)) == dot((1,0,1),(1,0,-1)) == 0
assert [4-h*h for h in (1,2,Fraction(5,2))] == [3,0,Fraction(-9,4)]
for theta in (0,pi/7,pi/4,pi/2,pi,3*pi/2):
    c,s=cos(theta),sin(theta)
    x,y,z=1+sqrt(7/2)*s,sqrt(7)*c,1-sqrt(7/2)*s
    assert isclose(x+z,2) and isclose(dot((x,y,z),(x,y,z)),9)
    x,y,z=2*c,2*s,2*c
    assert isclose(x*x+y*y,4) and x==z
    for sign in (-1,1):
        z=sign*sqrt(5)
        assert isclose(x*x+y*y+z*z,9)
        z=sign*y
        assert isclose(x*x+z*z,4)
assert dot((2,0,2),(0,2,0))==0 and dot((2,0,2),(2,0,2))==8

# 096--100: tangent plane, perpendicular foot, plane pencil and reconstruction.
for x,y in ((1,1),(0,0),(2,-1),(Fraction(61,100),Fraction(139,100))):
    assert x*x+y*y-(2*x+2*y-2)==(x-1)**2+(y-1)**2
p,h,n=(3,0,1),(1,0,-1),(1,0,1)
assert dot(h,n)==0 and sub(p,h)==scale(n,2)
assert dot(sub(p,h),sub(p,h))==8
for a,b in ((1,0),(0,1),(1,1),(-1,2)):
    for z in (-2,0,1):
        assert dot((a,b,0),(0,0,z))==0
    assert dot((a,b,0),(-b,a,0))==0
for u,v in product((Fraction(-8,5),-1,0,1,Fraction(8,5)),repeat=2):
    x,y=(u+v)/2,(u-v)/2
    assert x*x-y*y==u*v
    if u==v==1:
        assert (x,y,u*v)==(1,0,1)
for t in (0,pi/4,pi/2,pi,3*pi/2):
    x,y,z=cos(t),sin(t),cos(t)**2
    assert isclose(x*x+y*y,1) and isclose(z,x*x)
    assert 0<=z<=1
assert {(round(cos(t)),round(sin(t)),round(cos(t)**2)) for t in (0,pi/2,pi,3*pi/2)} == {
    (1,0,1),(-1,0,1),(0,1,0),(0,-1,0)
}

print(f"PASS: {len(figures)} ordered editable TikZ figures and geometric checks.")
