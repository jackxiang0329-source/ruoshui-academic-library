"""Round 36: finite Cantor moments and independent numerical log-integral tails."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
import mpmath as mp
exact = 0
for r in (F(1,5), F(1,4), F(1,3), F(2,5), F(3,7)):
    M = [F(1)]
    for k in range(1,7):
        M.append(sum(comb(2*k,2*j)*r**(2*j)*(1-r)**(2*k-2*j)*M[j] for j in range(k))/(2*(1-r**(2*k))))
    finite = [F(1)] + [F(0)]*6
    mass = {F(0): F(1)}
    for N in range(1,7):
        step=(1-r)*r**(N-1)
        new=defaultdict(F)
        for x,w in mass.items():
            for j,p in ((-1,F(1,4)),(0,F(1,2)),(1,F(1,4))):
                new[x+j*step]+=w*p
        mass=new
        assert sum(mass.values())==1
        exact+=1
        updated=[sum(comb(2*k,2*j)*r**(2*j)*(1-r)**(2*k-2*j)*finite[j]*(F(1) if j==k else F(1,2)) for j in range(k+1)) for k in range(7)]
        for k in range(1,7):
            direct=sum(w*x**(2*k) for x,w in mass.items())
            assert direct==updated[k]
            assert abs(M[k]-direct)<=2*k*r**N
            exact+=2
        finite=updated
mp.mp.dps=40
numeric=0
for p in map(mp.mpf,['1.25','1.5','2','3','4.5']):
    for R in map(mp.mpf,['0.25','1','5','20']):
        # u=R/x**(1/(p-1)) removes the integrable endpoint power.
        def integrand(x):
            if x==0: return R**(1-p)/(p-1)
            z=x**(1/(p-1))/R
            return R**(1-p)/(p-1)*(mp.log1p(z)/z)**p
        tail=mp.quad(integrand,[0,1])
        assert (R+1)**(1-p)/(p-1)<tail<R**(1-p)/(p-1)
        numeric+=1
print(f'I869 exact rational assertions: {exact}; I829 independent numerical tail assertions: {numeric}')
