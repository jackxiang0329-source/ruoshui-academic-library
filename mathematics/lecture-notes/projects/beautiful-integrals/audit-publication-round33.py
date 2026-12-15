"""Exact radial Poisson response and Chebyshev energy tail checks."""
from fractions import Fraction as F
radial=energy=0
for k in range(41):
    # Delta(r^(2k+2))=(2k+2)^2 r^(2k) in dimension two.
    assert F((2*k+2)**2,4*(k+1)**2)==1
    # Divide total area integral by pi; t=r^2.
    assert F(1,4*(k+1)**2)*(1-F(1,k+2))==F(1,4*(k+1)*(k+2))
    radial+=2
for N in range(1,25):
    for j in range(1,26):
        a=[F((n*j)%13-6, j+1) for n in range(1,N+8)]
        E=sum(x*x/F(2*n) for n,x in enumerate(a,1)); EN=sum(x*x/F(2*n) for n,x in enumerate(a[:N],1)); norm=sum(x*x/2 for x in a[N:]);assert 0<=E-EN<=norm/(N+1)
        energy+=1
    assert F(1,2*(N+1))==F(1,2)/(N+1)
    energy+=1
print(f'radial exact assertions: {radial}; spectral tail assertions: {energy}')
