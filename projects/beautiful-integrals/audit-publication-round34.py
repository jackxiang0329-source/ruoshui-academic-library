"""Exact scalar parallel-sum concavity and point-mass recovery bounds."""
from fractions import Fraction as F
from itertools import product
n1=n2=0
for a,b,c,d in product(range(1,6),repeat=4):
 for t in (F(1,2),F(1),F(2)):
  h=lambda a,b: 1/(1/F(a)+t/F(b))
  gap=h(F(a+c,2),F(b+d,2))-(h(a,b)+h(c,d))/2
  assert gap>=0 and (gap==0)==(a*d==b*c)
  n1+=1
for a in range(-2,3):
 for m in range(1,13):
  for delta in (F(1,2),F(1),F(3,2),F(2)):
   R=F(6); xs=range(-3,4); weights=[F(i+1,28) for i in range(7)]
   error=sum(w*(1-F((x-a)**2,R**2))**(2*m) for x,w in zip(xs,weights) if x!=a)
   bound=sum(w for x,w in zip(xs,weights) if 0<abs(x-a)<delta)+sum(w for x,w in zip(xs,weights) if abs(x-a)>=delta)/(1+2*m*delta**2/R**2)
   assert 0<=error<=bound
   n2+=1
print(f'I631 exact scalar equality checks: {n1}; I701 trial polynomial bound checks: {n2}')
