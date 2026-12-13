from collections import Counter
from fractions import Fraction as F
from math import factorial
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def ck(kind,x,y):
    global worst
    e=abs(x-y)/max(1,abs(y)); assert e<m.mpf('1e-27'),(kind,e)
    worst=max(worst,e); checks[kind]+=1

def ak(k):
    v=F(1)
    for j in range(1,k+1):v*=F(-(2*j-1)**2,8*j)
    return v

def mpf(v):return m.mpf(v.numerator)/v.denominator
for M in (2,3,5,7):
    e=M+(M%2); o=M+1-(M%2)
    for a in map(m.mpf,['.75','2']):
        for r in (4,17):
            x=a*r; theta=x-m.pi/4
            v=sum(mpf(ak(k))/x**k*((-1)**(k//2)*m.cos(theta) if k%2==0 else -(-1)**(k//2)*m.sin(theta)) for k in range(M))
            bound=abs(mpf(ak(e)))/x**e+abs(mpf(ak(o)))/x**o
            assert abs(m.sqrt(m.pi*x/2)*m.besselj(0,x)-v)<=bound
            checks['Bessel remainder']+=1
# Tail recurrence using convergent Laplace representation for p>=1.
for p in (1,2,3):
    for x in map(m.mpf,['.01','1','4']):
        def J(q):return m.exp(1j*x)*m.quad(lambda t:t**q*m.exp(-t)/(t-1j*x),[0,1,m.inf])/m.factorial(q)
        ck('tail recurrence',p*J(p),m.exp(1j*x)+1j*x*J(p-1))
# Chebyshev evaluation matrix exact discrete orthogonality.
for N in (4,7):
    for j in range(N):
        for k in range(j,N):
            val=sum(m.cos(j*(i+m.mpf('.5'))*m.pi/N)*m.cos(k*(i+m.mpf('.5'))*m.pi/N) for i in range(N))
            ck('Chebyshev orthogonality',val,N if j==k==0 else (m.mpf(N)/2 if j==k else 0))
# Rational model with poles at z=2 and z=0,-1.
for z in map(m.mpf,['.2','.7','1.5']):
    T=m.mpf(3)
    num=m.quad(lambda u:4*u**(7-4*z),[0,1])+m.quad(lambda r:(2/r+3/r**2)*r**(-z),[1,T])+2*T**(-z)/z+3*T**(-z-1)/(z+1)
    ck('Mellin model',num,1/(2-z)+2/z+3/(z+1))
print(dict(checks));print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,12))
