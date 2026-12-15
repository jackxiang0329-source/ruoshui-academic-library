"""Finite exact checks of normalized Barnes moments; independent numerical quadrature."""
from fractions import Fraction as F
from itertools import product
from math import prod
import mpmath as mp

def rise(x,n):
    return prod(x+j for j in range(n))

exact=0
for i,j in product(range(1,25),repeat=2):
    a,b=F(i,4),F(j,4)
    S=2*(a+b)
    R=lambda k: rise(2*a,2*k)*rise(a+b,k)**2/rise(S,2*k)
    v=a*b/(S+1)
    w=a*b*(3*a*b+a+b)/((S+1)*(S+3))
    assert R(1)==a*a+v
    assert R(2)==a*a*(a+1)**2+(a*a+(a+1)**2)*v+w
    assert w>v*v>0
    exact+=3
mp.mp.dps=35
numeric=0
for a,b in product([mp.mpf('0.5'),mp.mpf('1'),mp.mpf('1.5')],repeat=2):
    def W(t): return abs(mp.gamma(a+1j*t)*mp.gamma(b+1j*t))**2
    z=2*mp.quad(W,[0,1,4,mp.inf]); S=2*(a+b)
    for k,value in [(2,a*b/(S+1)),(4,a*b*(3*a*b+a+b)/((S+1)*(S+3)))]:
        actual=2*mp.quad(lambda t:t**k*W(t),[0,1,4,mp.inf])/z
        assert abs(actual-value)<mp.mpf('1e-27'),(a,b,k,actual,value)
        numeric+=1
print(f'Exact rational assertions: {exact}; independent numerical assertions: {numeric}')
