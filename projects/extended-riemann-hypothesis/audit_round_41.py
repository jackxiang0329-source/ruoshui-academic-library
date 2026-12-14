from fractions import Fraction as F
from itertools import product
from math import log, exp, log1p, isclose
from random import Random

rng = Random(41)
counts = dict(weights=0, scalar=0, product=0, diagonal=0, slope=0)
# Local degrees partition the extension degree; the weights sum correctly.
for N in range(1, 13):
    for bits in product(range(2), repeat=N-1):
        parts=[1]
        for cut in bits:
            if cut: parts.append(1)
            else: parts[-1]+=1
        for v in (F(1, 3), F(2, 5), F(1)):
            assert sum(v*F(m,N) for m in parts)==v
            counts['weights']+=1
# Exact rational p-adic norms and tensor coefficient scaling.
for p in (2,3,5,7,11):
    for _ in range(200):
        a=[rng.randint(-50,50) for _ in range(4)]
        b=[rng.randint(-50,50) for _ in range(3)]
        if not any(a) or not any(b): continue
        def val(n):
            if n==0: return 10**6
            k=0
            while n%p==0: n//=p; k+=1
            return k
        va=min(map(val,a)); vb=min(map(val,b))
        assert min(val(x*y) for x in a for y in b)==va+vb
        counts['product']+=1
        for k in range(5):
            assert min(val(p**k*x) for x in a)==va+k
            counts['scalar']+=1
# Diagonal gap bound, monotonicity, and finite product budget.
for p,d,lam in product((2,3,5,7,11),(0.25,0.5,1,2,4),(0.1,0.5,1,2,3)):
    prev=0.0
    for k in range(1,41):
        t=k*lam*log(p)/d
        gap=d*(log(2)-log1p(exp(-t)))
        assert -1e-12<=gap<=d*log(2)+1e-12
        assert gap>=prev-1e-12 and gap<=k*lam*log(p)/2+1e-12
        assert gap<=lam*(k*log(p)+log1p(exp(-2*k*log(p)))/2)+1e-12
        prev=gap
        counts['diagonal']+=1
# Soft-sum correction for a fixed pair of lifts, with the strict initial gap.
for b,W,C in product((0.1,0.5,1,2,4),(0.25,0.5,1,2),(0.5,1,2,4)):
    for k in range(1,31):
        a=b/(4*C*k)
        gap=a*W*log1p(exp(-b/(2*a*W)))
        assert 0<=gap/a<=W*exp(-b/(2*a*W))+1e-15
        counts['slope']+=1
print(counts, 'total:',sum(counts.values()))
