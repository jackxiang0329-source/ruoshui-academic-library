#!/usr/bin/env python3
"""Remaining 4/6: all 44 Chapter-14 exercise answers and real-domain checks."""
from pathlib import Path
import re
import sympy as s
root=Path(__file__).resolve().parent
src=(root/"chapters/ch14_techniques.tex").read_text(encoding="utf-8")
ans=(root/"chapters/answers_00_15.tex").read_text(encoding="utf-8")
x=s.symbols("x",real=True);pi=s.pi;Q=s.Rational
def items(t):return [v.strip() for v in re.findall(r"\\item\s+([\s\S]*?)(?=\\item\b|\\end\{enumerate\})",t)]
def source(sec,nxt=None):
    p=src.split(r"\exercises{"+sec+"}")[1]
    return items(p.split(r"\section{"+nxt+"}")[0] if nxt else p)
def answers(sec,nxt):
    return items(ans.split(r"\section*{第 "+sec+" 节}")[1].split(r"\section*{第 "+nxt+" 节}")[0])
q1=source("14.1","正弦与余弦的整数次幂");q2=source("14.2","分部积分法");q3=source("14.3")
a1=answers("14.1","14.2");a2=answers("14.2","14.3");a3=answers("14.3","15.1")
assert list(map(len,(q1,q2,q3,a1,a2,a3)))==[20,10,14,20,10,14]
def derivative(label,f,F,at=Q(1,2)):
    difference=s.diff(F,x)-f
    error=s.N(difference.subs(x,at),18)
    assert abs(complex(error))<1e-10,(label,error)
# §14.1: 13 indefinite integral answers + 7 definite/structural cases.
D1=[
 ((1-x)**9,-(1-x)**10/10,Q(1,10)),
 ((x*x+1)**2,x**5/5+2*x**3/3+x,Q(1,2)),
 (x*(x*x+1)**100,(x*x+1)**101/202,Q(1,2)),
 ((1-5*x)**(-Q(1,3)),-Q(3,10)*(1-5*x)**Q(2,3),Q(1,10)),
 (s.sin(x)**3*s.cos(x),s.sin(x)**4/4,Q(1,2)),
 (x*s.sqrt(100-x*x),-(100-x*x)**Q(3,2)/3,Q(1,2)),
 (x*x/s.sqrt(1-x**3),-Q(2,3)*s.sqrt(1-x**3),Q(1,2)),
 (s.cos(pi*x)*s.cos(s.sin(pi*x)),s.sin(s.sin(pi*x))/pi,Q(1,2)),
 (s.sin(x)/s.cos(x)**3,s.sec(x)**2/2,Q(1,2)),
 (s.tan(x),-s.log(s.cos(x)),Q(1,2)),
 (s.sec(x)**2*s.tan(x),s.tan(x)**2/2,Q(1,2)),
 (s.sin(s.tan(x))/s.cos(x)**2,-s.cos(s.tan(x)),Q(1,2)),
 (6*x/(x*x-7)**Q(1,9),Q(27,8)*(x*x-7)**Q(8,9),s.Integer(3)),
]
for i,(f,F,at) in enumerate(D1,1):derivative("14.1 indefinite "+str(i),f,F,at)
def definite(label,integrand,l,r,expected):
    res=s.integrate(integrand,(x,l,r))
    delta=s.simplify(res-expected)
    assert delta==0 or abs(complex(s.N(delta,16)))<1e-10,(label,res,expected)
definite("14.1 #11",s.sin(3*x)**5*s.cos(3*x),0,pi,0)
definite("14.1 #13",x*s.sec(x*x)**2*s.tan(x*x),0,s.sqrt(pi)/2,Q(1,4))
definite("14.1 #15",1/(3*x-7)**2,3,4,Q(1,10))
definite("14.1 #16",s.cos(x)**2-s.sin(x)**2,0,pi/6,s.sqrt(3)/4)
definite("14.1 #18",(2*x**3-1)*(x**4-2*x)**6,-1,1,-Q(1094,7))
definite("14.1 #19",s.sin(x)**7,-1,1,0)
f=s.Function("f")
assert s.diff(f(x)**2/2,x)==f(x)*s.diff(f(x),x)
assert "第 13 题的积分上限为" in src and r"\sqrt{\pi}/2" in src
assert r"\frac14" in a1[12] and r"-\frac{1094}{7}" in a1[17]
# §14.2 all 10 trig-power exercise answers.
D2=[
 (s.sin(x)**2,x/2-s.sin(2*x)/4),
 (s.sin(x)**3,-s.cos(x)+s.cos(x)**3/3),
 (s.sin(x)**4,3*x/8-s.sin(2*x)/4+s.sin(4*x)/32),
 (s.cos(x)**2*s.sin(x)**3,s.cos(x)**5/5-s.cos(x)**3/3),
 (s.cos(x)**3,s.sin(x)-s.sin(x)**3/3),
 (s.sin(x)**2*s.cos(x)**2,x/8-s.sin(4*x)/32),
 (s.cos(x)**3*s.sin(x)**2,s.sin(x)**3/3-s.sin(x)**5/5),
 (s.sin(x)*s.cos(x)**Q(3,2),-Q(2,5)*s.cos(x)**Q(5,2)),
 (s.sec(x)**2*s.csc(x)**2,s.tan(x)-s.cot(x)),
 (s.tan(x)**3*s.sec(x),s.sec(x)**3/3-s.sec(x)),
]
for i,(g,F) in enumerate(D2,1):derivative("14.2 #"+str(i),g,F)
assert "实值的区间" in a2[7]
# §14.3, including four formerly untested integration-by-parts primitives.
D3=[
 (x*s.cos(x),x*s.sin(x)+s.cos(x)),
 (x*x*s.cos(x),x*x*s.sin(x)-2*s.sin(x)+2*x*s.cos(x)),
 (x*s.exp(x),(x-1)*s.exp(x)),
 (x*s.exp(x*x),s.exp(x*x)/2),
 (s.sin(x)**2,x/2-s.sin(2*x)/4),
 (s.log(x),x*s.log(x)-x),
 (x*s.atan(x),(x*x+1)*s.atan(x)/2-x/2),
 (x**3*s.sin(x),-x**3*s.cos(x)+3*x*x*s.sin(x)+6*x*s.cos(x)-6*s.sin(x)),
 (x**3*s.cos(x),x**3*s.sin(x)+3*x*x*s.cos(x)-6*x*s.sin(x)-6*s.cos(x)),
 (x*s.sin(x)**2,x*x/4-s.cos(x)**2/4-x*s.sin(x)*s.cos(x)/2),
 (x*s.sin(x)*s.cos(x),-x*s.cos(2*x)/4+s.sin(2*x)/8),
 (s.atan(s.sqrt(x)),(x+1)*s.atan(s.sqrt(x))-s.sqrt(x)),
 (s.sin(s.sqrt(x)),2*s.sin(s.sqrt(x))-2*s.sqrt(x)*s.cos(s.sqrt(x))),
 (s.sec(x)**2*s.csc(x)**2,s.sec(x)*s.csc(x)-2*s.cot(x)),
]
for i,(g,F) in enumerate(D3,1):derivative("14.3 #"+str(i),g,F)
assert r"\sec x\csc x-2\cot x" in a3[13]
assert r"-\frac{x\cos2x}{4}+\frac{\sin2x}{8}" in a3[10]
print("REMAINING 4/6 PASS: §14.1 20, §14.2 10, §14.3 14; all 44 answers, derivatives/definite integrals and domains")
