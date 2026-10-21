#!/usr/bin/env python3
"""Strict PDF QA 4/6: reproducible, selected mathematics checks; requires sympy."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import re
import sympy as s
root=Path(__file__).resolve().parent
ans=(root/'chapters/answers_9_11_zh.tex').read_text(encoding='utf-8')
counts={'9.1':10,'9.2':32,'10.1':10,'10.2':10,'10.3':11,'11.1':34,'11.2':10}
for sec,n in counts.items():
    m=re.search(r'\\section\*\{第 '+re.escape(sec)+r' 节.*?\\begin\{enumerate\}(.*?)\\end\{enumerate\}',ans,re.S)
    assert m and m.group(1).count(r'\item ')==n,(sec,n)
assert sum(counts.values())==117
x=s.symbols('x',real=True)
S,C,E,L=s.sin,s.cos,s.exp,s.log
integrands=[
 5,-7*x**4+8,2*E(x)-4,7**x-x**7,15/x+x**15,
 -3*S(x)+s.tan(x),1/C(x)**2-1/S(x)**2,
 1/x+x**(-2)+x**(-s.Rational(1,2)),17/(1+x*x)+13/x,
 C(x)/(4*S(x)**2)-4/s.sqrt(1-x*x),
 2*x*(x*x+4)**5,L(x)**4/x,1/s.sqrt(2*x+1),x/s.sqrt(x*x+1),x*s.sqrt(4-x*x),
 s.sqrt(L(x))/x,3*x*x*E(x**3-1),x*E(3*x*x),2*x*E(-x*x),8*x*E(-x*x),
 x*E(5*x),x*E(-x/2),1/(2*x),x**4/(x**5+1),x*x/(3-x**3),
 1/(x*L(x)),(E(2*x)-E(-2*x))/(E(2*x)+E(-2*x)),1/(x*L(x*x)),
 5*x**4*S(x**5+3),x*C(-2*x*x),x*S(5*x*x),8*x*C(x*x),
 6*E(3*x)*S(E(3*x)),C(L(x))/x
]
primitives=[
 5*x,-s.Rational(7,5)*x**5+8*x,2*E(x)-4*x,7**x/L(7)-x**8/8,
 15*L(x)+x**16/16,3*C(x)-L(C(x)),s.tan(x)+1/s.tan(x),
 L(x)-1/x+2*s.sqrt(x),17*s.atan(x)+13*L(x),
 -1/(4*S(x))-4*s.asin(x),(x*x+4)**6/6,L(x)**5/5,
 s.sqrt(2*x+1),s.sqrt(x*x+1),-(4-x*x)**s.Rational(3,2)/3,
 s.Rational(2,3)*L(x)**s.Rational(3,2),E(x**3-1),E(3*x*x)/6,
 -E(-x*x),-4*E(-x*x),
 x*E(5*x)/5-E(5*x)/25,-(2*x+4)*E(-x/2),
 L(x)/2,L(x**5+1)/5,-L(x**3-3)/3,L(L(x)),
 L(E(2*x)+E(-2*x))/2,L(L(x*x))/2,
 -C(x**5+3),-S(-2*x*x)/4,-C(5*x*x)/10,4*S(x*x),
 -2*C(E(3*x)),S(L(x))
]
assert len(integrands)==len(primitives)==34
for i,(f,F) in enumerate(zip(integrands,primitives),1):
    residual=s.N(s.diff(F,x).subs(x,s.Rational(3,2))-s.sympify(f).subs(x,s.Rational(3,2)),15)
    assert abs(float(residual))<1e-8,(i,residual)
R,h=s.symbols('R h',positive=True)
vol=s.pi*(2*R*h*h-h**3)/3
assert s.simplify(vol.subs(h,4*R/3)/(4*s.pi*R**3/3)-s.Rational(8,27))==0
profit=-10000*x*x+25000*x-12000
assert profit.subs(x,s.Rational(5,4))==3625
for fun,a,b,c in [(x/(x+2),1,4,3*s.sqrt(2)-2),
                  (3*x/(x+7),-2,6,s.sqrt(65)-7)]:
    assert s.simplify(s.diff(fun,x).subs(x,c)-(fun.subs(x,b)-fun.subs(x,a))/(b-a))==0
v=Decimal('3.80')
steps=[v]
for i in range(10):
    v=(v+Decimal('.2')*(v*v-6*v+8)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    steps.append(v)
assert [str(i) for i in steps]==['3.80','3.73','3.64','3.52','3.37','3.20','3.01','2.81','2.62','2.45','2.31']
unrounded=3.8
for i in range(10): unrounded+=.2*(unrounded**2-6*unrounded+8)
assert round(unrounded,2)==2.30
src=(root/'chapters/ch11_antiderivatives.tex').read_text(encoding='utf-8')
assert '10&3.0&2.31' in src and '按题意逐步舍入' in src
for fig in ('ch8_related_zh','ch9_models_zh','ch10_euler_zh','ch10_mvt_zh'):
    assert (root/'figures'/(fig+'.tikz.tex')).is_file(),fig
print('PASS: 117 question numbers; 34 antiderivative numeric checks; optimization, MVT, Euler rounding and figure files')
