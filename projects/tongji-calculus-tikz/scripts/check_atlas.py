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
]

main = (ROOT / "main.tex").read_text(encoding="utf-8")
files = sorted((ROOT / "figures").glob("*.tex"))
assert len(files) == len(FIGURES), f"expected {len(FIGURES)} files, found {len(files)}"
assert [p.stem for p in files] == FIGURES, "figure filenames/sequence mismatch"
assert main.count(r"\AtlasFigure{") == len(FIGURES), "figure references mismatch"
for figure in FIGURES:
    tex = (ROOT / "figures" / (figure + ".tex")).read_text(encoding="utf-8")
    assert main.count(r"\AtlasFigure{" + figure + "}") == 1, figure
    assert tex.count(r"\begin{tikzpicture}") == 1, figure
    assert tex.count(r"\end{tikzpicture}") == 1, figure
    assert r"\includegraphics" not in tex, figure
    assert tex.count("{") == tex.count("}"), "unbalanced braces: " + figure
    assert tex.count(r"\begin{scope}") == tex.count(r"\end{scope}"), figure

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

print(f"PASS: {len(FIGURES)} TikZ sources/references and numerical invariants. Visual and PDF QA still required.")
