from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import ceil, log2
from random import Random
rng=Random(52)
c=dict(compaction=0, tags=0, packet=0, balance=0, rounds=0, exponents=0)
# finite incidence graph: compare peeling to the expansion condition
for l in range(1,9):
    for _ in range(250):
        adj=[set(rng.sample(range(8*l+1),8)) for i in range(l)]
        if any(len(set().union(*(adj[i] for i in I)))<=4*len(I) for k in range(1,l+1) for I in combinations(range(l),k)):
            continue
        active=set(range(l)); used=set()
        while active:
            deg={v:[i for i in active if v in adj[i]] for v in set().union(*(adj[i] for i in active))}
            v=next(v for v,I in sorted(deg.items()) if len(I)==1)
            assert v not in used; used.add(v); active.remove(deg[v][0])
        assert len(used)==l; c['compaction']+=1
# original positions break all ties
for n in range(1,7):
    for keys in product(range(2),repeat=n):
        orders=[p for p in permutations(range(n)) if all((keys[a],a)<(keys[b],b) for a,b in zip(p,p[1:]))]
        assert orders==[tuple(sorted(range(n),key=lambda i:(keys[i],i)))]; c['tags']+=1
for g in range(1,10):
    for j in range(g):
        t=2**j
        for i,b in product(range(2**g),range(g)):
            v=i^(1<<b)
            if b<j: assert i//t==v//t and v%t==(i%t)^(1<<b)
            else: assert v%t==i%t and v//t==(i//t)^(1<<(b-j))
            c['packet']+=1
for _ in range(2500):
    q=rng.randrange(1,20); d=rng.randrange(1,12)
    caps=sorted((rng.randrange(1000) for i in range(q*d)),reverse=True)
    T=sum(caps)
    assert max(sum(caps[j::q]) for j in range(q))<=caps[0]+F(T,q)
    c['balance']+=1
for h,a,e,Y in product((16,32,64,128,256,512,1024),(F(1,16),F(1,8),F(1,2)),(10,100),(100,1000,10000)):
    X=4*Y; N=max(1,min(int(a*int(log2(h))),int(log2(F(X,e)))))
    Xstar=F(X,2**N); target=max(X/float(h)**float(a),e)
    assert .49*target<=Xstar<=2.01*target
    c['rounds']+=1
gamma=F(2,1000); k0=F(25,100); beta=F(5,100)
assert gamma-k0+max(2*beta,4*gamma)==F(-148,1000)
c['exponents']+=1
print(c,'total:',sum(c.values()))
