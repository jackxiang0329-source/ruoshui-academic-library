"""Finite checks of section 15, not a proof of the high-seed existence theorem."""
from fractions import Fraction as F
from itertools import product
from math import log, hypot, atan, sin, cos, pi, ceil, log2
from pathlib import Path
import sys
counts={}
def check(name,condition):
    assert condition,name
    counts[name]=counts.get(name,0)+1
# Exact shares in composite as well as prime modulus, all old labels.
for L,a in product(range(2,9),range(1,3)):
    box=list(product(range(L),repeat=a))
    for x in product(range(-3,4),repeat=a):
        pairs=set()
        for u in box:
            v=tuple(i-j for i,j in zip(x,u))
            check('exact shares',tuple(i+j for i,j in zip(u,v))==x and all(-3-L+1<=i<=3 for i in v))
            pairs.add((u,tuple(i%L for i in v)))
        check('residue bijections',len(pairs)==L**a and all(tuple((i+j)%L for i,j in zip(u,v))==tuple(i%L for i in x) for u,v in pairs))
for L,K,a in product(range(2,33),range(1,11),range(1,5)):
    check('box logarithms',a*log(1+2*K/L)<=2*a*K/L+1e-12)
for u,a,b in product(range(-5,11),repeat=3):
    check('support identity',max(u,a)+max(u,b)-u-max(u,a,b)==max(0,min(a,b)-u))
for D,L in product(range(1,11),range(2,101,2)):
    if L<2*D:continue
    eta=atan(2*D/L); n=1024
    integral=2*sum(2*D*cos((i+.5)*eta/n)-L*sin((i+.5)*eta/n) for i in range(n))*eta/n
    exact=8*D*D/(hypot(L,2*D)+L)
    check('wall integral',abs(integral-exact)<=1e-5*max(1,exact) and exact<=4*D*D/L+1e-12)
    for k in range(64):
        theta=k*pi/32; x,y=cos(theta),sin(theta)
        ha=max(0,-L*x+2*D*abs(y));hb=max(0,L*x+2*D*abs(y))
        check('wall supports',abs(min(ha,hb)-max(0,2*D*abs(y)-L*abs(x)))<1e-10 and (ha>=D-1e-10 if x<=0 else hb>=D-1e-10))
for b in range(2,257):
    # The antipodal first cut may split into very unequal sector counts.
    for left in range(1,b):
        depths=1+max(ceil(log2(left)),ceil(log2(b-left)))
        check('fan depth',depths<=1+ceil(log2(b)))
for q in [3,5,7,11,17,31]:
    for dx,dy,dw in product([F(1,100000),F(1,10000),F(1,1000)],repeat=3):
        xc,yc,wc=F(-1),F(3),F(3)-F(4,q)
        xs=[xc-dx,xc,xc+dx];ys=[yc-dy,yc,yc+dy];ws=[wc-dw,wc,wc+dw]
        lo=(ys[0]-ws[-1])/(ys[0]-xs[0]);hi=(ys[-1]-ws[0])/(ys[-1]-xs[-1])
        for x,w,y in product(xs,ws,ys):
            check('slope endpoints',x<w<y and lo<=(y-w)/(y-x)<=hi)
        check('seed example range',F(1,2*q)<=lo<=hi<=F(2,q))
s=Path(sys.argv[1]).read_text();a=s.index(r'\paperchapter{按方向分割整数信号}');b=s.index(r'\paperchapter{',a+20);c=s[a:b]
assert c.count(r'\subsection{')==3 and c.count(r'\stmt{原文')==3 and c.count(r'\tag{15.1}')==1 and '图15.1' in c
for i in range(1,6):assert f'例{i}（' in c
for k,v in counts.items():print(k,v)
print('total',sum(counts.values()),'finite checks passed; structure passed')
