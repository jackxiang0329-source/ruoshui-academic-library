"""Exact Laurent/log coefficients for polynomial spectral-density models.
Model support [0,1], integer nu; not a lattice-density numerical integration.
"""
from fractions import Fraction as F
from math import comb, factorial
from collections import defaultdict


def binom_int(e, j):
    out = F(1)
    for i in range(j):
        out *= F(e-i, i+1)
    return out


def exact_coeffs(nu, p, coeff):
    """Integrate q**a/(q+t)**p after u=q+t; keep t powers <=1."""
    regular, logs = defaultdict(F), defaultdict(F)
    for n, cn in enumerate(coeff):
        a = nu+n-1
        for j in range(a+1):
            k = a-j
            weight = cn*comb(a,j)*(-1)**k
            e = j-p+1
            if e == 0:
                if k <= 1:
                    logs[k] += weight
                for l in range(1, 2-k):
                    regular[k+l] += weight*F((-1)**(l+1),l)
            else:
                if k+e <= 1:
                    regular[k+e] -= weight/e
                for l in range(0, 2-k):
                    regular[k+l] += weight*binom_int(e,l)/e
    return {k:v for k,v in regular.items() if v}, {k:v for k,v in logs.items() if v}


def finite_constant(nu, N, coeff):
    p = nu+N
    return sum((c/F(n-N) for n,c in enumerate(coeff) if n != N), F(0)) - coeff[N]*sum((F(1,j) for j in range(1,p)), F(0))


checks=cases=0
for nu in range(1,6):
    for N in range(7):
        for kind in range(3):
            coeff = [F(1) if kind==0 else F((-1)**n,n+1) if kind==1 else F(n+1,2**n) for n in range(N+4)]
            p=nu+N
            got, log = exact_coeffs(nu,p,coeff)
            expected = {n-N: coeff[n]*F(factorial(nu+n-1)*factorial(N-n-1),factorial(p-1)) for n in range(N)}
            expected[0]=finite_constant(nu,N,coeff)
            expected[1]=-p*(coeff[N+1]+finite_constant(nu,N+1,coeff))
            expected={k:v for k,v in expected.items() if v}
            assert got==expected, (nu,N,kind,got,expected)
            assert log=={0:coeff[N],1:-p*coeff[N+1]}, (nu,N,kind,log)
            checks+=2
            cases+=1
print(f'I851/I853: {cases} exact polynomial models, {checks} coefficient-map assertions passed')
