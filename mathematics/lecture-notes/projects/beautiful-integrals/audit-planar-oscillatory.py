from collections import Counter
from math import comb, factorial
import mpmath as mp
mp.mp.dps=45
C=Counter(); worst=mp.mpf(0)
def eq(tag,a,b):
 global worst
 e=abs(a-b)/max(1,abs(b)); assert e<mp.mpf('1e-34'),(tag,e); worst=max(worst,e); C[tag]+=1
def bound(tag,a,b):
 assert a<=b+mp.mpf('1e-35'),(tag,a,b); C[tag]+=1
# Exact piecewise polynomial density of sum of m independent U(0,1).
def avg(m,f):
 def density(t,k):
  return sum((-1)**j*comb(m,j)*(t-j)**(m-1) for j in range(k+1))/factorial(m-1)
 return sum(mp.quad(lambda t:density(t,k)*f(t),[k,k+1]) for k in range(m))
for m in range(1,5):
 eq('density normalization',avg(m,lambda t:1),1)
 eq('density first moment',avg(m,lambda t:t),mp.mpf(m)/2)
 for u in map(mp.mpf,['.01','.4','3']):
  eq('Laplace mixture',avg(m,lambda t:mp.exp(-u*t)),(-mp.expm1(-u)/u)**m)
 k=mp.harmonic(m)-mp.euler-sum((-1)**(m+j)*comb(m,j)*j**m*mp.log(j) for j in range(1,m+1))/factorial(m)
 eq('log moment constant',-mp.euler-avg(m,mp.log),k)
 for ep in map(mp.mpf,['.01','.3']):
  for lam in map(mp.mpf,['-.2','2']):
   j=mp.e1(-1j*lam)
   a=avg(m,lambda t:mp.e1(ep*t-1j*lam))
   bound('fixed frequency bound',abs(a-j),m*ep/(2*abs(lam)))
  for xi in map(mp.mpf,['-3','0','.2']):
   a=avg(m,lambda t:mp.e1(ep*(t-1j*xi)))
   L=avg(m,lambda t:mp.log(t-1j*xi))
   # E1 plus log entire core H: for Re w >=0, |H(w)+gamma|<=|w|.
   bound('scaled transition',abs(a+mp.log(ep)+mp.euler+L),ep*(m/2+abs(xi)))
  # Conditional moment model f(r)=(1+r)^-2, primitive (1+r)^-1.
  v=mp.quad(lambda r:(1-(-mp.expm1(-ep*r)/(ep*r))**m)/(1+r)**2,[0,1,1/ep,mp.inf])
  bound('primitive bound beta=1',v,m*ep/2*(1+mp.log(1/ep))+ep)
print(dict(C));print('total',sum(C.values()),'max normalized residual',mp.nstr(worst,14))
