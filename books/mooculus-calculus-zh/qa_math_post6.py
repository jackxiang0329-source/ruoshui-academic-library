#!/usr/bin/env python3
"""Post-six-round special audit: domain, related rates and optimization.

Independent checks here cover selected high-risk items. Passing does not
certify every intermediate step of all 612 answers.
"""
from pathlib import Path
import sympy as s

root = Path(__file__).resolve().parent
chapters = root / "chapters"
ch7 = (chapters / "ch07_trig_inverse.tex").read_text(encoding="utf-8")
ch8 = (chapters / "ch08_applications_diff.tex").read_text(encoding="utf-8")
ch9 = (chapters / "ch09_optimization.tex").read_text(encoding="utf-8")
a68 = (chapters / "answers_6_8_zh.tex").read_text(encoding="utf-8")
a911 = (chapters / "answers_9_11_zh.tex").read_text(encoding="utf-8")

# Anchor computations to the relevant published problems and answers.
for marker in (
    "求 $\\arcsin(x^2)$ 的导数", "求 $\\arccos(e^x)$ 的导数"
):
    assert marker in ch7, ("missing problem", marker)
for marker in (
    "灯光每分钟旋转 10 周", "以每小时 150 英里飞行",
    "以每小时 200 千米飞行", "夹角为 $120^\\circ$",
    "两车都以恒定速度驶向 $P$", "八秒前 A 车从 $P$",
    "还以每小时 10 千米的速度爬升", "影子移动速度"
):
    assert marker in ch8, ("missing related-rate problem", marker)
assert "总表面积" in ch9 and "两个异号电荷" in ch9
assert r"北偏西 $30^\circ$" in ch8, "bearing must agree with explicit 120-degree angle"
assert r"汽车 A 位于 $P$ 西北 10 千米处" not in ch8, "ambiguous 135-degree northwest bearing"
for marker in (
    r"\dfrac{380}{\sqrt3}-150", r"\dfrac{500}{\sqrt3}-200",
    r"\dfrac{136\sqrt{475}}{19}", r"-\dfrac{4000}{49}"
):
    assert marker in a68, ("answer drift", marker)
for marker in (r"\frac{1033+33\sqrt{17}}{4096}", r"\sqrt[3]a"):
    assert marker in a911, ("answer drift", marker)

x = s.symbols("x", real=True)
pi = s.pi
n = 0
def same(name, computed, expected):
    global n
    assert s.simplify(s.trigsimp(computed - expected)) == 0, (name, computed, expected)
    n += 1

# Endpoint claims in the sine-derivative answer group: one-sided derivatives.
same("7.1 #1 right derivative at zero",
     s.limit(s.sin(s.sqrt(x))**2 / x, x, 0, dir="+"), 1)
same("7.1 #2 right derivative at zero",
     s.limit(s.sqrt(x)*s.sin(x) / x, x, 0, dir="+"), 0)
same("7.2 arcsin(x^2), interior derivative",
     s.diff(s.asin(x**2), x), 2*x/s.sqrt(1-x**4))
assert s.limit(s.diff(s.acos(s.exp(x)), x), x, 0, dir="-") == -s.oo
n += 1

# 8.3: derive each rate from the model, not from copying its answer.
same("lighthouse illuminated point", 2*s.sec(pi/4)**2 * (20*pi), 80*pi)
same("helicopter #13, ground car speed", 190/s.sqrt(1-s.Rational(1,4))-150,
     380/s.sqrt(3)-150)
same("helicopter #14, ground car speed", 250*2/s.sqrt(4-1)-200,
     500/s.sqrt(3)-200)
same("120-degree roads", (10*80+15*100-s.cos(2*pi/3)*(80*15+10*100))/s.sqrt(475),
     136*s.sqrt(475)/19)
# A true north-west heading makes 135 degrees from east, changing the result.
northwest_rate = (10*80+15*100-s.cos(3*pi/4)*(80*15+10*100)) / s.sqrt(325-300*s.cos(3*pi/4))
assert abs(float(northwest_rate - 136*s.sqrt(475)/19)) > 5, "bearings accidentally equivalent"
n += 1
same("two cars approaching crossing", (300*(-30)+400*(-40))/500, -50)
same("eight-second northbound car and two-second eastbound car",
     (160*40+120*60)/200, 68)
same("car and level-flight airplane",
     (10*80+15*200)/s.sqrt(10**2+15**2+2**2), 3800/s.sqrt(329))
same("car and climbing airplane",
     (10*80+15*200+2*10)/s.sqrt(329), 3820/s.sqrt(329))
# Shadow of an object 10 m from a 20 m lamp: 200/(20-h(t)).
t=s.symbols("t",positive=True)
height=20-s.Rational(49,10)*t*t
shadow=200/(20-height)
same("falling object's shadow signed speed at t=1",
     s.diff(shadow,t).subs(t,1), -s.Rational(4000,49))

# 9.2: surface-area maximum of a cone inscribed in a unit sphere.
h=s.symbols("h",real=True,positive=True)
area=pi*(s.sqrt((2*h-h*h)*2*h)+(2*h-h*h))
optimum=(23-s.sqrt(17))/16
stationary=s.solve(s.diff(area,h),h)
assert stationary == [optimum], ("wrong cone surface-area optimum",stationary)
assert 0<float(optimum)<2 and float(s.diff(area,h,2).subs(h,optimum))<0
n+=1
same("cone volume fraction at area maximum",
     optimum**2*(2-optimum)/4,(1033+33*s.sqrt(17))/4096)
# Force minimum for opposite charges a=8, b=27, spacing c=5:
# minimizing 8/x^2+27/(5-x)^2 gives x=2, interior strict minimum.
force=8/x**2+27/(5-x)**2
same("electric-force optimum",s.diff(force,x).subs(x,2),0)
assert s.diff(force,x,2).subs(x,2)>0
n+=1

# No false claim of full formal verification: this file tests only the above.
print("POST6 MATH PASS:",n,"independent symbolic/model assertions")
