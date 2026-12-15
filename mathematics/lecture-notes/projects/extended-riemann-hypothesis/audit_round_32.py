"""Finite regression for §17; not a proof of filtered-power existence or ERH."""
from itertools import product, permutations
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys,re
counts={}
def check(key,test):
    assert test,key
    counts[key]=counts.get(key,0)+1
# Exact permutation identity, with negative values as well.
for Y in product(range(-1,2),repeat=3):
 for v in product(range(-1,2),repeat=3):
  for pi in permutations(range(3)):
   inv=[pi.index(j) for j in range(3)]
   a=[1,-2,3]; b=[Y[inv[j]] for j in range(3)]; u=[b[j]-a[j] for j in range(3)]
   rhs=[Y[inv[j]]*v[pi[inv[j]]]-a[j]*v[j] for j in range(3)]
   check('permutation',rhs==[u[j]*v[j] for j in range(3)])
# Uniform slope perturbation, exact rational arithmetic.
for x0,y0,i,h in product(range(-6,0),range(1,7),range(2,9),[Q(1,100),Q(1,50),Q(1,10)]):
 w0=Q(y0)-Q(y0-x0,i); l=Q(1,i)
 for dx,dy,dw in product([0,h/2,h],repeat=3):
  x,y,w=x0+dx,y0+dy,w0+dw
  ratio=(y-w)/(y-x); gap=y0-x0-h
  check('uniform ratio',abs(ratio-l)<=2*h/gap and ratio-l==((1-l)*dy+l*dx-dw)/(y-x))
# Assigned-degree leading coefficient identity including vanishing leading terms.
for a,b,c,d,e in product(range(-2,3),repeat=5):
 out=[a*c,a*d+b*c,a*e+b*d,b*e]
 check('coefficients',out[3]==b*e and all(sum(out[j]*t**j for j in range(4))==(a+b*t)*(c+d*t+e*t*t) for t in [-2,0,1,3]))
# Gap supports and full overlap interval.
for B in [2,3,5,7,11]:
 g=Q(1,B**200)
 for s in range(1,9):
  for t in range(-10,11):
   r=t*g*s/2; A=max(0,B**210*(3*g*s-r)); C=max(0,B**210*(3*g*s+r))
   check('gap supports',(A>0 and C>0)==(abs(r)<3*g*s) and (t>4 or A>=B**10*s) and (t< -4 or C>=B**10*s))
# Check exponents and explicit operation upper bound.
for B in range(2,25):
 for k in range(2,B+1):
  bf=2*B**380+3
  calls=sum((i+1)*(4+2*bf**2) for i in range(2,k+1))
  check('budget',calls<=100*B**762 and Q(calls,B**900)<=Q(100,B**138) and Q(B**2,B**186)<=Q(1,B**120) and Q(2,B**50)<Q(1,B**12))
s=Path(sys.argv[1]).read_text(); a=s.index(r'\paperchapter{单个信号的滤波幂}'); b=s.index(r'\paperchapter{',a+20); c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==4
assert len(re.findall(r'\\stmt\{',c))==2
assert set(re.findall(r'\\tag\{(17\.\d)\}',c))=={'17.1','17.2','17.3','17.4'}
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
assert c.count(r'\begin{tabular}')==2 and '图17.1' in c
for k,v in counts.items(): print(k,v)
print('total:',sum(counts.values()),'structure passed')
