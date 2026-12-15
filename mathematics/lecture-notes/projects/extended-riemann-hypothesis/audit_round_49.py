from fractions import Fraction as F
from itertools import product
from math import ceil, hypot, log2, comb
from random import Random
rng=Random(49)
c=dict(interpolation=0, copying=0, poles=0, width=0, lattice=0, probes=0, decoding=0, exterior=0)
# exact zero tests via Lagrange interpolation of the coefficient at exponent B
for B in range(1,13):
    roots=list(range(1,2*B+2)); coeff=[]
    for r in roots:
        p=[F(1)]
        for t in roots:
            if t==r: continue
            q=[F(0)]*(len(p)+1)
            for j,x in enumerate(p): q[j]-=x*t/F(r-t); q[j+1]+=x/F(r-t)
            p=q
        coeff.append(p[B]*r**B)
    for t in range(-B,B+1):
        assert sum(a*F(r)**t for a,r in zip(coeff,roots))==int(t==0)
        c['interpolation']+=1
# consistent input: first constraint, then the two quadratic tests
for s in range(2,5):
    for i,g,*v in product(range(4),repeat=s+2):
        b=sum(v[1:])-(s-1)*v[0]
        if g!=i+b: continue
        q1=g*g-i*i-2*i*b
        assert q1==(g-i)**2
        if q1==0:
            q2=sum(x*x for x in v[1:])-(s-1)*v[0]**2
            assert q2==sum((x-v[0])**2 for x in v[1:])
            assert (q2==0)==all(x==v[0] for x in v)
        c['copying']+=1
# coordinate chambers in dimensions 2-4, exact strict separation
for d in range(2,5):
    P=list(product((-1,1),repeat=d))
    for _ in range(300):
        g=[rng.choice((-1,1))*rng.randint(1,20) for _ in range(d)]
        v=tuple(1 if x>0 else -1 for x in g)
        dot=lambda x:sum(a*b for a,b in zip(x,g))
        assert dot(v)==sum(map(abs,g))
        for w in P:
            assert dot(v)-dot(w)==2*sum(abs(g[i]) for i in range(d) if v[i]!=w[i])
            assert w==v or dot(v)>dot(w); c['poles']+=1
# finite support function stabilization on square poles
P=list(product((-3,3),repeat=2))
for _ in range(3000):
    g=tuple(rng.choice((-1,1))*rng.randint(1,30) for i in range(2)); x=tuple(rng.randint(-1,1) for i in range(2))
    C=[v for v in P if rng.randrange(2)]; dot=lambda v:sum(a*b for a,b in zip(v,g))
    v=max(P,key=dot); H=100
    a=max(dot(tuple(H*p+q for p,q in zip(w,x))) for w in P)
    b=max([a]+[(H+1)*dot(w) for w in C]); target=(dot(v)-dot(x)) if v in C else 0
    assert b-a==target; c['width']+=1
# integral linear maps preserve numerator divisibility and denominators
for _ in range(2000):
    D=rng.choice((2,4,6)); q=rng.randrange(8); h=rng.randrange(8)
    a=[rng.randint(-5,5) for i in range(5)]; v=[rng.randint(-10,10) for i in range(5)]
    high=sum(x*y*D**q for x,y in zip(a,v)); low=sum(x*F(y,D**h) for x,y in zip(a,v))
    assert high%D**q==0 and (low*D**h).denominator==1
    assert abs(low)<=sum(map(abs,a))*max(abs(F(y,D**h)) for y in v); c['lattice']+=1
for j in range(1,51):
    for _ in range(50):
        losses=[F(rng.randrange(101),100*j) for i in range(10)]
        budget=j*sum(losses)
        assert max(losses)<=budget/j; c['probes']+=1
# Signed Latin-square support: each two coordinates decode the same word.
for q in range(2,21):
    support=[(i,j,(i+j)%q) for i,j in product(range(q),repeat=2)]
    signs=[rng.choice((-1,1)) for _ in support]
    readers=((0,1),(0,2),(1,2))
    maps=[{tuple(v[i] for i in I):k for k,v in enumerate(support)} for I in readers]
    assert all(len(m)==q*q for m in maps)
    output={}
    for k,v in enumerate(support):
        word=tuple(m[tuple(v[i] for i in I)] for m,I in zip(maps,readers))
        output[word]=output.get(word,0)+signs[k]*signs[word[0]]
        assert word==(k,k,k); c['decoding']+=1
    assert output=={(k,k,k):1 for k in range(q*q)}
for h in range(1,11):
    p=2**h
    for k in range(h+1):
        x=2**k; d=ceil(F(p,1+x))
        assert 1<=d<p
        assert F(p-d,d+1)<=x and F(d,p-d+1)<=F(3,x)
        c['exterior']+=1
print(c,'total:',sum(c.values()))
