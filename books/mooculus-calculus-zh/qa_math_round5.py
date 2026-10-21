#!/usr/bin/env python3
"""Strict PDF QA 5/6: independently specified regression checks, original pages 97–120.
Requires Python 3 and sympy. Selected calculations, not 100% proof verification.
"""
from pathlib import Path
import sympy as S

root=Path(__file__).resolve().parent
x,t,y=S.symbols('x t y',real=True)
pi=S.pi
checks=0
def eq(tag,actual,want):
    global checks
    delta=S.simplify(S.trigsimp(actual-want))
    assert delta==0 or abs(complex(S.N(delta,18)))<1e-9,(tag,actual,want)
    checks+=1
def integ(tag,f,a,b,want):
    eq(tag,S.integrate(f,(x,a,b)),want)
def deriv(tag,f,F,at=S.Rational(1,2)):
    global checks
    value=S.N((S.diff(F,x)-f).subs(x,at),18)
    assert abs(complex(value))<1e-9,(tag,value)
    checks+=1

# §12: tabular Riemann sums / signed accumulation
eq('12.1 sign at minimum',S.integrate(t**3,(t,-1,0)),-S.Rational(1,4))
a=[S.Rational(i,10) for i in (23,39,70,129,249,496)]
b=[S.Rational(i,10) for i in (8,5,1,-1,-1,0)]
for name,tab,expect in (
 ('12.2 left f',a[:5],S.Rational(102,10)),
 ('12.2 right f',a[1:],S.Rational(1966,100)),
 ('12.2 left g',b[:5],S.Rational(24,100)),
 ('12.2 right g',b[1:],S.Rational(8,100))
):
    eq(name,S.Rational(1,5)*sum(tab),expect)
for name,f,left,right,expected in (
 ('12.2 #8',x,1,2,S.Rational(3,2)),
 ('12.2 #9',4-x,-1,3,12),
 ('12.2 #10',3*x*x,2,4,56)
):
    integ(name,f,left,right,expected)

# §13.1: all 14 explicitly numbered definite integrals
items=[
 (x*x+3*x,1,4,S.Rational(87,2)),
 (S.sin(x),0,pi,2),
 (1/x,1,10,S.log(10)),
 (S.exp(x),0,5,S.exp(5)-1),
 (x**3,0,3,S.Rational(81,4)),
 (x**5,1,2,S.Rational(63,6)),
 (8*S.sqrt(x),1,9,S.Rational(416,3)),
 (4/S.sqrt(x),1,4,8),
 (7/x,-2,-1,-7*S.log(2)),
 ((5*x+1)**2,-2,3,S.Rational(965,3)),
 ((x-6)**2,-7,4,S.Rational(2189,3)),
 (x**S.Rational(3,2),3,27,4356*S.sqrt(3)/5),
 (2/(x*S.sqrt(x)),4,9,S.Rational(2,3)),
 (S.Abs(2*x-4),-4,1,35),
]
for i,(f,left,right,want) in enumerate(items,1):
    integ('13.1 #'+str(i),f,left,right,want)

# §13.1 #19/20: basepoint 1 forces connected intervals not crossing tan(t²) poles
assert (S.sqrt(pi/2)>1) is S.true
assert ((pi/2)**S.Rational(1,4)>1) is S.true
checks+=2
answers=(root/'chapters/answers_12_15.tex').read_text(encoding='utf-8')
assert r'-\sqrt{\pi/2}<x<\sqrt{\pi/2}' in answers
assert r'|x|<(\pi/2)^{1/4}' in answers
checks+=2

# §13.2: curve areas with the indicated upper/lower branches
f=-x*x+4*x+3
g=-x**3+7*x*x-10*x+5
integ('13.2 example 1',f-g,1,2,S.Rational(49,12))
f=-x*x+4*x
g=x*x-6*x+5
a0=(5-S.sqrt(15))/2
b0=(5+S.sqrt(15))/2
eq('13.2 example 2',S.integrate(g-f,(x,0,a0))+S.integrate(f-g,(x,a0,1)),
   5*S.sqrt(15)-S.Rational(52,3))
eq('13.2 example 3',S.integrate(f-g,(x,a0,b0)),5*S.sqrt(15))
for name,f,left,right,want in (
 ('13.2 #1',2*x*x-x**4,0,S.sqrt(2),8*S.sqrt(2)/15),
 ('13.2 #5',1-x*x-S.cos(pi*x/2),0,1,S.Rational(2,3)-2/pi),
 ('13.2 #6',S.sin(pi*x/3)-x,0,S.Rational(1,2),
   3/pi-3*S.sqrt(3)/(2*pi)-S.Rational(1,8)),
 ('13.2 #7',S.sqrt(x)-x*x,0,1,S.Rational(1,3)),
 ('13.2 #8',S.sqrt(x+1)-S.sqrt(x),0,4,10*S.sqrt(5)/3-6),
 ('13.2 #10',S.sin(x)*(1-S.cos(x)),0,pi,2),
 ('13.2 #11',x**S.Rational(2,3)-x**S.Rational(3,2),0,1,S.Rational(1,5)),
):
    integ(name,f,left,right,want)

# §14.1: substitution cases including the original sqrt(pi)/2 upper bound
for name,f,F in (
 ('14.1 #1',(1-x)**9,-(1-x)**10/10),
 ('14.1 #2',(x*x+1)**2,x**5/5+2*x**3/3+x),
 ('14.1 #3',x*(x*x+1)**100,(x*x+1)**101/202),
 ('14.1 #5',S.sin(x)**3*S.cos(x),S.sin(x)**4/4),
 ('14.1 #6',x*S.sqrt(100-x*x),-(100-x*x)**S.Rational(3,2)/3),
 ('14.1 #7',x*x/S.sqrt(1-x**3),-S.Rational(2,3)*S.sqrt(1-x**3)),
 ('14.1 #8',S.cos(pi*x)*S.cos(S.sin(pi*x)),S.sin(S.sin(pi*x))/pi),
 ('14.1 #9',S.sin(x)/S.cos(x)**3,S.sec(x)**2/2),
 ('14.1 #10',S.tan(x),-S.log(S.cos(x))),
):
    deriv(name,f,F)
integ('14.1 #13 original upper bound',x*S.sec(x*x)**2*S.tan(x*x),
      0,S.sqrt(pi)/2,S.Rational(1,4))
integ('14.1 #16',S.cos(x)**2-S.sin(x)**2,0,pi/6,S.sqrt(3)/4)
integ('14.1 #18',(2*x**3-1)*(x**4-2*x)**6,-1,1,-S.Rational(1094,7))

# §14.2: all ten trigonometric integral answers
for i,(f,F) in enumerate((
 (S.sin(x)**2,x/2-S.sin(2*x)/4),
 (S.sin(x)**3,-S.cos(x)+S.cos(x)**3/3),
 (S.sin(x)**4,3*x/8-S.sin(2*x)/4+S.sin(4*x)/32),
 (S.cos(x)**2*S.sin(x)**3,S.cos(x)**5/5-S.cos(x)**3/3),
 (S.cos(x)**3,S.sin(x)-S.sin(x)**3/3),
 (S.sin(x)**2*S.cos(x)**2,x/8-S.sin(4*x)/32),
 (S.cos(x)**3*S.sin(x)**2,S.sin(x)**3/3-S.sin(x)**5/5),
 (S.sin(x)*S.cos(x)**S.Rational(3,2),-S.Rational(2,5)*S.cos(x)**S.Rational(5,2)),
 (S.sec(x)**2*S.csc(x)**2,S.tan(x)-S.cot(x)),
 (S.tan(x)**3*S.sec(x),S.sec(x)**3/3-S.sec(x)),
),1):
    deriv('14.2 #'+str(i),f,F)

# §14.3: ten selected integration-by-parts answers
for i,(f,F) in enumerate((
 (x*S.cos(x),x*S.sin(x)+S.cos(x)),
 (x*x*S.cos(x),x*x*S.sin(x)-2*S.sin(x)+2*x*S.cos(x)),
 (x*S.exp(x),(x-1)*S.exp(x)),
 (x*S.exp(x*x),S.exp(x*x)/2),
 (S.sin(x)**2,x/2-S.sin(2*x)/4),
 (S.log(x),x*S.log(x)-x),
 (x*S.atan(x),(x*x+1)*S.atan(x)/2-x/2),
 (x**3*S.sin(x),-x**3*S.cos(x)+3*x*x*S.sin(x)+6*x*S.cos(x)-6*S.sin(x)),
 (x**3*S.cos(x),x**3*S.sin(x)+3*x*x*S.cos(x)-6*x*S.sin(x)-6*S.cos(x)),
 (x*S.sin(x)*S.cos(x),-x*S.cos(2*x)/4+S.sin(2*x)/8),
),1):
    deriv('14.3 selected '+str(i),f,F)

# §15.1: models and rotation/section volume cross-check
for name,actual,want in (
 ('square pyramid',S.integrate((20-x)**2,(x,0,20)),S.Rational(8000,3)),
 ('triangle sections',S.sqrt(3)*S.integrate((1-x*x)**2,(x,-1,1)),16*S.sqrt(3)/15),
 ('cone',pi*S.integrate((x/2)**2,(x,0,20)),2000*pi/3),
 ('washer',pi*S.integrate(x*x-x**4,(x,0,1)),2*pi/15),
 ('shell',2*pi*S.integrate(x*(3*x-x*x),(x,0,3)),27*pi/2),
 ('example disks',pi*S.integrate((1-x*x)**2,(x,0,1)),8*pi/15),
 ('example shells',2*pi*S.integrate(y*S.sqrt(1-y),(y,0,1)),8*pi/15),
 ('exercise 4a',pi*S.integrate((64/x**3)**2-1,(x,2,4)),114*pi/5),
 ('exercise 4b',pi*S.integrate((64/x**3-1)**2,(x,2,4)),74*pi/5),
 ('exercise 4c',2*pi*S.integrate(x*(64/x**3-1),(x,2,4)),20*pi),
 ('exercise 4d',2*pi*S.integrate((x-2)*(64/x**3-1),(x,2,4)),4*pi),
):
    eq('15.1 '+name,actual,want)

# §15.2: arc-lengths under appropriate regularity conditions
for name,F,left,right,want in (
 ('15.2 #1',x**S.Rational(3,2),0,2,(22*S.sqrt(22)-8)/27),
 ('15.2 #2',x*x/8-S.log(x),1,2,S.log(2)+S.Rational(3,8)),
 ('15.2 #3',(x*x+2)**S.Rational(3,2)/3,0,2,S.Rational(14,3)),
 ('15.2 #4',S.log(S.sin(x)),pi/4,pi/3,S.log((S.sqrt(2)+1)/S.sqrt(3))),
):
    actual=S.integrate(S.sqrt(1+S.diff(F,x)**2),(x,left,right))
    eq(name,S.N(actual,15),S.N(want,15))
figure=(root/'figures/fig15_arc_zh.tikz.tex').read_text(encoding='utf-8')
assert '折线近似' in figure and 'polyline' not in figure
assert '[-r+\\varepsilon,r-\\varepsilon]' in (root/'chapters/ch15_applications.tex').read_text(encoding='utf-8')
print('PASS:',checks,'reproducible checks')
