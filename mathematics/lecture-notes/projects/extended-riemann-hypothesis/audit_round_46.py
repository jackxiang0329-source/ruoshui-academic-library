from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt
from random import Random
rng=Random(46)
c=dict(extension=0,catalyst=0,basis=0,types=0,curvature=0)
for a,b,q in product(range(-5,6),range(-5,6),range(-5,6)):
    if q==0: continue
    h=Q(b); v=Q(a)
    assert (v+q*h>=0)==(h>=-v/q if q>0 else h<=-v/q)
    c['extension']+=1
for b,x,y,k,w in product(range(1,5),range(1,5),range(1,7),range(1,4),range(9)):
    if b*y<(b+1)*x: continue
    q=max(1,(w+k*y-1)//(k*y))
    assert q*(b+1)*k*y>=q*b*k*y+w>=q*(b+1)*k*x+w>=q*(b+1)*k*x
    c['catalyst']+=1
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
for _ in range(2000):
    r=rng.randrange(2,7); a=[(rng.randrange(-4,5),rng.randrange(-4,5)) for i in range(r)]
    z=(1,0)
    for x in a: z=mul(z,x)
    s=0
    for bits in product((0,1),repeat=r):
        if sum(bits)%2: continue
        v=2**(sum(bits)//2)
        for x,i in zip(a,bits): v*=x[i]
        s+=v
    assert z[0]==s; c['basis']+=1
for n,x,y in product(range(1,31),range(1,11),range(1,11)):
    terms=[comb(n,j)*x**j*y**(n-j) for j in range(n+1)]
    assert max(terms)<=sum(terms)<=(n+1)*max(terms)
    assert sum(terms)==(x+y)**n; c['types']+=1
for _ in range(4000):
    A=rng.uniform(.1,5); B=rng.uniform(.1,5); u=rng.uniform(-1,1); v=-u; T=1e5
    def diff(t): return (B*B-2*T*A*B*t)/(sqrt((T*A)**2+B*B-2*T*A*B*t)+T*A)
    assert abs(diff(u)+B*u)<.002 and abs(diff(v)+B*v)<.002
    assert diff(u)+diff(v)>=-1e-8
    c['curvature']+=1
print(c,'total:',sum(c.values()))
