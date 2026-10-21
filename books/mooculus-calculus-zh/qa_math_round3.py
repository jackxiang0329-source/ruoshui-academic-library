#!/usr/bin/env python3
"""Round 3: reproducible selected independent mathematics regressions (sympy)."""
from pathlib import Path
import sympy as s
x=s.symbols('x',positive=True)
z=s.symbols('z',real=True)
passed=[]
def eq(label,a,b):
    if a==b or s.simplify(s.together(a-b))==0:
        passed.append(label)
    else:
        raise AssertionError(label)
def derivative(label,expr,answer):
    eq(label,s.diff(expr,x),answer)
derivative('product',(x*x+1)*(x**3-3*x),5*x**4-6*x*x-3)
derivative('quotient',(x*x+1)/(x**3-3*x),(-x**4-6*x*x+3)/(x**3-3*x)**2)
derivative('radical quotient',(625-x*x)/s.sqrt(x),-(3*x*x+625)/(2*x**s.Rational(3,2)))
derivative('chain nested',s.sqrt(1+s.sqrt(x)),1/(4*s.sqrt(x)*s.sqrt(1+s.sqrt(x))))
eq('chain endpoint',s.limit((s.sqrt(1+s.sqrt(x))-1)/x,x,0,dir='+'),s.oo)
derivative('chain ex24',1/(1+1/x),1/(x+1)**2)
derivative('chain ex31',(2/x-1/x**2)/(3/x-4/x**2),-5/(3*x-4)**2)
derivative('chain ex32',3*(x*x+1)*(2*x*x-1)*(2*x+3),60*x**4+72*x**3+18*x*x+18*x-6)
derivative('chain ex34',1/(1/(2*x+1)+3),1/(2*(3*x+2)**2))
derivative('power x^x',x**x,x**x*(s.log(x)+1))
derivative('logarithm example',x**9*s.exp(4*x)/s.sqrt(x*x+4),(9/x+4-x/(x*x+4))*x**9*s.exp(4*x)/s.sqrt(x*x+4))
derivative('trig ex1',s.sin(s.sqrt(x))**2,s.sin(s.sqrt(x))*s.cos(s.sqrt(x))/s.sqrt(x))
derivative('trig ex2',s.sqrt(x)*s.sin(x),s.sin(x)/(2*s.sqrt(x))+s.sqrt(x)*s.cos(x))
eq('trig ex1 endpoint',s.limit(s.sin(s.sqrt(x))**2/x,x,0,dir='+'),1)
eq('trig ex2 endpoint',s.limit(s.sqrt(x)*s.sin(x)/x,x,0,dir='+'),0)
q=s.symbols('q',real=True)
eq('sin 90 degrees',s.sin(s.pi/2),1)
eq('trig ex15',s.diff(1/(1+s.cos(q)),q),s.sin(q)/(1+s.cos(q))**2)
eq('arctan',s.diff(s.atan(q),q),1/(1+q*q))
for name,f,at,side,val in [
 ('limit 8.1 #7',(s.sqrt(z+9)-3)/z,0,'+',s.Rational(1,6)),
 ('limit 8.1 #9',(2-s.sqrt(z+2))/(4-z*z),2,'+',s.Rational(1,16)),
 ('limit 8.1 #33',s.sqrt(z)/(z-1),1,'+',s.oo),
 ('limit 8.1 #48 left',(z**3-6*z-2)/(z**3-4*z),2,'-',s.oo),
 ('limit 8.1 #48 right',(z**3-6*z-2)/(z**3-4*z),2,'+',-s.oo),
 ('limit 8.1 #49',(z**3+4*z+8)/(2*z**3-2),1,'+',s.oo)]:
    eq(name,s.limit(f,z,at,dir=side),val)
root=Path(__file__).resolve().parent
for file,term in [
 ('chapters/ch06_chain_rule.tex','原函数在 $x=0$ 虽有定义'),
 ('chapters/ch07_trig_inverse.tex',r'\sin90^\circ=\sin(\pi/2)=1'),
 ('chapters/answers_6_8_zh.tex',r'原式定义域须有 $x\ne0,-1$')]:
    assert term in (root/file).read_text(encoding='utf-8'),file
    passed.append('source '+file)
print('第3轮独立核验子集：',len(passed),'项 PASS')
