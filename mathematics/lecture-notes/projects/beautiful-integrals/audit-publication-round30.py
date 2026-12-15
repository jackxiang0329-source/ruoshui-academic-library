"""Finite exact Dixon checks and independent scalar beta log-moment quadrature."""
from math import comb, factorial
from itertools import product
import mpmath as mp

def bc(n,k):
    return comb(n,k) if 0 <= k <= n else 0

exact=0
for a,b,c in product(range(9),repeat=3):
    lhs=sum((-1 if k%2 else 1)*bc(a+b,a+k)*bc(b+c,b+k)*bc(c+a,c+k) for k in range(-max(a,b,c),max(a,b,c)+1))
    assert lhs==factorial(a+b+c)//(factorial(a)*factorial(b)*factorial(c)),(a,b,c)
    exact+=1
mp.mp.dps=40
quad=0
for a,b in product(range(1,5),repeat=2):
    B=mp.beta(a,b)
    def E(i,j):
        return mp.quad(lambda x: x**(a-1)*(1-x)**(b-1)*mp.log(x)**i*mp.log1p(-x)**j,[0,mp.mpf('0.5'),1])/B
    x,y=E(1,0),E(0,1)
    xx,xy,yy=E(2,0)-x*x,E(1,1)-x*y,E(0,2)-y*y
    t=mp.polygamma(1,a+b)
    for left,right in [(xx,mp.polygamma(1,a)-t),(xy,-t),(yy,mp.polygamma(1,b)-t)]:
        assert abs(left-right)<mp.mpf('1e-30'),(a,b,left,right)
        quad+=1
    assert xx*yy-xy**2>0 and xy<0
    quad+=1
print(f'I124 exact finite assertions: {exact}; I201 scalar numerical assertions: {quad}')
