from fractions import Fraction as F
from itertools import product
from math import hypot
from random import Random
rng=Random(43)
c=dict(blocks=0, matrices=0, strips=0, cat0=0, reflection=0, excess=0)
for h in range(1,9):
    for _ in range(500):
        pairs=[(rng.randrange(9),rng.randrange(9)) for _ in range(h)]
        U=sum(u for u,v in pairs); V=sum(v for u,v in pairs)
        W=sum((u+v+1)//2 for u,v in pairs)
        assert W >= (U+V+1)//2 >= min(U,V)
        c['blocks']+=1
for U,V in product(range(5),repeat=2):
    a,b=2**U,2**V
    M=[[rng.randrange(-5,6) for _ in range(b)] for _ in range(a)]
    for i,j in product(range(a),range(b)):
        got=sum((int(i==k)*M[k][j] if a<=b else M[i][k]*int(j==k)) for k in range(min(a,b)))
        assert got==M[i][j]; c['matrices']+=1
for n,k in product(range(1,61),range(-30,31)):
    A=set(range(n)); B={i+k for i in A}; f=lambda i:i*i-3*i+2
    assert sum(map(f,A))-sum(map(f,B))==sum(map(f,A-B))-sum(map(f,B-A)); c['strips']+=1
for _ in range(6000):
    a,z,y=[tuple(F(rng.randint(-9,9),rng.randint(1,5)) for _ in range(2)) for _ in range(3)]
    t=F(rng.randint(0,10),10); m=tuple((1-t)*x+t*y0 for x,y0 in zip(a,y))
    d2=lambda u,v:sum((x-y0)**2 for x,y0 in zip(u,v))
    assert d2(z,m)==(1-t)*d2(z,a)+t*d2(z,y)-t*(1-t)*d2(a,y); c['cat0']+=1
for R,h in product(range(1,35),range(1,41)):
    A={i:max(0,R+1-abs(i)) for i in range(-R,R+1)}
    B={i+h:v for i,v in A.items()}; Z=sum(A.values())
    pos={i:v-B.get(i,0) for i,v in A.items() if v>B.get(i,0)}
    neg={i:v-A.get(i,0) for i,v in B.items() if v>A.get(i,0)}
    assert {h-i:v for i,v in pos.items()}==neg
    assert sum((h-2*i)*v for i,v in pos.items())==h*Z
    c['reflection']+=1
for _ in range(6000):
    a,b,z=[(rng.uniform(-10,10),rng.uniform(-10,10)) for _ in range(3)]
    d=lambda x,y:hypot(x[0]-y[0],x[1]-y[1]); u,v,L=d(a,z),d(z,b),d(a,b)
    if not u+v: continue
    t=u/(u+v); m=tuple((1-t)*x+t*y for x,y in zip(a,b)); e=max(0,u+v-L)
    assert d(z,m)**2<=(2*L*e+e*e)/4+1e-10; c['excess']+=1
print(c,'total:',sum(c.values()))
