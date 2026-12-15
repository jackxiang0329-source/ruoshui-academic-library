"""Finite regression for Section 10, not a proof of the transfer theorem or ERH."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import log, isclose
import re, sys
counts={}
# The sign-pattern construction, including empty cells and zero coordinates.
n=0
for d in (1,2,3):
 for values in product(range(-3,4), repeat=d):
  for M in (2,4,8):
   for C in (2,3):
    patterns=list(product((-1,1),repeat=d))
    central=(1,)*d
    f=[]
    for sign in patterns:
     v=max(C-M*e*x for e,x in zip(sign,values))
     if sign!=central: v=max(v,0)
     f.append(v)
     if any(e*x<=0 for e,x in zip(sign,values)): assert v>=C
    assert max(0,min(f))<=sum(max(0,C-M*abs(x)) for x in values)
    n+=1
counts['cell envelope inequalities']=n
# Exact rational slope budgets and translated-cut budgets.
n=0
for C,b,j,k in product(range(1,9),range(1,9),range(1,13),range(1,9)):
 eta=Q(1,k*10); B=Q(b,j); M=1+int(max(2*C/B,4*C*C/(eta*B*B)))
 assert Q(C,M)<B/2 and Q(4*C*C,M)/(B*B)<eta
 # triangle area is obtained from each half by integrating an affine function.
 half=Q(C,M); area=2*half*C/2
 assert area==Q(C*C,M)
 n+=1
counts['exact slope and triangle budgets']=n
# Direct numerical check of integral against the dominating projection density.
n=0
for C,b,M in product((1,2,3,4),(1,2,4,8),(8,16,32,64)):
 if M<2*C/b: continue
 w=C/M
 # integrate triangle / x^2 exactly: -M log(1-w^2/b^2)
 integral=-M*log(1-(w/b)**2)
 assert integral>=0 and integral<=4*C*C/(M*b*b)+1e-12
 n+=1
counts['projection integral upper bounds']=n
# Counting tags: explicit positive pair and exceptional double-zero rule.
n=0
for r in range(1,65):
 for a,b in product(range(r),repeat=2):
  if a+b>=r:
   x,y=r-b,b
   assert 1<=x<=a and 1<=y<=b and x+y==r
  assert max(a,b)<r
  n+=1
counts['tag pair choices']=n
# Two different affine certificates, their pointwise max covers the interval.
n=0
for k in range(1001):
 s=Q(k,1000); assert max(2-2*s,Q(1,2)+2*s)>=Q(5,4); n+=1
counts['finite-cover example']=n
# Exact finite-coordinate test of the compactified addition example.
n=0
for c,a,b,N in product(range(-5,6),range(-4,5),range(-2,3),(16,32,64,128)):
 x=a*N; y=a*(-N+c); assert x+y==a*c
 if a: assert (x>0)==(a>0) and (y>0)==(a<0)
 else: assert x==y==0
 n+=1
counts['closed-addition witnesses']=n
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=s.index(r'\paperchapter{从谱切分到有限证书}'); b=s.index(r'\paperchapter{',a+20); c=s[a:b]
assert c.count(r'\subsection{')==4
assert len(re.findall(r'\\stmt\{原文(?:定理|引理)10\.[12]',c))==2
assert set(re.findall(r'\\tag\{(10\.\d+)\}',c))=={'10.1','10.2'}
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for name,v in counts.items():print(f'{name}: {v}')
print('total:',sum(counts.values()),'all finite checks passed; structure passed')
