"""Finite regressions for sections 19 and 20.1--20.4; not a proof of ERH."""
from math import comb
from fractions import Fraction as Q
from pathlib import Path
import sys
import sympy as S
x,y=S.symbols('x y')
count=0
for k in range(2,13):
    p=S.Poly(sum(comb(2*k-1,u)*x**u*(1-x)**(2*k-1-u) for u in range(k,2*k)),x)
    a=[p.nth(i) for i in range(2*k)]
    assert all(z==0 for z in a[:k]); assert S.expand(p.as_expr().subs(x,1+y)+p.as_expr().subs(x,-y))==1
    assert sum(map(abs,a))<=3**(2*k-1)
    for b in [0,1]:
        shift=S.Poly(p.as_expr().subs(x,b+y),y)
        for i in range(1,2*k):
            assert -shift.nth(i)==-a[i]*(1-b)+(-1)**i*a[i]*b
            count+=1
print('Hasse coefficients:',count)
# Exact matrix tests: ordered factors, inverse and bit identity for repeated slots.
I=S.eye(3); O=S.zeros(3); times=[0,1,3]
def mul(A,B,n): return sum((comb(n,i)*A[i]*B[n-i] for i in range(n+1)),O.copy())
def proj(A,n,u): return S.Matrix(3,3,lambda i,j:A[i,j] if times[i]-times[j]>=n*u else 0)
count=0
for a in [-2,-1,1,2]:
 for b in [-2,0,2]:
  U=S.Matrix([[1,a,b],[0,1,a],[0,0,1]])
  M=U*S.diag(1,0,1)*U.inv(); assert M*M==M
  for v in [Q(-1,2),Q(0),Q(1,2),Q(2)]:
   for k in [2,3,4]:
    r=2*k-1; E=[I]+[M]*r; F=[I]; W=[I]
    for n in range(1,r+1):
     F.append(-proj(sum((comb(n,i)*(-1)**i*E[i]*F[n-i] for i in range(1,n+1)),O.copy()),n,v))
     W.append(-sum((comb(n,i)*F[i]*W[n-i] for i in range(1,n+1)),O.copy()))
    Slow=[mul(W,E,n) for n in range(r+1)]
    for n in range(1,r+1):
     assert mul(F,Slow,n)==E[n] and mul(F,W,n)==O
     assert proj(Slow[n],n,v)==O and proj(W[n],n,v)==W[n]
    P=S.Poly(sum(comb(r,u)*x**u*(1-x)**(r-u) for u in range(k,r+1)),x)
    out=sum((P.nth(n)*Slow[n] for n in range(1,r+1)),O.copy())
    out+=sum((W[i]*(-P.nth(i)*I+(1+(-1)**i)*P.nth(i)*M) for i in range(k,r+1)),O.copy())
    assert out==M; count+=1
print('matrix factorizations and bit identities:',count)
count=0
for d in range(1,10):
 for v in [Q(1,128),Q(1,8),Q(1),Q(8)]:
  si=d*v/8
  for l in [Q(d),Q(3*d,2),Q(2*d)]:
   assert si<2*si<=l*v/4<=l*8*v<=128*si<1000*si; count+=1
print('band inclusion:',count)
count=0
for q in [2,3,5,7]:
 for j in range(1,25):
  for r in range(1,5):
   for de in range(1,6):
    if j>=r*de:
     assert Q(q**j,q**(r*de))==q**(j-r*de); count+=1
print('integral multipliers:',count)
s=Path(sys.argv[1]).read_text()
for n in range(1,5): assert f'原文引理19.{n}' in s
assert '原文定理20.1' in s
for a,b in [(19,2),(20,3)]:
 for n in range(1,b+1): assert s.count(r'\tag{'+f'{a}.{n}'+'}')==1
print('numbered statements and equations: 5 + 5')
