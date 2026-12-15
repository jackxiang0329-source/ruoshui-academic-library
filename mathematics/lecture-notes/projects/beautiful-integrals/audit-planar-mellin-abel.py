from collections import Counter
from math import comb, factorial
import mpmath as m
m.mp.dps=55
C=Counter(); worst=m.mpf(0)
def eq(tag,a,b):
 global worst
 e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-45'),(tag,e)
 worst=max(worst,e); C[tag]+=1
def bound(tag,a,b):
 assert a<=b+m.mpf('1e-45'),(tag,a,b); C[tag]+=1
for z in map(m.mpf,['0.01','0.2','0.49']):
 for w in [m.mpf('.001'),m.mpf('.5'),m.mpc('.03','.1'),m.mpc('.04','-.3')]:
  # Substitute v=t^(1/(1-z)) in the convergent remainder.
  a=1/(1-z)
  r=a*m.quad(lambda t: -m.expm1(-w*t**a)/t**a,[0,1])
  k=m.expint(1+z,w)
  eq('fractional kernel',k,1/z+m.gamma(-z)*w**z+r)
  bound('fractional remainder',abs(r),abs(w)/(1-z))
  # Taylor constant is bounded by the integral of |log t|^2 (t^-1/2+1)e^-t.
  g2=m.quad(lambda t: t**(-m.mpf('.5'))*m.log(t)**2,[0,1])+m.quad(lambda t:m.exp(-t)*m.log(t)**2,[1,m.inf])
  bound('joint critical estimate',abs(k-(1-w**z)/z+m.euler*w**z),g2*z/2+abs(w)/(1-z))
for sig in map(m.mpf,['.1','.4','.8']):
 for ep in map(m.mpf,['.001','.1','.7']):
  for z in [-sig,0,sig]:
   # Model R(r)=r below 1 and r^-2 above 1.
   low=m.quad(lambda r:-m.expm1(-ep*r)*r**(1-z),[0,1])
   tail=1/(1+z)-m.expint(2+z,ep)
   b=ep/(3-sig)+ep*(ep**(-sig)-1)/sig+ep**(1-sig)/(1-sig)
   bound('uniform Mellin residual',low+tail,b)
for k in range(1,7):
 coeff=[(-1)**(k+j)*comb(k,j)*j**k for j in range(1,k+1)]
 assert sum(coeff)==factorial(k); C['exact finite sum']+=1
 kap=m.harmonic(k)-m.euler-sum(c*m.log(j) for j,c in enumerate(coeff,1))/factorial(k)
 g=lambda u:(-m.expm1(-u)/u)**k if u else m.mpf(1)
 # Stable split, omit near zero using analytic first-order control in numerical check.
 e=m.mpf('1e-14')
 v=m.quad(lambda u:(g(u)-1)/u,[e,1])+m.quad(lambda u:(-m.expm1(-u))**k/u**(k+1),[1,m.inf])
 bound('filter constant',abs(v-kap),k*e/2)
 for ep in map(m.mpf,['.001','.04','.3']):
  q=m.quad(lambda u:(-m.expm1(-u))**k/u**(k+1),[ep,1,m.inf])
  bound('filter asymptotic error',abs(q+m.log(ep)-kap),k*ep/2)
print(dict(C)); print('total',sum(C.values()),'max relative residual',m.nstr(worst,14))
