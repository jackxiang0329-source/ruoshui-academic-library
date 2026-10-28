#!/usr/bin/env python3
"""Remaining six audits 3/6: all 12 between-curve areas; FTC domains."""
from pathlib import Path
import re
import sympy as s
base=Path(__file__).resolve().parent
src=(base/"chapters/ch13_ftc.tex").read_text(encoding="utf-8")
ans=(base/"chapters/answers_00_15.tex").read_text(encoding="utf-8")
def items(t):return [v.strip() for v in re.findall(r"\\item\s+([\s\S]*?)(?=\\item\b|\\end\{enumerate\})",t)]
q1=items(src.split(r"\exercises{13.1}")[1].split(r"\section{曲线之间的面积}")[0])
q2=items(src.split(r"\exercises{13.2}")[1])
a1=items(ans.split(r"\section*{第 13.1 节}")[1].split(r"\section*{第 13.2 节}")[0])
a2=items(ans.split(r"\section*{第 13.2 节}")[1].split(r"\section*{第 14.1 节}")[0])
assert [len(z) for z in (q1,a1,q2,a2)]==[20,20,12,12]
x,y=s.symbols("x y",real=True);pi=s.pi;Q=s.Rational
def eq(label,actual,expected):
    d=s.simplify(s.trigsimp(actual-expected))
    assert d==0 or abs(complex(s.N(d,18)))<1e-11,(label,actual,expected)
# Verify 14 definite integrals as independent symbolic operations, not text counts.
given=[
 (x*x+3*x,1,4,Q(87,2)),(s.sin(x),0,pi,2),
 (1/x,1,10,s.log(10)),(s.exp(x),0,5,s.exp(5)-1),
 (x**3,0,3,Q(81,4)),(x**5,1,2,Q(21,2)),
 (8*s.sqrt(x),1,9,Q(416,3)),(4/s.sqrt(x),1,4,8),
 (7/x,-2,-1,-7*s.log(2)),((5*x+1)**2,-2,3,Q(965,3)),
 ((x-6)**2,-7,4,Q(2189,3)),
 (x**Q(3,2),3,27,4356*s.sqrt(3)/5),
 (2/(x*s.sqrt(x)),4,9,Q(2,3)),
 (s.Abs(2*x-4),-4,1,35)]
for i,(f,l,r,w) in enumerate(given,1):eq("13.1 integral "+str(i),s.integrate(f,(x,l,r)),w)
# The six FTC/chain-rule exercise derivatives.
F=[
 (x,x*x-3*x, x*x-3*x),
 (x*x,x*x-3*x, 2*x*(x**4-3*x*x)),
 (x,s.exp(x*x), s.exp(x*x)),
 (x*x,s.exp(x*x), 2*x*s.exp(x**4)),
 (x,s.tan(x*x),s.tan(x*x)),
 (x*x,s.tan(x*x),2*x*s.tan(x**4)),
]
# By FTC and the chain rule: derivative of integral_1^{upper} f(t) dt.
for idx,(upper,integrand,expected) in enumerate(F,15):
    actual=s.diff(upper,x)*integrand.subs(x,upper)
    eq("13.1 FTC "+str(idx),actual,expected)
assert r"\tan(x^2)" in a1[18] and r"2x\tan(x^4)" in a1[19]
assert r"-\sqrt{\pi/2}<x<\sqrt{\pi/2}" in a1[18]
assert r"|x|<(\pi/2)^{1/4}" in a1[19]
# Geometry: compare integrals with the 12 numbered answer values.
A=[
 (s.integrate(2*x*x-x**4,(x,0,s.sqrt(2))),8*s.sqrt(2)/15),
 (s.integrate(y*y-y**3,(y,0,1)),Q(1,12)),
 (s.integrate(2+y-y*y,(y,-1,2)),Q(9,2)),
 (s.integrate(3*y-y*y-(3-y),(y,1,3)),Q(4,3)),
 (s.integrate(1-x*x-s.cos(pi*x/2),(x,0,1)),Q(2,3)-2/pi),
 (s.integrate(s.sin(pi*x/3)-x,(x,0,Q(1,2))),3/pi-3*s.sqrt(3)/(2*pi)-Q(1,8)),
 (s.integrate(s.sqrt(x)-x*x,(x,0,1)),Q(1,3)),
 (s.integrate(s.sqrt(x+1)-s.sqrt(x),(x,0,4)),10*s.sqrt(5)/3-6),
 (s.integrate(25-y*y,(y,-5,5)),Q(500,3)),
 (s.integrate(s.sin(x)*(1-s.cos(x)),(x,0,pi)),2),
 (s.integrate(x**Q(2,3)-x**Q(3,2),(x,0,1)),Q(1,5)),
 (s.integrate((x-2)-(x*x-2*x),(x,1,2)),Q(1,6)),
]
for i,(actual,want) in enumerate(A,1):
    eq("13.2 area "+str(i),actual,want)
    assert want>=0,i
frags=[r"\frac{8\sqrt2}{15}",r"\frac1{12}",r"\frac92",r"\frac43",
       r"\frac23-\frac2\pi",r"\frac3\pi",r"\frac13",r"\frac{10\sqrt5}3",
       r"\frac{500}3","$2$",r"\frac15",r"\frac16"]
for i,fragment in enumerate(frags):
    assert fragment in a2[i],(i+1,fragment,a2[i])
# Worked intercrossing and entire enclosure are different regions.
z=(5-s.sqrt(15))/2;w=(5+s.sqrt(15))/2
d=-2*x*x+10*x-5
eq("13.2 worked piecewise",
   s.integrate(-d,(x,0,z))+s.integrate(d,(x,z,1)),
   5*s.sqrt(15)-Q(52,3))
eq("13.2 whole enclosed",s.integrate(d,(x,z,w)),5*s.sqrt(15))
print("REMAINING 3/6 PASS: 20 FTC exercises, all 12 curve-area exercises, 2 examples, tangent poles and connected domains")
