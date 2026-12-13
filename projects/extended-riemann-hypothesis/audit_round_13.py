"""Finite arithmetic regressions for §§17–18; not a proof of the source theorem."""
from fractions import Fraction as F
from pathlib import Path
import sys,re,itertools
p=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex')
s=p.read_text(); a=s.index(r'\paperchapter{单个信号的滤波幂}'); b=s.index(r'\paperchapter{按角位移有序分解}',a); s=s[a:b]
assert re.findall(r'\\tag\{(17\.\d+)\}',s)==[f'17.{i}' for i in range(1,5)]
assert re.findall(r'\\tag\{(18\.\d+)\}',s)==[f'18.{i}' for i in range(1,17)]
assert re.findall(r'\\stmt\{原文(?:定理|定义|引理|命题|断言)(\d+\.\d+)',s)==['17.1','17.2','18.1','18.2','18.3','18.4']
n=0
for i,x,y in itertools.product(range(2,21),range(-12,0),range(1,13)):
    w=(F(x)+F(i-1)*y)/i
    assert (y-w)/(y-x)==F(1,i)
    e=F(1,1000); assert (y-w-e)/(y-x)-F(1,i)==-e/(y-x)
    n+=1
print('slope fraction and sensitivity:',n)
n=0
for B in [2,3,5,10,20]:
    g=F(1,B**200); scale=B**210
    for s0 in [F(1,3),F(1),F(5,2)]:
        for j in range(-12,13):
            r=F(j,4)*g*s0
            up=scale*max(0,3*g*s0-r); down=scale*max(0,3*g*s0+r)
            if r<=2*g*s0: assert up>=B**10*s0
            if r>=-2*g*s0: assert down>=B**10*s0
            assert (up>0 and down>0)==(abs(r)<3*g*s0)
            n+=1
print('gap-wall checks:',n)
n=0
for i in range(2,16):
    for x,y in itertools.product(range(-5,6),repeat=2):
        t=F(x+(i-1)*y,i)
        assert x*x+(i-1)*y*y-i*t*t==F(i-1,i)*(x-y)**2
        n+=1
print('weighted convexity identities:',n)
n=0
for B in [2,3,10]:
    eta=F(1,B**2); w=F(1,B**15); mesh=F(1,B**50); zeta=F(1,B**40)
    a0=F(2); b0=a0+mesh; t0=(a0+b0)/2
    for j in [-3,-2,-1,1,2,3]:
        t=t0+j*w
        assert eta*(t-a0)*(t-b0)>zeta
        n+=1
print('tangent-gap exact checks:',n)
n=0
for q in [2,3,5,7,11]:
    for u in range(q):
        # (t^q)+(u-t)^q=u as a formal polynomial modulo q
        from math import comb
        coeff=[comb(q,j)*u**(q-j)*(-1)**j for j in range(q+1)]
        coeff[q]+=1; coeff[0]-=u
        assert all(v%q==0 for v in coeff)
        n+=1
print('formal Frobenius remainder identities:',n)
print('numbered statements: 6; numbered formulas: 20; all finite checks passed')
