#!/usr/bin/env python3
"""第59批：切线余差的最大点、极限与独立分册共用导言。"""
from pathlib import Path
import mpmath as mp
import sympy as sp

h=sp.symbols("h", positive=True)
q,z=sp.symbols("q z", positive=True)
E=sp.log((1+q*z)/(1+z))-h*z/(1+z)
B=h*q-q+1
t=(q-1-h)/B
assert sp.simplify(sp.diff(E,z)-((q-1-h)-B*z)/((1+z)**2*(1+q*z)))==0
assert sp.simplify(((1+q*z)/(1+z)).subs(z,t)-(q-1)/h)==0
assert sp.simplify((h*z/(1+z)).subs(z,t)-(1-h/(q-1)))==0
assert sp.series(sp.log(t.subs(q,sp.exp(h))),h,0,2).removeO()==-h/3
M=(sp.log((q-1)/h)-1+h/(q-1)).subs(q,sp.exp(h))
assert sp.series(M,h,0,3).removeO()==h*h/8

mp.mp.dps=80
F=lambda x:mp.log1p(mp.exp(x))
checked=0
for H in map(mp.mpf,[".000001",".0007",".03",".2",".5","1","4","12","40"]):
    Q=mp.exp(H)
    root=(Q-1-H)/(H*Q-Q+1)
    X=mp.log(root)
    E_h=lambda x:F(x+H)-F(x)-H/(1+mp.exp(-x))
    value=mp.log((Q-1)/H)-1+H/(Q-1)
    assert abs(E_h(X)-value)<mp.mpf("1e-65")
    assert abs(mp.diff(E_h,X))<mp.mpf("1e-65")
    for dx in map(mp.mpf,[".001",".03",".1",".8","1","6","15","40"]):
        assert E_h(X-dx)<value and E_h(X+dx)<value
        checked+=2

project=Path(__file__).resolve().parents[2]
style=project/"layout/standalone.tex"
shared=style.read_text()
assert shared.count(r"\documentclass")==2
assert shared.count(r"\title{")==1 and shared.count(r"\author{")==1
assert r"\pagenumbering{arabic}" in shared and r"\hypersetup{pageanchor=true}" in shared
for f in ["02-choice.tex","03-judgment.tex","04-calculation.tex","05-proof.tex"]:
    header=(project/f).read_text().split(r"\begin{document}",1)[0]
    assert header.count(r"\input{layout/standalone.tex}")==1
    assert all(word not in header for word in (r"\documentclass",r"\title{",r"\author{"))
    assert (r"\PassOptionsToClass{openany}{ctexbook}" in header)==(f!="02-choice.tex")
    assert (r"\usepackage{enumitem}" in header)==(f=="02-choice.tex")
assert r"\input{layout/standalone.tex}" not in (project/"01-fill.tex").read_text().split(r"\begin{document}",1)[0]
print(f"第59批通过：5 项符号检验、{checked} 项峰值对照、4 个分册共用导言及原兼容选项验证。")
