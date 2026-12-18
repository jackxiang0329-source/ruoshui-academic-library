#!/usr/bin/env python3
"""第53批：锐包络构造、有限迭代尾差与共享派生清单交叉核验。"""
from pathlib import Path
import sys
import sympy as sp
import mpmath as mp
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from assemble import DERIVED_OUTPUTS, GENERATED, REGISTER, SIMILARITY, build_catalogue

x,eps=sp.symbols('x eps', positive=True)
f0=(1-eps)/2
left=f0-x**2/(2*eps)
middle=sp.simplify(left.subs(x,eps)-(x-eps))
att=sp.integrate(left,(x,0,eps))+sp.integrate(middle,(x,eps,sp.Rational(1,2)))
assert sp.simplify(left.subs(x,eps)-middle.subs(x,eps))==0
assert sp.diff(left,x).subs(x,0)==0 and sp.diff(left,x).subs(x,eps)==-1
assert sp.simplify(middle.subs(x,sp.Rational(1,2)))==0
assert sp.simplify(att-sp.Rational(1,8)+eps**2/6)==0
for d in (3,4,5,10,30,100):
    z=sp.Rational(1,d)
    h=lambda u: left.subs({x:u,eps:z}) if u<=z else middle.subs({x:u,eps:z})
    for j in range(33):
        u=sp.Rational(j,64)
        v=h(u)
        assert 0<=v<=sp.Rational(1,2)
        if u<sp.Rational(1,2): assert v>0

mp.mp.dps=120
for q in map(mp.mpf,(".3",".5",".8")):
    for r in map(mp.mpf,("-.2",".1",".3")):
        e=mp.mpf(".7")
        z={}
        for k in range(351):
            z[k]=e/q**k
            e=q*e-r*e*e/2
        C=z[350]
        target=r*C*C/(2*q*(1-q))
        for k in (55,80):
            cur=(z[k]-C)/q**k
            assert abs(cur-target)<mp.mpf("1e-4")*abs(target)

assert DERIVED_OUTPUTS == (*GENERATED, REGISTER, SIMILARITY)
assert len(DERIVED_OUTPUTS)==len(set(DERIVED_OUTPUTS))==5
catalogue,levels,_=build_catalogue()
assert tuple(catalogue)==(REGISTER,SIMILARITY) and sum(levels.values())==500
print('第53批通过：锐界构造的精确端点、198组近极形抽检、18个迭代尾差及统一派生清单。')

