from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(39)
counts = dict(batching=0, cat0=0, monoid=0, parity=0, random_contraction=0)
for b in range(1, 10):
    for d in range(b, b+8):
        for _ in range(50):
            seeds = [rng.randint(1,b) for _ in range(50)]
            if sum(seeds)<d: continue
            groups=[]; t=0
            for size in seeds:
                t+=size
                if t>=d: groups.append(t); t=0
            if t: groups[-1]+=t
            assert sum(groups)==sum(seeds) and all(d<=g<=3*d for g in groups)
            assert len(groups)*d<=sum(seeds)
            counts['batching']+=1
for a,b,y in product(range(-3,4), repeat=3):
    for j,delta in product(range(2,7), [F(1),F(2)]):
        t=1/(j*delta); f=abs(a-y); D=j*(f-abs(b-y)); z=a+t*(y-a)
        rhs=(1-t)*j*j*(a-b)**2-2*f*D/delta+t*D*D+f*f/delta**2
        assert rhs==j*j*(b-z)**2
        counts['cat0']+=1
for u,v in product(range(101),repeat=2):
    if 2*u<3*v: continue
    q,r=divmod(v,2); k=u-3*q-2*r
    assert k>=0 and (u,v)==(3*q+2*r+k,2*q+r)
    counts['monoid']+=1
for s in range(1,6):
    for b in range(s+1):
        bits=list(product(range(2),repeat=b)); ext=list(product(range(2),repeat=s-b))
        a={i:rng.randint(-5,5) for i in bits}
        total=0
        for flip in bits:
            for sign in bits:
                for e in ext:
                    z=sum(a[i]*(-1)**sum(x*y for x,y in zip(i,sign)) for i in bits if (sum(x^y for x,y in zip(i,flip))+sum(e))%2==0)
                    total+=z*z
        assert F(total,len(bits)**2)==F(2)**(s-1-b)*sum(v*v for v in a.values())
        counts['parity']+=1
for _ in range(30):
    a=[rng.randint(-5,5) for _ in range(4)]
    val=sum(sum(a[2*i+j]*x[i]*y[j] for i,j in product(range(2),repeat=2))**2 for x in product([-1,1],repeat=2) for y in product([-1,1],repeat=2))
    assert F(val,16)==sum(x*x for x in a)
    counts['random_contraction']+=1
print(counts, 'total:',sum(counts.values()))
