"""Independent finite numerical checks; analytic arguments establish generality."""
import mpmath as mp
from itertools import product
mp.mp.dps = 35
c = 2*mp.pi
n244 = n255 = 0
# Exponential model for the reflected Mellin kernel, not a cusp-form test.
for k, eps, m, T in product((12,18),(-1,1),(0,1,2),(1,2)):
    z=mp.mpf('0.5'); p=k//2+1+m
    tail=mp.quad(lambda y: mp.exp(-c*y)*y**(k//2-1)*mp.log(y)**m*(y**z+eps*(-1)**m*y**(-z)), [T,mp.inf])
    bound=2*mp.exp(-c*T)*sum(mp.factorial(p)/mp.factorial(p-j)*T**(p-j)/c**(j+1) for j in range(p+1))
    assert abs(tail)<=bound
    n244+=1
for eps,m in product((-1,1),range(8)):
    val=(1+eps*(-1)**m)*mp.quad(lambda y: mp.exp(-c*y)*y**5*mp.log(y)**m,[1,mp.inf])
    if eps*(-1)**m==-1: assert val==0
    else: assert val>0
    n244+=1
# Direct convolution of conjugate Poisson kernel and ordinary Poisson kernel.
for a,t,x in product((mp.mpf('0.5'),2),(mp.mpf('0.25'),1),(-2,0,3)):
    got=mp.quad(lambda y: (x-y)/(mp.pi*(t*t+(x-y)**2))*a/(mp.pi*(a*a+y*y)),[-mp.inf,x,0,mp.inf] if x<0 else [-mp.inf,0,x,mp.inf])
    want=x/(mp.pi*((a+t)**2+x*x))
    assert abs(got-want)<mp.mpf('1e-28')
    n255+=1
for j in range(1,101):
    u=mp.mpf(j)/20
    assert 0<1-mp.exp(-u)<u
    assert 0<mp.exp(-u)-1+u<u*u/2
    n255+=2
print(f'I244: {n244}; I255: {n255}; total: {n244+n255}')
