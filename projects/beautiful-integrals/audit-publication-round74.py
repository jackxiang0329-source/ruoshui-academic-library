"""Exact certificates for moment-matched Fourier truncation (I517/I1000)."""
from fractions import Fraction as F
from math import factorial, prod


def exp_poly(z, degree=64):
    """Real and imaginary parts of the exponential Taylor polynomial."""
    r, i, term = F(1), F(0), F(1)
    for k in range(1, degree+1):
        term *= z/k
        if k % 4 == 0:
            r += term
        elif k % 4 == 1:
            i += term
        elif k % 4 == 2:
            r -= term
        else:
            i -= term
    return r, i


checks = 0
for n in range(7):
    for a,b in ((F(0),F(1)),(F(-2),F(1)),(F(4),F(6))):
        c, R = (a+b)/2, (b-a)/2
        for power in (1,2,3):
            x = [a+(b-a)*F(j,n+1)**power for j in range(n+2)]
            w = [1/prod(y-z for z in x if z!=y) for y in x]
            assert sum(w)==0
            checks += 1
            mass = sum(v for v in w if v>0)
            for mixture in (F(1),F(1,2),F(1,4)):
                p = [mixture*max(v,0)/mass for v in w]
                q = [mixture*max(-v,0)/mass for v in w]
                p[0] += 1-mixture
                q[0] += 1-mixture
                assert sum(p)==sum(q)==1 and min(p+q)>=0
                checks += 1
                d = [u-v for u,v in zip(p,q)]
                for k in range(n+1):
                    assert sum(v*(y-c)**k for v,y in zip(d,x))==0
                    checks += 1
                cumul, W = F(0), F(0)
                for j in range(len(x)-1):
                    cumul += d[j]
                    W += abs(cumul)*(x[j+1]-x[j])
                assert 0<W<=2*R
                checks += 1
                for t in (F(1,8),F(1,2),F(1),F(2),F(4)):
                    z = [exp_poly(t*(y-c)) for y in x]
                    real = sum(v*u[0] for v,u in zip(d,z))
                    imag = sum(v*u[1] for v,u in zip(d,z))
                    error = 2*(t*R)**65/factorial(65)
                    bound = W*R**n*t**(n+1)/factorial(n)
                    # Exact rational certificate: |phi difference| <= |Taylor difference|+error.
                    assert bound>=error and real*real+imag*imag<=(bound-error)**2
                    checks += 1
print(f'Moment-matched Fourier: {checks} exact rational assertions passed')
