#!/usr/bin/env python3
"""Remaining six audits 1/6: all §11.2 numerical IVPs, Euler precision and domains."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import re
import sympy as s
root=Path(__file__).resolve().parent
ch=(root/"chapters/ch11_antiderivatives.tex").read_text(encoding="utf-8")
a=(root/"chapters/answers_9_11_zh.tex").read_text(encoding="utf-8")
assert ch.count(r"\exercises{11.1}")==1 and ch.count(r"\exercises{11.2}")==1
def items(chunk):
    return [t.strip() for t in re.findall(
        r"\\item\s+([\s\S]*?)(?=\\item\b|\\end\{enumerate\})",chunk)]
q1=items(ch.split(r"\exercises{11.1}")[1].split(r"\section{微分方程}")[0])
q2=items(ch.split(r"\exercises{11.2}")[1])
a1=items(a.split(r"\section*{第 11.1 节")[1].split(r"\section*{第 11.2 节")[0])
a2=items(a.split(r"\section*{第 11.2 节")[1].split(r"\endgroup")[0])
assert (len(q1),len(a1),len(q2),len(a2))==(34,34,10,10)
x=s.symbols("x",real=True)
Q=s.Rational
def close(actual,expected,tol=0.55):
    assert abs(float(actual)-expected)<tol,(actual,expected)
# Ten numbered ODE problems: 1-6 have independent physical/exponential models.
assert s.simplify(10-Q(98,10)*Q(5,4)+Q(9,100))==-Q(225,100)  # -2.25 m/s
assert "-2.25" in a2[0]
T=(12+s.sqrt(144+4*Q(49,10)*Q(3,2)))/Q(98,10)
close(T,2.57,0.005); assert "2.57" in a2[1]
bacteria=120*s.log(2000/250)/s.log(Q(400,250))
close(bacteria,531); assert "531" in a2[2]
doubling=72*s.log(2)/s.log(Q(500,310))
close(doubling,104.4,0.05); assert "104.4" in a2[3]
remaining=10*s.exp(s.log(Q(1,2))*Q(3445,100)/Q(689,10))
close(remaining,7.071067811865476,0.00001); assert "7.07" in a2[4]
half=13*s.log(2)/s.log(Q(5)/Q(488862,100000))
close(half,400,0.1); assert "400" in a2[5]
# Exercises 7 and 8 prescribe rounding after every step.
def euler(y,steps,delta):
    out=[y]
    for _ in range(steps):
        y=(y+delta(y)).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
        out.append(y)
    return out
a7=euler(Decimal("1.00"),5,lambda y: Decimal(".2")*(y*y-6*y+8))
assert [str(v) for v in a7]==["1.00","1.60","1.79","1.88","1.93","1.96"]
assert "1.96" in a2[6]
a8=euler(Decimal("6.00"),5,lambda y:Decimal(".2")*(y/2)*(1-y/10))
assert [str(v) for v in a8]==["6.00","6.24","6.47","6.70","6.92","7.13"]
assert "7.13" in a2[7] and "7.14" in a2[7]
# For graph-reading exercises the expected values are approximate: document scope.
assert "方向场" in q2[8] and "方向场" in q2[9]
assert "读图近似" in a2[8] and "读图近似" in a2[9]
# Independently differentiate high-risk non-connected-domain indefinite integrals.
checks=[
 (s.log(s.log(x)),1/(x*s.log(x))),
 (s.log(s.log(x*x))/2,1/(x*s.log(x*x))),
 (s.log(x**5+1)/5,x**4/(x**5+1)),
 (-s.log(3-x**3)/3,x*x/(3-x**3)),
 (s.log(s.exp(2*x)+s.exp(-2*x))/2,
  (s.exp(2*x)-s.exp(-2*x))/(s.exp(2*x)+s.exp(-2*x)))
]
for F,expr in checks:
    assert abs(float(s.N(s.diff(F,x).subs(x,Q(3,2))-expr.subs(x,Q(3,2)))))<1e-12
assert "x>0" in a1[15] and r"\ln|\ln x|" in a1[25]
assert r"\ln|\ln(x^2)|" in a1[27] and r"x\ne0,\pm1" in a1[27]
assert r"\ln|3-x^3|" in a1[24]
print("REMAINING 1/6 PASS: 34 antiderivative answers anchored; 10 ODE exercises, 5 derivative/domain checks, 2 exact rounding traces")
