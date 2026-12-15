"""Uniform near-critical remainder on the actual 1D lattice; exact grid-rounding checks."""
from itertools import product
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=65
nu=mp.mpf('0.5')

def c(a,n):
    return mp.binomial(2*n,n)/4**n/(mp.pi*mp.sqrt(4*a)*(4*a)**n)

def Z(a,s):
    return (4*a)**(-s)*mp.gamma(nu-s)*mp.rgamma(1-s)/mp.sqrt(mp.pi)

def finite(a,k):
    return c(a,k)*(mp.digamma(k+1)-mp.digamma(nu-k)+mp.log(4*a))

def approx(a,N,M,t,e):
    p0=nu+N; p=p0+e; K=N+M
    def b(n):
        return c(a,n)*mp.gamma(nu+n)*mp.gamma(p-nu-n)/mp.gamma(p)*t**(nu+n-p)
    def D(j):
        return (-1)**j*mp.rf(p,j)/mp.factorial(j)
    out=sum(b(n) for n in range(N))
    for j in range(M+1):
        k=N+j
        if e:
            out+=b(k)+D(j)*Z(a,p+j)*t**j
        else:
            out+=D(j)*t**j*(finite(a,k)+c(a,k)*(mp.log(1/t)+mp.harmonic(j)-mp.euler-mp.digamma(p+j)))
    return out

def bound(a,N,M,t,e):
    p=nu+N+e; K=N+M
    A=[mp.rf(p,j)/mp.factorial(j) for j in range(M+2)]
    C=c(a,K+1)/(1-1/(4*a))
    low=C*(1+sum(A[:M+1]))*t**(M+1-e)/(1-e)
    high=C*A[-1]*t**(M+1)*mp.log(1/t)*max(1,t**(-e))
    outer=A[-1]*t**(M+1)*(1+sum(c(a,n)/(p+M+1-nu-n) for n in range(K+1)))
    return low+high+outer

lattice=0
for a0,N,M,t,e0 in product((1,2),(0,1),(0,1,2),(mp.mpf('0.01'),mp.mpf('0.0001')),('-0.2','0','0.2','scaled-','scaled+')):
    a=mp.mpf(a0)
    e=mp.mpf('-0.4' if e0=='scaled-' else '0.4')/mp.log(1/t) if e0.startswith('scaled') else mp.mpf(e0)
    p=nu+N+e
    actual=2/mp.pi*mp.quad(lambda x:(t+4*a*mp.sin(x)**2)**(-p),[0,mp.sqrt(t/(4*a)),mp.pi/4,mp.pi/2])
    ap=approx(a,N,M,t,e); bd=bound(a,N,M,t,e)
    assert abs(actual-ap)<=bd, (a,N,M,t,e,actual-ap,bd)
    lattice+=1
# Grid rounding conditional second moment and quadratic interpolation gap.
grid=0
for N in range(1,21):
    h=F(1,N)
    for j in range(N):
        a=j*h; b=a+h
        for r in range(11):
            x=a+h*F(r,10); w=(x-a)/h
            cost=(1-w)*(x-a)**2+w*(b-x)**2
            assert cost==(x-a)*(b-x)<=h*h/4
            assert (1-w)*a*a+w*b*b-x*x==cost
            grid+=2
print(f'Actual 1D lattice quadrature: {lattice}; exact grid-rounding assertions: {grid}; total: {lattice+grid}')
