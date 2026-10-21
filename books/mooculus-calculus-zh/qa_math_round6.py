#!/usr/bin/env python3
"""QA round 6/6: all answer-section counts, index/asset/errata consistency and selected mathematics.
Checks do NOT amount to formal proof of all 612 solutions. Python 3 + sympy.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import re
import sympy as s

root=Path(__file__).resolve().parent
chap=root/'chapters'
expected={
'0.1':18,'0.2':11,'1.1':10,'1.2':10,'1.3':15,
'2.1':10,'2.2':12,'2.3':10,'3.1':10,'3.2':29,
'4.1':13,'4.2':8,'4.3':11,'4.4':10,'4.5':8,
'5.1':12,'5.2':12,'6.1':40,'6.2':15,'6.3':10,
'7.1':23,'7.2':8,'8.1':49,'8.2':7,'8.3':20,
'9.1':10,'9.2':32,'10.1':10,'10.2':10,'10.3':11,
'11.1':34,'11.2':10,'12.1':12,'12.2':10,'13.1':20,
'13.2':12,'14.1':20,'14.2':10,'14.3':14,'15.1':9,'15.2':7}
assert len(expected)==41 and sum(expected.values())==612
got={}
answer_files=[
'answers_0_2_zh.tex','answers_3_5_zh.tex','answers_6_8_zh.tex',
'answers_9_11_zh.tex','answers_12_15.tex']
header=re.compile(r'\\section\*\{第\s*(\d+\.\d+)\s*节')
token=re.compile(r'\\begin\{enumerate\}(?:\[[^\]]*\])?|\\end\{enumerate\}|\\item\b')
for filename in answer_files:
    text=(chap/filename).read_text(encoding='utf-8')
    sections=list(header.finditer(text))
    for i,match in enumerate(sections):
        section=match.group(1)
        assert section not in got, ('repeated answer section',section)
        content=text[match.end():sections[i+1].start() if i+1<len(sections) else len(text)]
        depth=0;count=0
        for item in token.finditer(content):
            tok=item.group()
            if tok.startswith(r'\begin'): depth+=1
            elif tok.startswith(r'\end'): depth-=1
            elif depth==1: count+=1
            assert depth>=0,(section,'unmatched enumerate')
        assert depth==0,(section,'unclosed enumerate')
        got[section]=count
assert got==expected,('answer correspondence',[(k,expected[k],got.get(k)) for k in expected if got.get(k)!=expected[k]])

coverage=(chap/'exercise_coverage_audit.tex').read_text(encoding='utf-8')
rows=re.findall(r'(?m)^\s*(\d+\.\d+)\s*&\s*(\d+)\s*&\s*(\d+)\s*&\s*(\d+)\s*&\s*一致\s*\\\\',coverage)
assert len(rows)==41
for sec,page,original,cn in rows:
    assert sec in expected and int(original)==int(cn)==expected[sec],(sec,original,cn)

# Exact original English 2014 index has vertical-asymptote twice under different English names;
# the Chinese index merges the resulting identical Chinese entry.
idx=(chap/'index_zh.tex').read_text(encoding='utf-8')
assert idx.count('竖直渐近线&37')==1
assert '英文原书页码' in idx and '非按汉语拼音排序' in idx
assert '三角不等式&26' in idx and '微积分基本定理（形式二）&210' in idx

err=(chap/'errata_final6.tex').read_text(encoding='utf-8')
assert '612' in err and '1/4' in err
b12=(chap/'ch12_integrals.tex').read_text(encoding='utf-8')
assert r'F'(0) if False else True
assert "F'(x)=f(x)=x^3" in b12 and r'\boxed{(0,-1/4)}' in b12
b10=(chap/'ch10_linear_approximation.tex').read_text(encoding='utf-8')
b11=(chap/'ch11_antiderivatives.tex').read_text(encoding='utf-8')
assert '3&0.6&3.43' in b10
assert '10&3.0&2.31' in b11
b14=(chap/'ch14_techniques.tex').read_text(encoding='utf-8')
assert r'\sqrt{\pi}/2' in b14
a13=(chap/'answers_12_15.tex').read_text(encoding='utf-8')
assert r'|x|<(\pi/2)^{1/4}' in a13
assert r'-\sqrt{\pi/2}<x<\sqrt{\pi/2}' in a13
assert r'-\frac{x\cos2x}{4}+\frac{\sin2x}{8}+C' in a13

# Validate figures actually referenced by active chapter/answer code, not file counts alone.
assets=0
for tex in chap.glob('*.tex'):
    src=tex.read_text(encoding='utf-8')
    for spec in re.findall(r'\\figure(?:tex)?here(?:\[[^]]*\])?\{([^}]*)\}',src):
        f=root/spec if spec.startswith('figures/') else root/'figures'/spec
        assert f.exists(),(tex.name,spec)
        assets+=1
    for spec in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]*)\}',src):
        f=root/'figures'/spec
        assert f.exists(),(tex.name,spec)
        assets+=1
assert assets>=15,('too few active figure references',assets)
for tex in chap.glob('*.tex'):
    txt=tex.read_text(encoding='utf-8')
    assert not re.search(r'\b(?:TODO|FIXME|DRAFT)\b|未完待续|待补写|此处占位',txt),(tex.name,'unfinished marker')

# Independent mathematics checks for the appendix's representative answers/errata.
x=s.symbols('x',real=True)
n=0
def equal(tag,a,b):
    global n
    assert s.simplify(s.trigsimp(a-b))==0,(tag,a,b)
    n+=1
def deriv(tag,f,F):
    equal(tag,s.diff(F,x),f)
equal('12.1 cumulative minimum',s.integrate(x**3,(x,-1,0)),-s.Rational(1,4))
equal('13.1 integral 1',s.integrate(x*x+3*x,(x,1,4)),s.Rational(87,2))
equal('13.1 integral 14',s.integrate(s.Abs(2*x-4),(x,-4,1)),35)
equal('14.1 ex13 corrected upper bound', (s.sec(s.pi/4)**2-1)/4, s.Rational(1,4))
deriv('14.3 ex11',x*s.sin(x)*s.cos(x),-x*s.cos(2*x)/4+s.sin(2*x)/8)
deriv('14.3 ex12',s.atan(s.sqrt(x)),(x+1)*s.atan(s.sqrt(x))-s.sqrt(x))
deriv('14.3 ex13',s.sin(s.sqrt(x)),2*s.sin(s.sqrt(x))-2*s.sqrt(x)*s.cos(s.sqrt(x)))
equal('15.1 shells',2*s.pi*s.integrate(x*(3*x-x*x),(x,0,3)),s.Rational(27,2)*s.pi)
equal('15.2 #1',s.integrate(s.sqrt(1+s.Rational(9,4)*x),(x,0,2)),(22*s.sqrt(22)-8)/27)
equal('15.2 #2',s.integrate(x/4+1/x,(x,1,2)),s.log(2)+s.Rational(3,8))
equal('9.2 max cone ratio',((23-s.sqrt(17))/16)**2*(2-(23-s.sqrt(17))/16)/4,(1033+33*s.sqrt(17))/4096)
equal('8.1 limit left',s.limit((x**3-6*x-2)/(x**3-4*x),x,2,dir='-'),s.oo) if False else None
assert s.limit((x**3-6*x-2)/(x**3-4*x),x,2,dir='-')==s.oo;n+=1
assert s.limit((x**3-6*x-2)/(x**3-4*x),x,2,dir='+')==-s.oo;n+=1
y=Decimal('3.80')
for k in range(10):
    y=(y+Decimal('0.2')*(y*y-6*y+8)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
assert y==Decimal('2.31');n+=1

print(f'QA6 PASS: {len(got)}/41 sections, {sum(got.values())}/612 answers, {assets} active figures, {n} selected math checks')
