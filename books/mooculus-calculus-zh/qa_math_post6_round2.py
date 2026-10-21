#!/usr/bin/env python3
"""Post-six-round special QA #2: independently recalculate all 49 §8.1 limits.

This checks the results of the numbered problems, including one-sided limits.
It does not prove all intermediate derivations of the full book.
"""
from pathlib import Path
import re
import sympy as s

root = Path(__file__).resolve().parent
chapter = (root / "chapters/ch08_applications_diff.tex").read_text(encoding="utf-8")
answer = (root / "chapters/answers_6_8_zh.tex").read_text(encoding="utf-8")
section = chapter.split(r"\exercises{8.1}", 1)[1].split(r"\section{作为变化率的导数}", 1)[0]
answer_section = answer.split(r"\section*{第 8.1 节", 1)[1].split(r"\section*{第 8.2 节", 1)[0]
problems = re.findall(r"(?m)^\s*\\item\s+(.+)$", section)
answers = re.findall(r"(?m)^\s*\\item\s+(.+)$", answer_section)
assert len(problems) == len(answers) == 49, (len(problems), len(answers))

x = s.symbols("x", real=True)
o = s.oo
Q = s.Rational
z = s.sqrt
E = s.exp
L = s.log
# For each problem: number, expression, limit point, exact result and direction.
# The expression is independently transcribed from that numbered Chinese problem.
cases = [
 (1,(s.cos(x)-1)/s.sin(x),0,0),
 (2,E(x)/x**3,o,o),
 (3,z(x*x+x)-z(x*x-x),o,1),
 (4,L(x)/x,o,0),
 (5,L(x)/z(x),o,0),
 (6,(E(x)+E(-x))/(E(x)-E(-x)),o,1),
 (7,(z(9+x)-3)/x,0,Q(1,6)),
 (8,(1/x-1)/(x*x-2*x+1),1,-o,"+"),
 (9,(2-z(x+2))/(4-x*x),2,Q(1,16)),
 (10,(x+5-2/x-1/x**3)/(3*x+12-1/x**2),o,Q(1,3)),
 (11,(z(x+1)+z(x-1))/x,o,0),
 (12,(z(x)-1)/(x**Q(1,3)-1),1,Q(3,2)),
 (13,((1-x)**Q(1,4)-1)/x,0,-Q(1,4)),
 (14,(x+1/x)*((4-x)**Q(3,2)-8),0,-3),
 (15,(1/x+1/z(x))*(z(x+1)-1),0,Q(1,2),"+"),
 (16,x*x/(z(2*x+1)-1),0,0),
 (17,(x-1)**3/(1/x-x*x+3/x-3),1,0),
 (18,(2+1/x)/(3-2/x),0,-Q(1,2)),
 (19,(1+5/z(x))/(2+1/z(x)),0,5,"+"),
 (20,(3+x**Q(-1,2)+1/x)/(2+4*x**Q(-1,2)),0,o,"+"),
 (21,(x+x**Q(1,2)+x**Q(1,3))/(x**Q(2,3)+x**Q(1,4)),o,o),
 (22,(1-z(x/(x+1)))/(2-z((4*x+1)/(x+2))),o,Q(2,7)),
 (23,(1-x/(x-1))/(1-z(x/(x-1))),o,2),
 (24,(x+1/x)/(1+z(1-x)),-o,-o),
 (25,s.cos(x)/(s.pi/2-x),s.pi/2,1),
 (26,(E(x)-1)/x,0,1),
 (27,x*x/(E(x)-x-1),0,2),
 (28,L(x)/(x-1),1,1),
 (29,L(x*x+1)/x,0,0),
 (30,x*L(x)/(x*x-1),1,Q(1,2)),
 (31,s.sin(2*x)/L(1+x),0,2),
 (32,(x**Q(1,4)-1)/x,1,0),
 (33,z(x)/(x-1),1,o,"+"),
 (34,(z(x)-1)/(x-1),1,Q(1,2)),
 (35,(1/x+1/z(x))/(x+1/z(x)),o,0),
 (36,(x+1/x**2)/(2*x+1/x**2),o,Q(1,2)),
 (37,(5+1/x)/(1+2/x),o,5),
 (38,4*x/z(2*x*x+1),o,2*z(2)),
 (39,(3*x*x+x+2)/(x-4),0,-Q(1,2)),
 (40,(z(1+x)-1)/(z(4+x)-2),0,2),
 (41,(z(1+x)-1)/(z(2+x)-2),0,0),
 (42,(z(1+x)+1)/(z(1+x)-1),0,o,"+"),
 (43,(z(1+x*x)-1)/(z(1+x)-1),0,0),
 (44,(x+5)*(1/(2*x)+1/(x+2)),o,Q(3,2)),
 (45,(x+5)*(1/(2*x)+1/(x+2)),0,o,"+"),
 (46,(x+5)*(1/(2*x)+1/(x+2)),1,5),
 (47,(x**3-6*x-2)/(x**3+4),2,-Q(1,2)),
 (48,(x**3-6*x-2)/(x**3-4*x),2,None),
 (49,(x**3+4*x+8)/(2*x**3-2),1,o,"+"),
]
assert [item[0] for item in cases] == list(range(1,50))
# Preserve the connection to printed answers, without treating TeX as a CAS.
expected_answers = [
 r"$0$",r"$+\infty$",r"$1$",r"$0$",r"$0$",r"$1$",
 r"$\dfrac16$",r"$-\infty$",r"$\dfrac1{16}$",r"$\dfrac13$",
 r"$0$",r"$\dfrac32$",r"$-\dfrac14$",r"$-3$",r"$\dfrac12$",
 r"$0$",r"$0$",r"$-\dfrac12$",r"$5$",r"$+\infty$",
 r"$+\infty$",r"$\dfrac27$",r"$2$",r"$-\infty$",
 r"$1$",r"$1$",r"$2$",r"$1$",r"$0$",r"$\dfrac12$",
 r"$2$",r"$0$",r"$+\infty$",r"$\dfrac12$",r"$0$",
 r"$\dfrac12$",r"$5$",r"$2\sqrt2$",r"$-\dfrac12$",
 r"$2$",r"$0$",r"$+\infty$",r"$0$",r"$\dfrac32$",
 r"$+\infty$",r"$5$",r"$-\dfrac12$",None,r"$+\infty$"
]
assert len(expected_answers)==49
for k,(number,expr,where,expected,*directions) in enumerate(cases):
    if number == 48:
        # Numerator stays negative; denominator changes sign at x=2.
        assert s.limit(expr,x,2,dir="-")==o
        assert s.limit(expr,x,2,dir="+")==-o
        assert "双侧极限不存在" in answers[k], (number,answers[k])
    else:
        got = s.limit(expr,x,where,dir=directions[0] if directions else "+")
        assert got == expected or s.simplify(got-expected)==0, (number,got,expected)
        assert answers[k].strip().startswith(expected_answers[k]), \
            (number,"source/answer mismatch",answers[k],expected_answers[k])
# Readable and relatively unique safeguards against shifted numbering.
assert r"\frac{\sqrt{y+1}+\sqrt{y-1}}{y}" in problems[10]
assert r"\frac{2+1/x}{3-2/x}" in problems[17]
assert r"\frac{x^3-6x-2}{x^3-4x}" in problems[47]
assert r"\frac{x^3+4x+8}{2x^3-2}" in problems[48]
print("POST6 #2 PASS: 49/49 numbered limits; 50 sided computations; answers aligned")
