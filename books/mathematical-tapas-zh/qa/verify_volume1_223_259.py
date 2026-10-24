#!/usr/bin/env python3
"""Volume I Tapas 223--259: exact source guards and independent math checks.

Covers 232, 234, 242, 243, 251, 254, 256, 258 selectively.
This is not a comprehensive 37-problem proof or a compiled-PDF check.
Python standard library only (for the CI environment).
"""
import math
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
P1=(ROOT/"chapters/volume1-problems-223-241.tex").read_text("utf8")
P2=(ROOT/"chapters/volume1-problems-242-259.tex").read_text("utf8")
A2=(ROOT/"chapters/volume1-original-answers-240-257.tex").read_text("utf8")
A3=(ROOT/"chapters/volume1-original-answers-258-276.tex").read_text("utf8")
assert r"\boxed{z=\sqrt{x^2+y^2}}" in P1
assert r"\rho\le z\le\sqrt{9-\rho^2}" in P1
assert "中文旧译的确定性转录错误" in P1
assert "Check the symmetries" in P2
assert "不把该提问直接列为已证实的原书定理错误" in P2
assert r"\left(x-\frac{r^2}{2z}\right)^2+y^2" in P2
assert "1.623225" in A2
assert "两端都印负号" in A2
assert r"-\frac{\sqrt2}{2}\le X\le\frac{\sqrt2}{2}" in A2
assert r"g\in C^2((0,\infty),\mathbb R)" in A3
assert r"g(t)=|t-1|^{3/2}" in A3
assert "原印可微范围的严格澄清" in P2
assert "第二处方向反转" in A2
assert "唯一的全局最小点" in A2

# Tapa248: choose an exact acute triangle A=(0,0), B=(4,0),
# C=(1,3), whose orthocenter is H=(1,1). Its three vertex
# distance gradients cancel the three inward side normals
# pairwise. Unlike the original English answer, neither
# gradient points TOWARD the corresponding vertex/side.
rt2=math.sqrt(2)
rt10=math.sqrt(10)
gradA=(1/rt2,1/rt2)
gradB=(-3/rt10,1/rt10)
gradC=(0.0,-1.0)
normalBC=(-1/rt2,-1/rt2)
normalCA=(3/rt10,-1/rt10)
normalAB=(0.0,1.0)
for vertex_gradient,side_gradient in zip(
        (gradA,gradB,gradC),(normalBC,normalCA,normalAB)):
    assert all(abs(vertex_gradient[i]+side_gradient[i])<1e-14
               for i in (0,1))
def h248(x,y):
    return (math.hypot(x,y)+math.hypot(x-4,y)+
            math.hypot(x-1,y-3)+(4-x-y)/rt2+
            (3*x-y)/rt10+y)
for x,y in ((1.2,1.0),(1.0,1.2),(0.8,0.8),
            (1.3,0.9),(1.5,1.3)):
    assert h248(x,y)>h248(1,1)
# Euclidean norm is not Frechet differentiable at vertex A:
# its directional derivatives in v=(1,0), w=(1,3)
# violate the linearity identity D(v+w)=D(v)+D(w).
assert math.hypot(2,3)<math.hypot(1,0)+math.hypot(1,3)

def simpson(fn,left,right,N=4000):
    assert N%2==0
    h=(right-left)/N
    return (fn(left)+fn(right)+
        4*sum(fn(left+i*h) for i in range(1,N,2))+
        2*sum(fn(left+i*h) for i in range(2,N,2)))*h/3

# 232: polynomial extremizer attains sharp constant 1/144.
int_x=Q(1,6)
int_xy=int_x*int_x
fourth_derivative=Q(4)
assert int_xy==Q(1,36) and int_xy/fourth_derivative==Q(1,144)

# 234: the positive upper cone z=sqrt(x²+y²) intersects the top sphere.
rmax=3/math.sqrt(2)
volume=2*math.pi*simpson(lambda r:r*(math.sqrt(max(0,9-r*r))-r),0,rmax)
expected=9*math.pi*(2-math.sqrt(2))
assert abs(volume-expected)<2e-10,(volume,expected)
assert abs(volume/(36*math.pi)-(2-math.sqrt(2))/4)<2e-12

# 243: exactly compute cross-section volume; no Oy-axis invariance.
r,z1,z2=Q(2),Q(2),Q(5)
V=math.pi*float((r**4/Q(4))*(z2-z1)/(z1*z2))
xG=float((r*r/Q(4))*(z1+z2)/(z1*z2))
zG=float(z1*z2/(z2-z1))*math.log(float(z2/z1))
area=lambda z:math.pi*float(r**4)/(4*z*z)
V_independent=simpson(area,float(z1),float(z2))
X_independent=simpson(lambda z:area(z)*float(r*r)/(2*z),
                       float(z1),float(z2))/V_independent
Z_independent=simpson(lambda z:z*area(z),
                       float(z1),float(z2))/V_independent
assert abs(V_independent-V)<1e-11
assert abs(X_independent-xG)<1e-10
assert abs(Z_independent-zG)<1e-10
# Tapa243: an ACTUAL witness lies in the solid, but its
# image under a 180-degree rotation around Oy fails the defining
# inequalities. A mere comparison -z1<z1 would be vacuous.
inside=lambda x,y,z: z1<=z<=z2 and z*(x*x+y*y)<=r*r*x
witness=(r*r/(2*z1),Q(0),z1)
assert inside(*witness)
rotated=(-witness[0],witness[1],-witness[2])
assert not inside(*rotated)
# Reflection in xOz really preserves the entire defining predicate.
for x,y,z in ((witness[0],Q(0),z1),
              (witness[0],r*r/(4*z1),z1),
              (Q(0),Q(0),z2)):
    assert inside(x,y,z)==inside(x,-y,z)

# 242: independently integrate all four parametrized arc lengths.
lengths=(math.pi/2, math.sqrt(2),1.5,
         1+math.sqrt(2)/2*math.log(1+math.sqrt(2)))
for alpha,expected_length in enumerate(lengths,start=1):
    speed=lambda t:alpha*math.sqrt(
        (math.cos(t)**(alpha-1)*math.sin(t))**2+
        (math.sin(t)**(alpha-1)*math.cos(t))**2)
    actual=simpson(speed,0,math.pi/2,N=8000)
    assert abs(actual-expected_length)<1e-7,(alpha,actual,expected_length)
assert abs(lengths[0]-0.78)>0.7 and abs(lengths[3]-1.88)>0.2

# 251: independent Fourier orthogonality for sine-positive function.
for p in range(1,5):
    actual=simpson(lambda x:math.sin(x)*math.cos(2*p*x),
                   0,math.pi,N=8000)/math.pi
    expected_coeff=2/(math.pi*(1-4*p*p))
    assert abs(actual-expected_coeff)<5e-10

# 254: odd weighted Fourier series; a numeric witness, not an infinite proof.
series=sum((-1)**((p+1)//2)/(2*p+1)**2 for p in range(100000))
assert abs(series-math.sqrt(2)*math.pi**2/16)<1e-10

# 256: independent finite geometric partial sum checks, including x=0.
for x in (0.,.1,.5,1.,2.):
    for N in (0,1,3,12):
        finite=sum(x*x/(1+x*x)**n for n in range(N+1))
        formula=1+x*x-(1+x*x)**(-N)
        assert abs(finite-formula)<1e-12

# 258: author's C1 parameter family is broader than the requested C2 class.
# g(t)=|t-1|^1.5 is C1 but its second symmetric quotient diverges.
for h in (.1,.01,.0001):
    second=(abs(h)**1.5+abs(-h)**1.5)/(h*h)
    assert abs(second-2/math.sqrt(h))<1e-7
assert 2/math.sqrt(.0001)>2/math.sqrt(.01)

print("PASS Tapas232 234 242 243 248 251 254 256 258: focused source/math QA")
print("No claim of all-problem proof or full-book CI/PDF acceptance.")
