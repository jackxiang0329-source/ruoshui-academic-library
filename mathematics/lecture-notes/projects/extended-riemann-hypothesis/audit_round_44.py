from fractions import Fraction as F
from itertools import product
from math import log
from random import Random
r=Random(44)
c=dict(rounding=0, tolerances=0, subsets=0, moments=0, crt=0, rates=0)
for k,t in product(range(-10,11),range(101)):
    p=F(t,100); x=k+p
    assert (1-p)*k+p*(k+1)==x
    assert (1-p)*(k-x)**2+p*(k+1-x)**2==p*(1-p)<=F(1,4)
    c['rounding']+=1
for D,B,j in product(range(2,101),range(1,11),range(1,11)):
    delta=F(j,10); mu=((D-1)*delta-B)/D
    assert (-B-mu)+(D-1)*(delta-mu)==0
    assert (mu>0)==((D-1)*delta>B)
    c['tolerances']+=1
for m in range(1,9):
    for _ in range(30):
        lengths=[r.randint(3,9) for i in range(m)]
        n=sum(lengths); kept=sum(sum(lengths[i] for i in range(m) if mask>>i&1)<=F(n,3) for mask in range(1<<m))
        expanded=sum(2**mask.bit_count() for mask in range(1<<m) if sum(lengths[i] for i in range(m) if mask>>i&1)<=F(n,3))
        assert kept<=expanded<=3**m
        c['subsets']+=1
for _ in range(2000):
    a=[r.randint(-9,9) for i in range(4)]
    vals=[sum(a[2*i+j]*x[i]*y[j] for i,j in product(range(2),repeat=2)) for x in product((-1,1),repeat=2) for y in product((-1,1),repeat=2)]
    assert sum(vals)==0 and F(sum(v*v for v in vals),16)==sum(x*x for x in a)
    c['moments']+=1
for a,b in product(range(1,7),repeat=2):
    m,n=2**a,3**b
    for _ in range(100):
        x,y=r.randrange(m),r.randrange(n)
        z=(x+m*((y-x)*pow(m,-1,n)%n))%(m*n)
        assert z%m==x and z%n==y and 0<=z<m*n
        c['crt']+=1
for d,D,a,s in product((10,100,1000),(2,5,10),(1,3,5),(2,4)):
    assert a*log(3*d+1)/d+s*log(D)/d>0
    assert a*log(30*d+1)/(10*d)+s*log(D)/(10*d)<a*log(3*d+1)/d+s*log(D)/d
    c['rates']+=1
print(c,'total:',sum(c.values()))
