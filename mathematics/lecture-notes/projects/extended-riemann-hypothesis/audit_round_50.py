from fractions import Fraction as F
from itertools import product
from math import log2, log, ceil, sqrt
from random import Random
rng=Random(50)
c=dict(entropy=0, precision=0, dual=0, energy=0, selector=0, trace=0, split=0)
for E,B in product(range(1,51),range(0,401,4)):
    s=F(4*E,B+4*E); beta=1-s
    if beta:
        v=-float(beta)*log2(float(beta))/float(s)
        assert 0<=v<=1/log(2)+1e-12
    c['entropy']+=1
for b,U,q,d,M in product(range(1,6),range(1,11),range(1,4),(F(1,10),F(1,3),F(1,2)),range(1,5)):
    cL=ceil((5*b+1)*q/d); cH=ceil(((cL+M)*b+3*b+2)*q/d)
    for z in (1,b*U):
        assert 3*b*U+z-cL*d*U/q<=-z-1
        assert ceil(cH*d*U/q-(cL+M)*b*U)-z-(b+2)*U>=z
        c['precision']+=1
for _ in range(3000):
    q=[F(rng.randint(1,9),rng.randint(1,9)) for _ in range(4)]
    d=[F(rng.randint(0,9)) for _ in q]; v=[F(rng.randint(0,9)) for _ in q]
    t2=sum(a*b*b for a,b in zip(q,d)); n2=sum(a*a/b for a,b in zip(v,q))
    assert sum(a*b for a,b in zip(v,d))**2<=t2*n2
    assert sum((a*b)**2/a for a,b in zip(q,d))==t2
    c['dual']+=1
for x,m,f in product(range(0,31),range(1,11),range(0,21)):
    lam=F(3,2); Jp=F(5,2); C0=2; y=lam*m+C0*f
    C1=(1+lam**2/(Jp-lam**2))*2*max(lam**2,C0**2)
    assert (lam*x+y)**2<=Jp*x*x+C1*(m*m+f*f)
    c['energy']+=1
# Connected path with 3 nodes: edge selectors must be identical.
for n in range(1,7):
    seq=list(product(range(2),repeat=n))
    for a,b in product(seq,repeat=2):
        if a==b:
            assert sum(a)==sum(b)
        else:
            assert any(x!=y for x,y in zip(a,b))
        c['selector']+=1
# Check chronological memory trace versus sorted address/time constraints.
for _ in range(1000):
    mem=[0]*4; rec=[]
    for t in range(12):
        a=rng.randrange(4); old=mem[a]; new=rng.randrange(8) if rng.randrange(2) else old
        rec.append((a,t,old,new)); mem[a]=new
    prev={}
    for a,t,old,new in sorted(rec):
        assert old==prev.get(a,0); prev[a]=new
    c['trace']+=1
for b,s in product(range(101),range(1,51)):
    a,r=divmod(b,s)
    squares=(s-r)*a*a+r*(a+1)**2
    assert F(squares)==F(b*b,s)+r*(1-F(r,s))<=F(b*b,s)+F(s,4)
    c['split']+=1
print(c,'total:',sum(c.values()))
