from collections import Counter
from math import comb, factorial
import mpmath as mp
mp.mp.dps=45
C=Counter(); worst=mp.mpf(0)
def eq(tag,a,b):
 global worst
 e=abs(a-b)/max(1,abs(b)); assert e<mp.mpf('1e-36'),(tag,e); worst=max(worst,e); C[tag]+=1
def bound(tag,a,b):
 assert a<=b+mp.mpf('1e-36'),(tag,a,b); C[tag]+=1
def avg(m,f):
 return sum(mp.quad(lambda t:sum((-1)**j*comb(m,j)*(t-j)**(m-1) for j in range(k+1))*f(t)/factorial(m-1),[k,k+1]) for k in range(m))
def L(m,x): return avg(m,lambda t:mp.log(t-1j*x))
def closed(m,x):
 def G(z): return z**m*(mp.log(z)-mp.harmonic(m))/factorial(m) if z else 0
 return sum((-1)**(m-j)*comb(m,j)*G(j-1j*x) for j in range(m+1))
for m in range(1,5):
 for x in map(mp.mpf,['-2','0','.3','5']): eq('log finite difference',closed(m,x),L(m,x))
 for x in map(mp.mpf,['-2','.4','8']):
  l=L(m,x); z=-1j*x
  for n in range(1,4):
   p=mp.log(z)+sum((-1)**(k+1)*avg(m,lambda t:t**k)/(k*z**k) for k in range(1,n+1))
   bound('large scale remainder',abs(l-p),avg(m,lambda t:t**(n+1))/((n+1)*abs(x)**(n+1)))
 for ep in map(mp.mpf,['.001','.05']):
  for al in map(mp.mpf,['.4','1','1.7']):
   a=mp.mpf('1.3'); lam=a*ep**al; x=lam/ep
   A=avg(m,lambda t:mp.e1(ep*t-1j*lam))
   if al<1:
    p=al*mp.log(1/ep)-mp.euler-mp.log(-1j*a)
    b=m*ep/(2*lam)+lam+m*ep/2
   elif al==1:
    p=mp.log(1/ep)-mp.euler-L(m,a); b=ep*(m/2+a)
   else:
    p=mp.log(1/ep)-mp.euler-L(m,0)
    b=x*(2+mp.pi/2+mp.log(1/x))+ep*(m/2+x)
   bound('power scale error',abs(A-p),b)
 for ep in map(mp.mpf,['.001','.03']):
  x=mp.mpf('.7'); y=mp.mpf('1.4')
  v=avg(m,lambda t:mp.e1(ep*(t-1j*x))-mp.e1(ep*(t-1j*y)))
  p=-L(m,x)+L(m,y)-1j*ep*(x-y)
  b=ep**2*((m+x)**2+(m+y)**2)/4
  bound('cancelled linear correction',abs(v-p),b)
print(dict(C));print('total',sum(C.values()),'max normalized residual',mp.nstr(worst,14))
