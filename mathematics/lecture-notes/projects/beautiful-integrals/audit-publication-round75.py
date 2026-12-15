"""Exact finite spectral certificates for Brownian bridge and Green resolvent."""
from fractions import Fraction as F
from math import prod

checks = 0
# For x in [0,1), x <= -log(1-x) <= x/(1-x).
# Partial sums are rational lower bounds for the log; the geometric
# remainder bounds the omitted terms without evaluating logarithms.
for z in (F(0), F(1,100), F(1,4), F(1,2), F(9,10), F(999,1000), F(1)):
    for N in range(1, 11):
        for M in (N+1, N+3, 2*N+10):
            xs = [z/n**2 for n in range(N+1, M+1)]
            lower = sum(xs)
            upper = sum(x/(1-x) for x in xs)
            partial = sum(sum(x**j/j for j in range(1, 7)) for x in xs)
            remainder = sum(x**7/(7*(1-x)) for x in xs)
            bound = z/(N*(1-z/F((N+1)**2)))
            assert lower <= partial <= partial+remainder <= upper <= bound
            checks += 1
# At the critical parameter the higher-mode product telescopes.
for M in range(2, 101):
    assert prod(1-F(1,n*n) for n in range(2,M+1)) == F(M+1,2*M)
    checks += 1
# Normalized eigenvalues n^2 (v is measured in units of the first eigenvalue).
# The weights at a=L/2 are exactly proportional to the odd-mode indicator.
for v in (F(-99,100), F(-3,4), F(-1,2), F(0), F(1,2), F(2), F(20)):
    for M in (3,5,8,12):
        for weights in ([F(n%2) for n in range(1,M+1)], [F(0)]*M,
                        [F(1)] + [F(0)]*(M-1), [F(n%3,3) for n in range(1,M+1)]):
            r = [1/(n*n+v) for n in range(1,M+1)]
            for k in range(5):
                b = [w*u**(k+1) for w,u in zip(weights,r)]
                mk = sum(b)
                mk1 = sum(w*u for w,u in zip(b,r))
                mk2 = sum(w*u*u for w,u in zip(b,r))
                gap = sum(b[i]*b[j]*(r[i]-r[j])**2 for i in range(M) for j in range(i+1,M))
                assert mk*mk2-mk1**2 == gap
                assert (gap > 0) == (sum(w>0 for w in weights)>=2)
                checks += 2
# A bounded remainder after removing the simple first spectral pole.
for v in (F(-999,1000), F(-99,100), F(-9,10), F(-1,2), F(0)):
    for k in range(5):
        for M in (3,8,16):
            remainder = sum(F(n%2)/(n*n+v)**(k+1) for n in range(2,M+1))
            # n^2-1 >= n(n-1); sum_{n>=2} 1/[n(n-1)] = 1.
            assert 0 <= remainder <= 1
            checks += 1
print(f'Spectral boundary and truncation: {checks} exact assertions passed')
