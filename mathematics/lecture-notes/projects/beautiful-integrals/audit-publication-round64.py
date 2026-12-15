"""Exact discrete checks of weighted duality and expected-shortfall certificates."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement

weighted = 0
for D in product(range(-2,3), repeat=3):
    for w in product(range(1,4), repeat=3):
        for q in (2,3,4):
            B = sum(F(abs(d)**q, v**(q-1)) for d,v in zip(D,w))
            # Derivative of unnormalized extremizer; p=q/(q-1).
            h = [-F((1 if d>=0 else -1)*abs(d)**(q-1),v**(q-1)) for d,v in zip(D,w)]
            assert -sum(d*x for d,x in zip(D,h)) == B
            assert B >= 0
            weighted += 2
        A = sum(abs(d) for d in D)
        B = sum(F(d*d,v) for d,v in zip(D,w))
        assert A*A <= sum(w)*B
        for e in (F(1),F(1,2),F(1,10)):
            v = [F(abs(d)+e,A+3*e) for d in D]
            R = sum(F(d*d)/x for d,x in zip(D,v))
            assert sum(v)==1 and A*A<=R<=A*(A+3*e)
            weighted += 1
        weighted += 1

risk = 0
samples = list(combinations_with_replacement(range(4),4))
for xs in samples:
    for k in (1,2,3):
        c=F(4,4-k); q=xs[k-1]
        es=F(sum(xs[k:]),4-k)
        for t in range(4):
            assert t+c*F(sum(max(x-t,0) for x in xs),4)>=es
            risk+=1
        for flags in product((0,1),repeat=4):
            if sum(flags)!=4-k: continue
            R=[c*z for z in flags]
            val=sum(r*x for r,x in zip(R,xs))/4
            gap=sum((c-r)*max(x-q,0)+r*max(q-x,0) for r,x in zip(R,xs))/4
            assert es-val==gap>=0
            assert (gap==0)==all((x<=q or r==c) and (x>=q or r==0) for x,r in zip(xs,R))
            risk+=2
        for ys in samples:
            ey=F(sum(ys[k:]),4-k)
            W1=F(sum(abs(x-y) for x,y in zip(xs,ys)),4)
            assert abs(es-ey)<=c*W1
            risk+=1
print(f'Weighted: {weighted}; risk: {risk}; total: {weighted+risk}')
