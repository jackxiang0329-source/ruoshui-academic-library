#!/usr/bin/env python3
"""Remaining 5/6: every Ch15 volume and arc-length exercise; 4 axis subcases."""
from pathlib import Path
import re, math
import sympy as s
import mpmath as mp
root=Path(__file__).resolve().parent
src=(root/"chapters/ch15_applications.tex").read_text(encoding="utf-8")
ans=(root/"chapters/answers_00_15.tex").read_text(encoding="utf-8")
def items(t):return [v.strip() for v in re.findall(r"\\item\s+([\s\S]*?)(?=\\item\b|\\end\{enumerate\})",t)]
q1=items(src.split(r"\exercises{15.1}")[1].split(r"\section{弧长}")[0])
q2=items(src.split(r"\exercises{15.2}")[1])
a1=items(ans.split(r"\section*{第 15.1 节}")[1].split(r"\section*{第 15.2 节}")[0])
a2=items(ans.split(r"\section*{第 15.2 节}")[1])
assert [len(z) for z in (q1,a1,q2,a2)]==[9,9,7,7]
x=s.symbols("x",real=True);a,r,h,z=s.symbols("a r h z",positive=True)
pi=s.pi;Q=s.Rational
def eq(tag,expr,expected):
    delta=s.simplify(s.trigsimp(expr-expected))
    assert delta==0 or abs(complex(s.N(delta,17)))<1e-10,(tag,expr,expected)
# 15.1 nine problems, including all four different rotation axes in #4.
volumes=[
 ("#1 cone",pi*s.integrate((2-x)**2,(x,0,2)),8*pi/3),
 ("#2 parabola",pi*s.integrate((x-x*x)**2,(x,0,1)),pi/30),
 ("#3 capped rotation",pi*s.integrate(1-s.sin(x),(x,0,pi/2)),pi*(pi/2-1)),
 ("#4a x-axis",pi*s.integrate((64/x**3)**2-1,(x,2,4)),114*pi/5),
 ("#4b y=1",pi*s.integrate((64/x**3-1)**2,(x,2,4)),74*pi/5),
 ("#4c y-axis",2*pi*s.integrate(x*(64/x**3-1),(x,2,4)),20*pi),
 ("#4d x=2",2*pi*s.integrate((x-2)*(64/x**3-1),(x,2,4)),4*pi),
 ("#5 x-axis",pi*s.integrate(4*(1-x*x/9),(x,-3,3)),16*pi),
 ("#5 y-axis",pi*s.integrate(9*(1-x*x/4),(x,-2,2)),24*pi),
 ("#6 sphere",pi*s.integrate(r*r-x*x,(x,-r,r)),4*pi*r**3/3),
 ("#7 hemisphere",pi*s.integrate(2*r*z-z*z,(z,0,h)),pi*h*h*(3*r-h)/3),
 ("#8 tetrahedron",s.sqrt(3)*s.integrate(s.Rational(1,4)*a*a*(1-z/h)**2,(z,0,h)),s.sqrt(3)*a*a*h/12),
 ("#9 square sections",s.integrate((2*s.cos(x))**2,(x,-pi/2,pi/2)),2*pi),
]
for tag,value,expected in volumes:eq("15.1 "+tag,value,expected)
anchors=[r"\frac{8\pi}{3}",r"\frac\pi{30}",r"\pi(\frac\pi2-1)",
         r"\frac{114\pi}{5}",r"16\pi",r"\frac43\pi r^3",
         r"\frac13\pi h^2(3r-h)",r"\frac{\sqrt3}{12}s^2h",r"2\pi"]
for i,v in enumerate(anchors): assert v in a1[i],(i+1,v,a1[i])
for v in (r"\frac{74\pi}{5}",r"20\pi",r"4\pi"):assert v in a1[3]
# 15.2 arc lengths 1-4 independently integrate the length integrands.
eq("15.2 #1",s.integrate(s.sqrt(1+Q(9,4)*x),(x,0,2)),(22*s.sqrt(22)-8)/27)
eq("15.2 #2",s.integrate(x/4+1/x,(x,1,2)),s.log(2)+Q(3,8))
eq("15.2 #3",s.integrate(1+x*x,(x,0,a)),a+a**3/3)
eq("15.2 #4",s.integrate(1/s.sin(x),(x,pi/4,pi/3)),
    s.log((s.sqrt(2)+1)/s.sqrt(3)))
# 15.2 #5-6 are explicitly numeric-only, independently quadrature.
mp.mp.dps=35
q5=mp.quad(lambda t:mp.sqrt(1+mp.cos(t)**2),[0,mp.pi])
q6=mp.quad(lambda t:mp.sqrt(1+mp.exp(-2*t)*(1-t)**2),[2,3])
assert abs(float(q5)-3.8201977890277)<1e-11
assert abs(float(q6)-1.0073911264898)<1e-11
assert r"\approx3.82" in a2[4] and r"\approx1.01" in a2[5]
# §15.2 #7 difficult exact arc length: differentiate an explicit primitive.
primitive=s.sqrt(1+s.exp(2*x))+Q(1,2)*s.log(
    (s.sqrt(1+s.exp(2*x))-1)/(s.sqrt(1+s.exp(2*x))+1))
eq("15.2 #7 integrand",s.diff(primitive,x),s.sqrt(1+s.exp(2*x)))
value=primitive.subs(x,1)-primitive.subs(x,0)
printed=s.sqrt(1+s.E**2)-s.sqrt(2)+Q(1,2)*s.log(
    (s.sqrt(1+s.E**2)-1)/(s.sqrt(1+s.E**2)+1))+Q(1,2)*s.log(3+2*s.sqrt(2))
eq("15.2 #7 endpoints",value,printed)
assert r"\sqrt{1+e^2}-\sqrt2" in a2[6]
# Source treats the hemisphere endpoints as an improper arc-length integral.
assert r"\varepsilon\to0^+" in src and "反常积分" in src
assert r"0\le h\le r" in q1[6] and r"a\ge0" in q2[2]
print("REMAINING 5/6 PASS: 9 volumes (13 geometry integrals), all 7 arc lengths, numeric quadratures and domain qualifiers")
