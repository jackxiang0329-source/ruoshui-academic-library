#!/usr/bin/env python3
"""独立验证 JS038 有理偏差与 PD055 有限截断；验证构建证据的单一出口。"""
from fractions import Fraction as F
import contextlib
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from build_book import clean_output, write_build_result
from verify_final_review import LedgerSummary

x, h, z = s.symbols('x h z', real=True)
t, u, lam = s.symbols('t u lam', real=True)
f = x/(1+x*x)
q = (f.subs(x,x+h)-f.subs(x,x-h))/(2*h)
expr = u*(-1+6*t-t*t-(1-t)*u)/((1+t)**2*(u*u+2*(1-t)*u+(1+t)**2))
assert s.cancel(q-s.diff(f,x)-expr.subs({u:h*h,t:x*x}))==0
a,b = 3-2*s.sqrt(2),3+2*s.sqrt(2)
for c in (a,b):
    assert s.simplify(-1+6*c-c*c)==0
    assert s.simplify(expr.subs(t,c)/u**2+ (1-c)/((1+c)**2*(u*u+2*(1-c)*u+(1+c)**2)))==0
scaled=s.cancel(expr.subs({u:1/z,t:1-lam*z}))
assert s.simplify(s.limit(scaled/z,z,0)-(1-lam/4))==0
assert s.limit(scaled.subs(lam,4)/z**2,z,0)==-4
counts=0
for j in range(81):
    t0=F(j,8)
    c=-1+6*t0-t0*t0
    for u0 in [F(1,100),F(1,4),F(1),F(3),F(10),F(100),F(10**6)]:
        D=expr.subs({t:s.Rational(t0.numerator,t0.denominator),u:s.Rational(u0.numerator,u0.denominator)})
        if t0<1:
            want=(1 if u0<c/(1-t0) else -1 if u0>c/(1-t0) else 0)
        elif t0==1 or c>=0:
            want=1
        else:
            want=(-1 if u0<c/(1-t0) else 1 if u0>c/(1-t0) else 0)
        assert s.sign(D)==want,(t0,u0,D,want)
        counts+=1
for t0 in [s.Rational(1,4),s.Rational(1,2),s.Rational(3,4),6,9,100]:
    root=(-1+6*t0-t0*t0)/(1-t0)
    assert root>0 and expr.subs({t:t0,u:root})==0
# Exact truncated moments of the two triangle pieces. No infinite summation.
n,e,v=s.symbols('n e v', positive=True)
for power in range(3):
    moment=s.integrate((n+v)**power*(1+v/e),(v,-e,0))+s.integrate((n+v)**power*(1-v/e),(v,0,e))
    assert s.simplify(moment-[e,n*e,n*n*e+e**3/6][power])==0
M=F(0)
T=F(0)
for n0 in range(2,202):
    e0=F(1,n0**4)
    assert e0+F(1,(n0+1)**4)<1
    M+=n0*n0*e0+e0**3/6
    T+=F(1,n0*(n0-1))
    assert M<=4*T and T==1-F(1,n0)
# A finite piecewise-linear g with one complete peak at 2, one half peak at 4.
gparts=[(s.Rational(31,16),s.Integer(2),16*(v-2)+1),
        (s.Integer(2),s.Rational(33,16),1-16*(v-2)),
        (s.Rational(1023,256),s.Integer(4),256*(v-4)+1)]
edges=[s.Integer(1)]+sorted({a for a,b,g in gparts}|{b for a,b,g in gparts})
direct=0
for lo,hi in zip(edges,edges[1:]):
    tail=0
    for a0,b0,g in gparts:
        if b0<=lo:
            continue
        assert a0>=hi or hi==b0
        tail+=s.integrate((v-x)*g,(v,x if hi==b0 else a0,b0))
    direct+=s.integrate(tail,(x,lo,hi))
target=sum(s.integrate((v-1)**2*g/2,(v,a0,b0)) for a0,b0,g in gparts)
assert s.simplify(direct-target)==0
with TemporaryDirectory() as folder,contextlib.redirect_stdout(io.StringIO()):
    out=Path(folder)
    (out/"build-result.json.tmp").write_text("stale")
    (out/"final-review.txt").write_text("stale")
    clean_output(out)
    assert not list(out.iterdir())
    write_build_result(out,{"log_check_passed":False})
    assert json.loads((out/"build-result.json").read_text())=={"log_check_passed":False}
    assert not (out/"final-review.txt").exists()
    (out/"main.log").write_text("fixture")
    (out/"math-regression.txt").write_text("fixture")
    write_build_result(out,{"review_candidate":True},LedgerSummary({},500,500))
    assert "500题未最终冻结" in (out/"final-review.txt").read_text()
    recorded=json.loads((out/"build-result.json").read_text())
    assert recorded["review_candidate"] is True
    assert set(recorded["review_evidence_sha256"])=={"main.log","math-regression.txt","final-review.txt"}
    assert not (out/"build-result.json.tmp").exists()
print(f"JS038: exact identities, {counts} sign evaluations, 6 crossover roots, both moving limits; PD055: 200 finite moment bounds and an exact partial-peak integral; one report writer checked")
