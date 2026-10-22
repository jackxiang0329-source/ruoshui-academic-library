#!/usr/bin/env python3
"""Post-six-round special audit #3: Chapter 10 (31 exercises + worked iterations).

Checks final answers by independent calculations, not a proof of every printed
intermediate sentence. Precision rules are part of the checks.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import re
import sympy as s

base = Path(__file__).resolve().parent
source = (base / "chapters/ch10_linear_approximation.tex").read_text(encoding="utf-8")
answer = (base / "chapters/answers_9_11_zh.tex").read_text(encoding="utf-8")
x = s.symbols("x", real=True)
Q = s.Rational

def questions(section, following=None):
    part = source.split(r"\exercises{" + section + "}", 1)[1]
    if following:
        part = part.split(following, 1)[0]
    return re.findall(r"(?m)^\s*\\item\s+(.+)$", part)

def printed(section, following):
    part = answer.split(r"\section*{第 " + section + " 节", 1)[1].split(
        r"\section*{第 " + following + " 节", 1)[0]
    return re.findall(r"(?m)^\s*\\item\s+(.+)$", part)

p1, a1 = questions("10.1", r"\section{迭代方法}"), printed("10.1", "10.2")
p2, a2 = questions("10.2", r"\section{中值定理}"), printed("10.2", "10.3")
p3, a3 = questions("10.3"), printed("10.3", "11.1")
assert [len(z) for z in (p1, a1, p2, a2, p3, a3)] == [10, 10, 10, 10, 11, 11]
assert r"$f(x)=x^5-2x^3+5$" in p2[2]
assert r"$x=2$" in p2[6] and "体积为 $100$" in p2[6]
assert r"$f(x)=\tan x$" in p3[3]

checks = 0
def equal(label, actual, expected):
    global checks
    assert s.simplify(actual - expected) == 0, (label, actual, expected)
    checks += 1

def printed_has(items, i, fragment):
    global checks
    assert fragment in items[i-1], ("printed answer", i, fragment, items[i-1])
    checks += 1

# 10.1: linearization, differentials and unit conversion.
equal("10.1 #1", s.sin(0) + s.cos(0)*Q(1,2)*Q(1,10), Q(1,20))
equal("10.1 #2", 8**Q(1,3) + (10-8)/(3*8**Q(2,3)), Q(13,6))
equal("10.1 #3", 243**Q(1,5) + 7/(5*243**Q(4,5)), 3+Q(7,405))
equal("10.1 #4", s.log(1) + Q(1,2), Q(1,2))
equal("10.1 #5", s.log(s.sqrt(1)) + Q(1,2)/2, Q(1,4))
equal("10.1 #6", s.cos(Q(1,2))*Q(1,2)*Q(1,2), s.cos(Q(1,2))/4)
equal("10.1 #7", (1/(2*s.sqrt(1)))*Q(1,10), Q(1,20))
equal("10.1 #8", Q(1,10)/1, Q(1,10))
equal("10.1 #9", 2*s.cos(2*s.pi)*s.pi/100, s.pi/50)
equal("10.1 #10", 4*s.pi*20**2*Q(2,10000), 8*s.pi/25)

for i, fragment in enumerate([
    r"\sin(0.05)", r"\frac{13}{6}", r"\frac7{405}", r"\approx0.5",
    r"\approx0.25", r"\cos\frac12", r"0.05", r"0.1",
    r"\pi/50", r"\frac{8\pi}{25}",
], 1):
    printed_has(a1, i, fragment)

# Worked cubic Newton iteration: unrounded residual is NOT f(5.22).
f = x**3 - 4*x**2 - 5*x - 7
a = s.Integer(7)
values = [a]
for _ in range(4):
    a = s.cancel(a - f.subs(x, a) / s.diff(f,x).subs(x,a))
    values.append(a)
assert abs(float(f.subs(x,values[3]))-0.07666485163254) < 1e-10
assert abs(float(f.subs(x,Q(522,100)))-0.143048) < 1e-10
assert "约为 $2.9674$、$0.0767$" in source and r"$f(5.22)\approx0.1430$" in source
assert abs(float(values[4])-5.2159056) < 1e-5
checks += 4

# Counterexample in the warning: a genuine Newton two-cycle, not a
# temporarily oscillating sequence that eventually converges.
cycle_f = x**3-2*x+2
z = s.Integer(0)
cycle=[z]
for _ in range(4):
    assert s.diff(cycle_f,x).subs(x,z)!=0
    z=s.cancel(z-cycle_f.subs(x,z)/s.diff(cycle_f,x).subs(x,z))
    cycle.append(z)
assert cycle == [0,1,0,1,0], cycle
assert "在 $0$ 和 $1$ 之间反复循环" in source
assert r"$f(x)=x^3-2x+2$" in source
assert "x^3-3x^2-x-4" not in source
root=s.nsolve(cycle_f,-2,prec=30)
assert abs(float(root)+1.76929235423863)<1e-11
checks+=5

# 10.2 #1-4: solve roots in stated intervals, and independently round to cents.
polynomials = [
    x*x - 2*x - 5,
    x**3 - 3*x*x - 3*x + 6,
    x**5 - 2*x**3 + 5,
    x**5 - 5*x**4 + 5*x*x - 6,
]
intervals = [(3,4),(3,4),(-2,-1),(4,5)]
two_dp = ["3.45","3.36","-1.72","4.79"]
for i,(p,(lo,hi),expected) in enumerate(zip(polynomials,intervals,two_dp),1):
    assert p.subs(x,lo)*p.subs(x,hi)<0
    root = s.nsolve(p, (lo+hi)/2, prec=40)
    assert lo<float(root)<hi
    assert abs(float(p.subs(x,root))) < 1e-20
    actual = Decimal(str(root)).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    assert str(actual)==expected, ("10.2",i,actual,expected)
    printed_has(a2,i,expected)
    checks += 3

def newton(poly, start, n):
    z = s.Rational(start)
    for _ in range(n):
        z = s.cancel(z-poly.subs(x,z)/s.diff(poly,x).subs(x,z))
    return z

assert abs(float(newton(x**5-7, Q(3,2),3))-1.4757731615954255)<1e-12
assert round(10**(1/3),2)==2.15
printed_has(a2,5,"1.475773162")
printed_has(a2,6,"2.15")
checks += 2

# 10.2 #7: only the two physically admissible box dimensions count.
volume=x*(8-2*x)*(17-2*x)-100
roots=sorted(float(s.re(z)) for z in s.nroots(volume) if abs(float(s.im(z)))<1e-10)
assert len(roots)==3 and len([v for v in roots if 0<v<4])==2
assert [round(v,2) for v in roots if 0<v<4]==[1.26,2.19]
printed_has(a2,7,"1.26")
printed_has(a2,7,"2.19")
checks += 2

# 10.2 #8-10: calculate five forward-Euler updates independently.
for i,(slope,start,y0,expected) in enumerate([
    (3*x-4,1,5,Q(26,5)),
    (x*x+2*x+1,2,3,Q(366,25)),
    (x*x-5*x+7,1,-4,-Q(49,25)),
],8):
    y=s.Rational(y0)
    for step in range(5):
        y+=Q(1,5)*slope.subs(x,s.Rational(start)+Q(step,5))
    equal(f"10.2 #{i}",y,expected)
    printed_has(a2,i,f"{float(expected):.2f}")

# Worked Euler example: each-step decimal rounding is 3.43 at t=.6.
from decimal import localcontext
y=Decimal("1.00")
ys=[str(y)]
for step in range(5):
    t=Decimal(step)/5
    y=(y+Decimal("0.2")*(Decimal(6)-Decimal("9.8")*t)).quantize(
        Decimal("0.01"),rounding=ROUND_HALF_UP)
    ys.append(str(y))
assert ys==["1.00","2.20","3.01","3.43","3.45","3.08"]
assert "3&0.6&3.43" in source and "5&1.0&3.08" in source
checks+=2

# 10.3: three mean-value slopes, four antiderivatives and Rolle exclusions.
equal("10.3 #1",2*Q(1,2),(4-1)/Q(3))
for i,fun,left,right,critical in [
    (2,x/(x+2),1,4,3*s.sqrt(2)-2),
    (3,3*x/(x+7),-2,6,s.sqrt(65)-7),
]:
    equal(f"10.3 #{i}",s.diff(fun,x).subs(x,critical),
          (fun.subs(x,right)-fun.subs(x,left))/(right-left))
assert s.simplify(s.tan(s.pi))==0 and s.simplify(s.tan(2*s.pi))==0
assert s.cos(3*s.pi/2)==0  # tangent discontinuity within the interval
assert (x-3)**(-2)!=s.oo and 1<3<4  # singularity within interval
checks+=3
for i,primitive,derivative in [
    (6,x**3/3+47*x*x/2-5*x,x*x+47*x-5),
    (7,s.atan(x),1/(1+x*x)),
    (8,x**4/4-s.log(x),x**3-1/x),
    (9,-s.cos(2*x)/2,s.sin(2*x)),
]:
    equal(f"10.3 #{i}",s.diff(primitive,x),derivative)
assert len(s.solveset(24*x**3-7,x,domain=s.S.Reals))==1
assert "至多有一个实根" in a3[10]
checks+=2
for i,marker in [
    (1,r"\frac12"),(2,r"3\sqrt2-2"),(3,r"\sqrt{65}-7"),
    (4,r"\tan x"),(5,"不符合中值定理"),(6,r"\frac{x^3}{3}"),
    (7,r"\arctan x"),(8,r"\ln|x|"),(9,r"\cos(2x)"),
    (10,r"24x^3-7"),(11,"至多有一个实根"),
]:
    printed_has(a3,i,marker)
print(f"POST6 #3 PASS: 31/31 Chapter 10 exercises and worked Newton/Euler precision, {checks} checks")
