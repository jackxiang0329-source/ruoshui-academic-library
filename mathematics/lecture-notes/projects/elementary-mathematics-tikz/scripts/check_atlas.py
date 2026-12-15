#!/usr/bin/env python3
"""Verify the atlas inventory, exact examples, and selected rendered plot coordinates."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import cos, dist, gcd, isclose, lcm, log2, pi, sin, sqrt, tan
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
tex = (root / "main.tex").read_text(encoding="utf-8")
names = re.findall(r"(?m)^\\AtlasFigure\{([^{}]+)\}", tex)
assert [int(n[:3]) for n in names] == list(range(1, 101))
assert sorted(p.stem for p in (root / "figures").glob("*.tex")) == names
ledger = (root / "quality-check.md").read_text(encoding="utf-8")
assert re.findall(r"(?m)^\| (\d{3}) \|", ledger) == [f"{n:03}" for n in range(1, 101)]
assert len(re.findall(r"(?m)^\\chapter\{", tex)) == 10
assert len(re.findall(r"(?m)^\\section\{", tex)) == 20
src = {}
for i, n in enumerate(names, 1):
    code = (root / "figures" / f"{n}.tex").read_text(encoding="utf-8")
    assert code.count(r"\begin{tikzpicture}") == code.count(r"\end{tikzpicture}") == 1
    assert r"\includegraphics" not in code and tex.count("{" + n + "}") == 2
    src[i] = code

def curve(number, index, x_range, y_range, expression, width=4.48, height=1.79):
    matches = re.findall(r"plot coordinates \{(.*?)\};", src[number], re.S)
    coords = re.findall(r"\(([-\d.]+),([-\d.]+)\)", matches[index])
    assert len(coords) >= 2
    for u, v in coords:
        x = x_range[0] + float(u) / width * (x_range[1] - x_range[0])
        y = y_range[0] + float(v) / height * (y_range[1] - y_range[0])
        assert isclose(y, expression(x), rel_tol=1e-4, abs_tol=3e-4), (number, x, y)

assert (-2 + 5, -2 + 5 - 4) == (3, -1)
assert abs(3 - (-2)) == 5
assert F(1, 2) == F(2, 4) and F(1, 3) + F(1, 4) == F(7, 12)
assert F(2, 3) * F(3, 4) == F(1, 2) and F(7, 20) == F(35, 100)
assert divmod(17, 5) == (3, 2) and gcd(12, 18) == 6 and lcm(4, 6) == 12
assert isclose(1 / (sqrt(3) - 1), (sqrt(3) + 1) / 2)
for x, y in product(range(-3, 4), repeat=2):
    assert (x+y)**2 == x*x+2*x*y+y*y
    assert x*x-y*y == (x-y)*(x+y)
    assert 3*x*x+6*x == 3*x*(x+2)
    assert x*x+4*x == (x+2)**2-4
assert 2*4+3 == 11 and 3*3 == 12-3
assert F(1, 5)*10 + F(1, 2)*5 == F(3, 10)*15
assert 2+3 == 5 and 3 == 2+1
assert [x for x in range(-3, 6) if x*x-4*x+3==0] == [1, 3]
assert [x for x in (-1, 2) if sqrt(x+2)==x] == [2]
for x in (F(i, 2) for i in range(-14, 15)):
    assert (abs(x-1)<=2) == (-1<=x<=3)
    assert ((x+1)*(x-2)<=0) == (-1<=x<=2)
    if x != -2:
        assert ((x-1)/(x+2)>=0) == (x < -2 or x >= 1)
    assert (abs(x+1)>=3) == (x<=-4 or x>=2)
assert 6 + 5 * (4-2) == 16

curve(24,0,(0,4),(0,13),lambda t:3*t)
curve(24,1,(0,4),(0,13),lambda t:12-t)
curve(28,0,(0,4),(-1.25,3.25),lambda x:x*x-4*x+3)
for i,c in enumerate((-1,0,1)):
    curve(29,i,(-1.4,1.4),(-1.2,3.15),lambda x,c=c:x*x+c)
curve(38,0,(0,6),(0,9.7),lambda x:9-(x-3)**2)
curve(39,0,(0,1),(0,1.1),lambda x:x*x)
curve(46,0,(0,4),(0,5.5),lambda x:(x-2)**2+1)
curve(48,0,(0,10),(0,27),lambda x:25-(x-5)**2)
curve(50,0,(-1.5,2.5),(0,6.5),lambda x:x*x)
curve(50,1,(-1.5,2.5),(0,6.5),lambda x:x+2)
for i in (0,1):
    curve(51,i,(-4,4),(-4.4,4.4),lambda x:2/x)
curve(52,0,(0,5),(0,2.3),lambda x:sqrt(max(0,x-1)))
curve(54,1,(-1.2,4.4),(-1.2,4.4),lambda x:2**x,width=2.35,height=2.35)
curve(54,2,(-1.2,4.4),(-1.2,4.4),log2,width=2.35,height=2.35)
assert F(5,4)**2-2 == -F(7,16) and F(3,2)**2-2 == F(1,4)

a,b,c = (0,0),(2.8,0),(.7*11/8,.7*sqrt(4-(11/8)**2))
assert all(isclose(d/s, .7) for d,s in ((dist(a,c),2),(dist(b,c),3),(dist(a,b),4)))
assert 3**2+4**2==5**2
assert 3*180 == 540 and F(1,2)**2 == F(1,4)
assert isclose(cos(pi/3),.5) and isclose(sin(pi/3),sqrt(3)/2)
assert dist((1,1),(5,4)) == 5
assert 2*(-1) + 1*2 == 0 and 2*2 - 1*(-1) > 0
curve(84,0,(0,2*pi),(-1.14,1.14),sin)
curve(85,1,(0,2*pi),(-1.14,1.14),cos)
curve(86,0,(0,2*pi),(-2.23,2.23),lambda x:2*sin(2*x))
curve(87,0,(-1.82,1.82),(-3.5,3.5),tan)
assert isclose(20*tan(pi/6),20/sqrt(3))
assert isclose(3**2+4**2-2*3*4*cos(pi/3),13)
assert isclose(4*6*sin(pi/6)/2,6)
assert sum(3*n-1 for n in range(1,6))==40
assert sum(F(1,2)**n for n in range(1,5))==F(15,16)
assert len(list(product(range(2),range(3))))==6 and len(list(combinations("ABCD",2)))==6
assert F(sum(a!=b for a,b in product("HT",repeat=2)),4)==F(1,2)
assert F(sum((a==2)!=(b==2) for a,b in permutations(range(3),2)),6)==F(2,3)
assert F(sum((1,2,3,4,20)),5)==6 and F(sum(range(1,6)),5)==3
assert 12+2*4==5*4==20
print("PASS: 100 editable TikZ figures, 100 review records, exact examples, and sampled curve coordinates.")
