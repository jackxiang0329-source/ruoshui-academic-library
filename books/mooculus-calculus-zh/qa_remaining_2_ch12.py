#!/usr/bin/env python3
"""Remaining six audits 2/6: Chapter 12 signed integrals, Riemann tables, FTC signs."""
from pathlib import Path
import re
import sympy as s
root=Path(__file__).resolve().parent
ch=(root/"chapters/ch12_integrals.tex").read_text(encoding="utf-8")
ans=(root/"chapters/answers_12_15.tex").read_text(encoding="utf-8")
def items(t):return [v.strip() for v in re.findall(r"\\item\s+([\s\S]*?)(?=\\item\b|\\end\{enumerate\})",t)]
q1=items(ch.split(r"\exercises{12.1}")[1].split(r"\section{黎曼和}")[0])
q2=items(ch.split(r"\exercises{12.2}")[1])
a1=items(ans.split(r"\section*{第 12.1 节}")[1].split(r"\section*{第 12.2 节}")[0])
a2=items(ans.split(r"\section*{第 12.2 节}")[1].split(r"\section*{第 13.1 节}")[0])
assert [len(z) for z in (q1,a1,q2,a2)]==[12,12,10,10]
x=s.symbols("x",real=True)
pi=s.pi
Q=s.Rational
# The visual problems 12.1 #1-8 are graph-reading exercises. Verify
# original graph files exist and are actually referenced, no fabricated CAS claim.
for image in ("fig12_5_orig.png","fig12_6_orig.png"):
    assert image in ch and (root/"figures"/image).is_file(),image
assert a1[0].startswith("正") and a1[1].startswith("负")
assert a1[2].startswith("零") and a1[3].startswith("正")
assert r"\frac12" in a1[7]
# Independent check of the printed 12.1 #9, #10 answers.
assert s.simplify(s.integrate(4*s.exp(x)-3*x*x,(x,-1,1))-(4*s.E-4/s.E-2))==0
assert s.simplify(s.integrate(6*x*x-2*s.log(x)+pi*s.sin(pi*x),(x,1,2))-(14-2*s.log(4)))==0
assert r"4e-\frac4e-2" in a1[8] and r"14-2\ln4" in a1[9]
# sin(t)/t extended at zero: derivative sign alternates at ±π.
for interval,sign in [((-pi,-pi/2),1),((-pi/2,-pi/4),1),((pi/4,pi/2),1),((pi/2,pi),1),((pi,3*pi/2),-1)]:
    midpoint=sum(interval)/2
    assert s.sign(s.N(s.sin(midpoint)/midpoint))==sign
assert r"(-\pi,\pi)" in a1[10] and r"(-2\pi,-\pi)\cup(\pi,2\pi)" in a1[11]
# Riemann-sum table is not an integral's exact value.
f=[Q(23,10),Q(39,10),7,Q(129,10),Q(249,10),Q(496,10)]
g=[Q(8,10),Q(5,10),Q(1,10),-Q(1,10),-Q(1,10),0]
values=[sum(f[:-1])*Q(1,5),sum(f[1:])*Q(1,5),
        sum(g[:-1])*Q(1,5),sum(g[1:])*Q(1,5)]
assert values==[Q(51,5),Q(983,50),Q(6,25),Q(2,25)]
for k,frag in enumerate(("10.2","19.66","0.24","0.08")):
    assert frag in a2[k]
# Explicit sums and limits, both orientation and number of sampling points.
assert r"\sum_{i=0}^{n-1}" in a2[4] and r"\frac2n" in a2[4]
assert r"\sum_{i=1}^{n}" in a2[5] and r"\frac{2\pi}n" in a2[5]
assert r"\sum_{i=0}^{n-1}" in a2[6] and r"\frac1n" in a2[6]
for i,(fx,left,right,want) in enumerate([
    (x,1,2,Q(3,2)),(4-x,-1,3,12),(3*x*x,2,4,56)],8):
    assert s.integrate(fx,(x,left,right))==want
    assert str(want) in a2[i-1] or (i==8 and r"\frac32" in a2[i-1]),i
# Check worked examples: exact 4-subinterval left sum, accumulated min.
fx=x*x-2*x+2
check=sum(fx.subs(x,1+s.Rational(k,4))/4 for k in range(4))
assert check==Q(39,32)
assert s.integrate(x**3,(x,-1,0))==-Q(1,4)
assert r"\frac{39}{32}" in ch and r"\boxed{(0,-1/4)}" in ch
print("REMAINING 2/6 PASS: §12.1 12/12, §12.2 10/10, signed areas, Riemann 4 table sums, three limits, graph assets")
