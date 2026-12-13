from collections import Counter
from fractions import Fraction as F
from math import comb
import mpmath as m
m.mp.dps=40
checks=Counter(); worst=m.mpf(0)
def check(kind,x,y):
    global worst
    err=abs(x-y)/max(1,abs(y)); assert err<m.mpf('1e-28'),(kind,err)
    worst=max(worst,err);checks[kind]+=1
# Log-weighted complex transition: exact convergent exponential series.
for T in (3,10):
    T=m.mpf(T)
    for u in map(m.mpf,['-2','.3','4']):
        for q in (0,1,2):
            actual=m.quad(lambda r:m.log(r)**q*m.exp(1j*u*r/T)/r,[1,T])
            def H(z,j):return m.fsum((1j*z)**k*(-1)**j/(m.factorial(k)*k**(j+1))*m.factorial(j) for k in range(1,100))
            expected=m.log(T)**(q+1)/(q+1)+sum(comb(q,j)*m.log(T)**(q-j)*H(u,j) for j in range(q+1))-H(u/T,q)
            check('log resonance identity',actual,expected)
# Minimum norm weights; rational example with log-uniform kernel.
x=[-2,-1,0,1,2]
# Solve constraints exactly using symmetry: w_i = A+B*x_i^2.
B=(F(-1,3)-F(2))/(34-20);A=(1-10*B)/5
w=[A+B*t*t for t in x]
for j in range(3):
    assert sum(v*t**j for v,t in zip(w,x))==[1,0,F(-1,3)][j];checks['exact minimum-norm constraints']+=1
for z in ([1,-4,6,-4,1],[1,-2,0,2,-1]):
    assert all(sum(v*t**j for v,t in zip(z,x))==0 for j in range(3))
    assert sum(v*t for v,t in zip(w,z))==0;checks['exact nullspace orthogonality']+=1
# Critical second order models: change variable v=log u.
for U in (10,100,1000):
    U=m.mpf(U)
    check('nested-log primitive',m.quad(lambda v:m.log(v),[1,U]),U*(m.log(U)-1)+1)
    check('nested-log tail',m.quad(lambda v:-m.log(v),[0,1/U]),(m.log(U)+1)/U)
# Two-term Bessel product expansion: scaled residual must remain bounded.
for lengths in [(1,1,1,1,1),(1,2,3,4,5),(1,1,2,3,5)]:
    for r in (20,40,80):
        r=m.mpf(r);c=[m.cos(a*r-m.pi/4) for a in lengths];s=[m.sin(a*r-m.pi/4) for a in lengths]
        Q=m.fprod(c); V=sum(s[j]/(8*a)*m.fprod(c[i] for i in range(len(c)) if i!=j) for j,a in enumerate(lengths))
        exact=m.fprod(m.sqrt(m.pi*a*r/2)*m.besselj(0,a*r) for a in lengths)**2
        b=[m.mpf(1)/(8*a) for a in lengths];d=[m.mpf(9)/(128*a*a)+m.mpf(225)/(3072*a**3) for a in lengths]
        bound=m.fprod((1+bi+di)**2 for bi,di in zip(b,d))-1-2*sum(b)
        assert abs(exact-Q**2-2*Q*V/r)*r*r<=bound;checks['Bessel two-term residual']+=1
print(dict(checks));print('total',sum(checks.values()),'max scaled identity error',m.nstr(worst,12))
