from fractions import Fraction as F
from itertools import product
from random import Random
from math import ceil
rng=Random(51)
c=dict(mass=0,tail=0,group=0,variance=0,shear=0,halving=0,report=0)
for D,d in product(range(1,17),range(1,9)):
    for _ in range(30):
        w=[rng.randrange(30) for i in range(D)]; p=F(1,7*D); pp=D*p/d
        assert sum(w)**2/pp<=d*sum(x*x/p for x in w); c['mass']+=1
for _ in range(2000):
    loads=[rng.randrange(50) for i in range(8)]; U=rng.randrange(1,25); m=rng.randrange(1,U+1)
    lists=[[rng.randrange(8) for j in range(rng.randrange(1,5))] for i in range(6)]
    a=max(map(len,lists)); b=max(sum(L.count(j) for L in lists) for j in range(8)); C=3
    fs=[C*(m+sum(loads[j] for j in L)) for L in lists]
    assert sum(max(0,f-C*(a+1)*U)**2 for f in fs)<=C*C*a*b*sum(max(0,l-U)**2 for l in loads); c['tail']+=1
# A path: smooth arbitrary nonnegative means with average at most x.
for _ in range(1000):
    mu=[F(rng.randrange(40)) for i in range(10)]; x=max(F(1),sum(mu)/10); D=40; R=2048; d=2
    nu=[max([x]+[v/F(4*d)**abs(i-j) for j,v in enumerate(mu)]) for i in range(10)]
    t=[2**((int(R*x/v)).bit_length()-1) for v in nu]
    assert sum(nu)<=30*x and all(1<=z<=R for z in t)
    assert all(z*v<=R*x for z,v in zip(t,mu))
    assert all(max(F(a,b),F(b,a))<=8*d for a,b in zip(t,t[1:]))
    assert F(10,R)<=sum(F(1,z) for z in t)<=F(60,R); c['group']+=1
# GF(4): polynomial basis, modulus x^2+x+1.
def mul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return r
perms=[[mul(a,g)^b for g in range(4)] for a in range(1,4) for b in range(4)]
for i,j in product(range(4),repeat=2):
    if i==j: continue
    assert len({(p[i],p[j]) for p in perms})==12; c['variance']+=1
for _ in range(1000):
    y=[F(rng.randrange(-20,21)) for i in range(4)]; mu=sum(y)/4; var=sum((v-mu)**2 for v in y)/4
    means=[sum(y[p[i]] for i in range(2))/2 for p in perms]
    assert sum((v-mu)**2 for v in means)/12==var/3; c['variance']+=1
# Exact shear average over all maps from two high bits to two low bits.
for _ in range(200):
    F1=[rng.randrange(-5,6) for i in range(4)]; F2=[rng.randrange(-5,6) for i in range(4)]
    for g1,g2 in ((0,1),(1,2),(2,3)):
        def sh(g,a,b): return (a if g&1 else 0)^(b if g&2 else 0)
        value=sum(F1[l^sh(g1,a,b)]*F2[l^sh(g2,a,b)] for l,a,b in product(range(4),repeat=3))
        assert F(value,64)==F(sum(F1)*sum(F2),16); c['shear']+=1
for f,u in product(range(101),range(51)):
    assert f*f<=2*u*f+max(f-u,0)**2; c['halving']+=1
for _ in range(2000):
    t=rng.choice((1,2,4,8)); L=32; v=[rng.randrange(50) for i in range(L)]
    sums=[sum(v[i:i+t]) for i in range(0,L,t)]; S=sum(v); mu=F(S,L)
    assert L*sum((z-t*mu)**2 for z in sums)==L*sum(z*z for z in sums)-t*S*S
    c['report']+=1
print(c,'total:',sum(c.values()))
