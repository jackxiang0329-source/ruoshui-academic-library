"""Noninteger critical expansions and pole collision: polynomial density models."""
import mpmath as mp
from itertools import product
mp.mp.dps=60


def Z(nu, c, s):
    return sum(v/(nu+n-s) for n,v in enumerate(c))


def frac(nu,p,n,v,t):
    a=nu+n
    return v*mp.gamma(a)*mp.gamma(p-a)/mp.gamma(p)*t**(a-p)


def reg(nu,p,c,j,t):
    return (-1)**j*mp.rf(p,j)/mp.factorial(j)*Z(nu,c,p+j)*t**j


quad=collision=0
for nu,delta,sign,t in product((mp.mpf('0.5'),mp.mpf('1.5'),mp.mpf('2.5')),(mp.mpf('0.3'),mp.mpf('1.7'),mp.mpf('-0.3'),mp.mpf('-1.3')),(1,-1),(mp.mpf('0.01'),mp.mpf('0.001'))):
    p=nu+delta
    if p<=0: continue
    c=[mp.mpf(sign)**n/(n+1) for n in range(8)]
    actual=mp.quad(lambda u: 2*u**int(2*nu-1)*sum(v*u**(2*n) for n,v in enumerate(c))/(t+u*u)**p,[0,mp.sqrt(t),1])
    N=int(mp.floor(delta)); theta=delta-N
    dist=min(theta,1-theta)
    for M in (0,1,2,3):
        # Supercritical: j<=M, n<=N+M. Subcritical: j<=M+L, n<=M.
        J=M+max(0,-N); K=M+max(0,N)
        approx=sum(frac(nu,p,n,c[n],t) for n in range(K+1))+sum(reg(nu,p,c,j,t) for j in range(J+1))
        # Exact monomial tail expansion for q in [0,1], |t|<1.
        ratio=t*(1+max(p-1,0)/(J+2))
        bound=sum(abs(frac(nu,p,n,c[n],t)) for n in range(K+1,len(c)))+sum(map(abs,c))/dist*mp.rf(p,J+1)/mp.factorial(J+1)*t**(J+1)/(1-ratio)
        assert abs(actual-approx)<=bound, (nu,delta,sign,t,M,actual-approx,bound)
        quad+=1

for nu,N,j,sign,t in product((mp.mpf('0.5'),mp.mpf('1.5'),mp.mpf('2.5')),(0,2),(0,1,2,3),(1,-1),(mp.mpf('0.01'),mp.mpf('0.3'))):
    c=[mp.mpf(sign)**n/(n+1) for n in range(8)]
    p0=nu+N; k=N+j
    F=sum(v/(n-k) for n,v in enumerate(c) if n!=k)
    expected=(-1)**j*mp.rf(p0,j)/mp.factorial(j)*t**j*(F+c[k]*(mp.log(1/t)+mp.harmonic(j)-mp.digamma(p0+j)-mp.euler))
    for direction in (-1,1):
        eps=direction*mp.mpf('1e-12'); p=p0+eps
        pair=frac(nu,p,k,c[k],t)+reg(nu,p,c,j,t)
        assert abs(pair-expected)<mp.mpf('1e-8')*(1+abs(expected)), (nu,N,j,sign,t,direction,pair,expected)
        collision+=1
print(f'Noninteger direct quadrature: {quad}; paired-pole limits: {collision}; total: {quad+collision}')
