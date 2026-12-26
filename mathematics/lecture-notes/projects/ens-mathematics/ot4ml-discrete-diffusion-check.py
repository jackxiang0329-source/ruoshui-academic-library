"""Exact small-case checks for OT4ML notebook 8, independent of training."""
from fractions import Fraction as F
from math import isclose,log
# A source state has zero mass, and a destination is never reached.
a=[F(1,3),F(0),F(2,3)]
P=[[F(1,2),F(0),F(1,2)],[F(0),F(1),F(0)],[F(1,4),F(0),F(3,4)]]
C=[[a[j]*P[j][i] for i in range(3)] for j in range(3)]
b=[sum(row[i] for row in C) for i in range(3)]
Q=[[C[j][i]/b[i] if b[i] else F(1,3) for j in range(3)] for i in range(3)]
assert b==[F(1,3),0,F(2,3)]
assert all(sum(row)==1 for row in Q)
assert [sum(b[i]*Q[i][j] for i in range(3)) for j in range(3)]==a
assert all(b[i]*Q[i][j]==C[j][i] for i in range(3) for j in range(3))
assert all(b[i]*Q[i][j]/a[j]==P[j][i] for j in (0,2) for i in range(3))
q=[.2,.5,.3]; p=[.1,.0,.9]; ent=-sum(x*log(x) for x in p if x)
kl=sum(x*log(x/y) for x,y in zip(p,q) if x)
assert isclose(ent+kl,-sum(x*log(y) for x,y in zip(p,q)))
# Complete the square using rational arithmetic (not samples from a Gaussian).
for A in (F(1,5),F(1),F(7)):
 for B in (F(1,11),F(1,4),F(3)):
  for x in (F(-2),F(0),F(4,3)):
   for y in (F(-7,3),F(0),F(2,3)):
    assert x*x/A+(y-x)**2/B==(A+B)/(A*B)*(x-A*y/(A+B))**2+y*y/(A+B)
print("Exact zero-mass reversal, coupling transposition, supported reversal twice, conditional entropy/KL and 81 Gaussian square-completion cases passed.")
