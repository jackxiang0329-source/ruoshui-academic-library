from fractions import Fraction as F
from itertools import product
from math import log, log1p, exp, ceil
from random import Random

rng = Random(42)
counts = dict(batches=0, softmax=0, multiplicity=0, wire=0, exterior=0, margin=0)
# Every original seed remains in exactly one new block; bounded leftovers.
for b,j in product(range(1,13),range(1,17)):
    for _ in range(30):
        sizes=[rng.randint(1,b) for _ in range(rng.randrange(1,120))]
        batches=[]; leftovers=[]
        for s in range(1,b+1):
            ids=[i for i,t in enumerate(sizes) if t==s]
            k=len(ids)//j*j
            batches.extend([ids[u:u+j] for u in range(0,k,j)])
            leftovers.extend(ids[k:])
        assert sorted([i for batch in batches for i in batch]+leftovers)==list(range(len(sizes)))
        R=sum(sizes[i] for i in leftovers)
        assert R<=(j-1)*b*(b+1)//2
        for batch in batches:
            units=[[(i,t) for i in batch] for t in range(sizes[batch[0]])]
            assert all(len(u)==j for u in units)
            assert {i for u in units for i,t in u}==set(batch)
        counts['batches']+=1
for x,y,m,k in product(range(1,13),range(1,13),range(1,5),range(1,21)):
    a,b=log(x),log(y); hi=max(a,b)
    err=log1p(exp(-k*abs(a-b)))/(m*k)
    assert 0<=err<=log(2)/(m*k)+1e-15
    counts['softmax']+=1
for s in range(1,21):
    for _ in range(100):
        q=[F(rng.randint(1,100),rng.randint(1,100)) for _ in range(2*s)]
        r=ceil(max(8*s*x for x in q))+1
        ri=[int(F(r,8*s)/x)+1 for x in q]
        assert all(F(1,8*s)<F(i,r)*x<F(1,4*s) for i,x in zip(ri,q))
        counts['multiplicity']+=1
for u,v in product(range(65),repeat=2):
    w=(u+v+1)//2
    assert min(u,v)<=w and 0<=2*w-u-v<=1
    counts['wire']+=1
# Exterior algebra: coefficient identities over Z, hence after any reduction.
def create(i,S):
    if i in S: return 0,S
    return (-1)**sum(t<i for t in S), tuple(sorted(S+(i,)))
def contract(i,S):
    if i not in S: return 0,S
    return (-1)**S.index(i), tuple(t for t in S if t!=i)
for q in range(1,9):
    for mask in range(1<<q):
        S=tuple(i for i in range(q) if mask>>i&1)
        for i,j in product(range(q),repeat=2):
            out={}
            for f,g,x,y in [(create,contract,i,j),(contract,create,j,i)]:
                a,A=f(x,S); b,B=g(y,A)
                if a*b: out[B]=out.get(B,0)+a*b
            assert {B:c for B,c in out.items() if c}==({S:1} if i==j else {})
            counts['exterior']+=1
for j,c,K,R in product(range(1,11),range(1,6),range(6),range(11)):
    cp=j*(c+K+1)+1
    n=j*(R*(c+K+2)+1)+R
    assert cp*((n-R)//j)>(c+K)*n
    counts['margin']+=1
print(counts, 'total:', sum(counts.values()))
