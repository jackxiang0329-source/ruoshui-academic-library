"""All-order critical expansions: exact integer and direct half-integer models."""
from fractions import Fraction as F
from math import comb, factorial
from collections import defaultdict
import mpmath as mp


def binom_int(e, j):
    out = F(1)
    for i in range(j):
        out *= F(e-i, i+1)
    return out


def harmonic(j):
    return sum((F(1,k) for k in range(1,j+1)), F(0))


def exact_coeffs(nu, p, coeff, M):
    regular, logs = defaultdict(F), defaultdict(F)
    for n, cn in enumerate(coeff):
        a = nu+n-1
        for j in range(a+1):
            k = a-j
            weight = cn*comb(a,j)*(-1)**k
            e = j-p+1
            if e == 0:
                if k <= M:
                    logs[k] += weight
                for l in range(1, M+1-k):
                    regular[k+l] += weight*F((-1)**(l+1),l)
            else:
                if k+e <= M:
                    regular[k+e] -= weight/e
                for l in range(0, M+1-k):
                    regular[k+l] += weight*binom_int(e,l)/e
    return {k:v for k,v in regular.items() if v}, {k:v for k,v in logs.items() if v}


def finite_constant(nu, N, coeff):
    return sum((c/F(n-N) for n,c in enumerate(coeff) if n != N), F(0))-coeff[N]*harmonic(nu+N-1)


exact=0
for nu in range(1,6):
    for N in range(7):
        for kind in range(3):
            coeff=[F(1) if kind==0 else F((-1)**n,n+1) if kind==1 else F(n+1,2**n) for n in range(N+7)]
            p=nu+N
            for M in range(4):
                got, logs=exact_coeffs(nu,p,coeff,M)
                expected={n-N:coeff[n]*F(factorial(nu+n-1)*factorial(N-n-1),factorial(p-1)) for n in range(N)}
                expected_logs={}
                for j in range(M+1):
                    factor=(-1)**j*F(comb(p+j-1,j))
                    expected[j]=factor*(finite_constant(nu,N+j,coeff)+harmonic(j)*coeff[N+j])
                    expected_logs[j]=factor*coeff[N+j]
                assert got=={k:v for k,v in expected.items() if v}, (nu,N,kind,M,got,expected)
                assert logs==expected_logs, (nu,N,kind,M,logs,expected_logs)
                exact+=2

mp.mp.dps=50
numeric=0
for nu in (mp.mpf('0.5'),mp.mpf('1.5'),mp.mpf('2.5')):
    for N in (0,2):
        p=nu+N
        for sign in (1,-1):
            coeff=[mp.mpf(sign)**n/(n+1) for n in range(N+6)]
            def C(K):
                return sum(c/(n-K) for n,c in enumerate(coeff) if n!=K)-coeff[K]*(mp.digamma(nu+K)+mp.euler)
            for t in (mp.mpf('0.01'),mp.mpf('0.001')):
                # q=u^2 removes the half-integer endpoint singularity.
                actual=mp.quad(lambda u: 2*u**int(2*nu-1)*sum(c*u**(2*n) for n,c in enumerate(coeff))/(t+u*u)**p,[0,mp.sqrt(t),1])
                S=sum(coeff[n]*mp.beta(nu+n,N-n)*t**(n-N) for n in range(N))
                for M in (1,2,3):
                    approx=S+sum((-1)**j*mp.rf(p,j)/mp.factorial(j)*t**j*(coeff[N+j]*mp.log(1/t)+C(N+j)+mp.harmonic(j)*coeff[N+j]) for j in range(M+1))
                    K=N+M; P=p+M
                    A=sum(abs(c) for c in coeff[K+1:])
                    B=sum(abs(coeff[n])*P/(K-n+1) for n in range(K))+abs(coeff[K])*(1+abs(P-1)*max(1,mp.mpf(2)**(2-P)))
                    bound=mp.rf(p,M)*t**(M+1)/mp.factorial(M+1)*(A+B+A*P*(mp.log(1/t)+mp.harmonic(M+1)-1))
                    assert abs(actual-approx)<=bound, (nu,N,sign,t,M,actual-approx,bound)
                    numeric+=1
print(f'Integer coefficient-map assertions: {exact}; half-integer direct quadrature assertions: {numeric}; total: {exact+numeric}')
