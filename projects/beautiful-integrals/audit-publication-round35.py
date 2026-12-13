"""Exact finite checks for I783 exponential spectral tail and I808 paired tails."""
from fractions import Fraction as F
spectral=paired=0
for N in range(1,31):
    b=F(1,2*(N+1)**2);v=F(1,12*N**3)
    c=[F(1,2*k*k) for k in range(N+1,N+31)]
    assert max(c)==b and sum(x*x for x in c)<v
    spectral+=1
    for j in range(1,9):
        t=F(j,9)/b
        # finite Taylor polynomial of -log(1-t*c)-t*c
        actual=sum(sum((t*x)**k/k for k in range(2,9)) for x in c)
        assert actual<=t*t*v/(2*(1-b*t))
        spectral+=1
for m in range(1,21):
    for n in range(2,9):
        K=m+40
        partial=sum(F(1,(2*j-1)**n)-F(1,(2*j)**n) for j in range(m+1,K+1))
        # finite upper/lower enclosures, with analytic bound on omitted tail
        assert partial+F(1,2*(2*K+1)**n)>F(1,2*(2*m+1)**n)
        assert partial+F(1,2*(2*K)**n)<F(1,2*(2*m)**n)
        paired+=2
print(f'I783 finite spectral checks: {spectral}; I808 exact paired-tail checks: {paired}')
