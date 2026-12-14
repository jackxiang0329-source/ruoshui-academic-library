"""Finite regression checks for section 13; not an independent proof of ERH."""
from itertools import product
from fractions import Fraction as Q
from math import log, sqrt, atan, sin, pi
from pathlib import Path
import sys
counts={}
def tick(k): counts[k]=counts.get(k,0)+1
# Mixed signs and unit multipliers: arbitrary beta_k = unit_k*q**k.
for q in (2,3,5,7):
 for n in range(1,5):
  for signs in product((-1,1),repeat=n):
   beta=[signs[k]*q**k for k in range(n)]
   values={sum(a*b for a,b in zip(ds,beta))%q**n for ds in product(range(q),repeat=n)}
   assert len(values)==q**n
   tick('mixed radix bijections')
# Output labels, decoded without carry ambiguity even for signed beta_m.
for q in (2,3,5):
 for m in range(1,4):
  for A in range(1,3):
   for sign in (-1,1):
    beta=sign*q**m
    for Y0,Y1 in product(range(q**m),range(q**A)):
     y=Y0+beta*Y1; residue=y%q**(m+A)
     x=residue%q**m
     assert x==Y0 and ((residue-x)//beta)%q**A==Y1
     tick('output decoding')
# Inductive carry, with independent free choices for first two share digits.
for q in (2,3,5,7):
 for j in (1,2,3):
  for sign in (-1,1):
   beta=sign*q**j
   for C,o,a,b in product(range(-2,3),range(q),range(q),range(q)):
    c=(C-o-a-b)%q
    B=beta*C
    assert (B-beta*(a+b+c+o))%q**(j+1)==0
    assert sum(1 for v in range(q) if (B-beta*(a+b+v+o))%q**(j+1)==0)==1
    tick('carry step')
# Tail sum integral bound for positive monotone summands; numerical checks.
for a in (1.,2.,4.,8.,16.,32.,64.):
 for n in (1,2,5,10,100,1000):
  assert sum((a+k)**-10 for k in range(1,n+1)) <= a**-9/9
  tick('precision tail')
for R in (1,4,16,100,10000):
 for k in range(1,101):
  t=Q(k,100)
  assert float(t+1/(R*t))+1e-12>=2/sqrt(R)
  tick('precision balance')
# Aperture integral via antiderivative versus midpoint quadrature.
for a,b in [(1.9,3.1),(2.,3.),(1.9,2.),(3.,3.1)]:
 exact=(b/sqrt(1+b*b)-a/sqrt(1+a*a))/2
 for n in (1000,2000,4000,8000):
  num=sum(0.5*(1+(a+(i+.5)*(b-a)/n)**2)**-1.5*(b-a)/n for i in range(n))
  assert abs(num-exact)<1e-7
  tick('aperture integral')
# Common nominal interval; telescoping difference of readings.
for b in range(-5,6):
 for e in range(1,6):
  eps=Q(e,10)
  for x,y in product(range(11),repeat=2):
   d1=Q(b)+eps*x/10;d2=Q(b)+eps*y/10
   assert abs(d1-d2)<=eps
   tick('common baseline difference')
# Check worked example.
assert (7+19-3-(-4))%27==0
s=Path(sys.argv[1]).read_text();a=s.index(r'\paperchapter{单个数位的重数与信息贡献}');b=s.index(r'\paperchapter{',a+20);ch=s[a:b]
assert ch.count(r'\subsection{')==4 and ch.count(r'\stmt{')==2
for n in ('13.1','13.2'): assert ch.count(r'\tag{'+n+'}')==1
assert all(r'\textbf{例'+str(i)+'（' in ch for i in range(1,6))
for k,v in counts.items(): print(k,v)
print('total',sum(counts.values()),'structure PASS')
