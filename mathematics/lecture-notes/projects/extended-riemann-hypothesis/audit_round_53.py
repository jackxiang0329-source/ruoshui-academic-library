from fractions import Fraction as F
from itertools import product
counts = [0, 0, 0, 0]
for q, B, a, b in product(range(2, 9), (10, 20, 40), range(1, 8), range(2, 9)):
    if not 1 <= a < b <= q:
        continue
    eta = F(1, B*B)
    Q = lambda t: (1-3*q*eta)*t+eta*t*t
    for j in range(11):
        t = F(a)+F(j, 10)*(b-a)
        psi = Q(a)+(Q(b)-Q(a))*(t-a)/(b-a)
        assert psi-Q(t)==eta*(t-a)*(b-t)
        assert (1-3*q*eta)*t <= psi <= t
        counts[0] += 1
for a, b, c, x in product(range(1, 6), range(1, 6), range(1, 6), range(1, 12)):
    l, r = F(x, 10), F(x, 10)+F(1, 100)
    E = lambda t: a*t*t+b*t+c
    assert (E(r)-E(l))/(r-l)==a*(r+l)+b
    assert E(r+1)>=E(l)+(r+1-l)*(a*(r+l)+b)
    counts[1] += 1
for p in (2, 3, 5):
    for x,y,z,w in product(range(p), repeat=4):
        if (x*w-y*z)%p==0:
            continue
        for u,v in product(range(p), repeat=2):
            A=lambda a,b: ((x*a+y*b)%p,(z*a+w*b)%p)
            a,b=A(u,v); c,d=A(1,1); e,f=A(u+1,v+1)
            assert ((a+2+c)%p,(b+3+d)%p)==((e+2)%p,(f+3)%p)
            counts[2]+=1
for lam,s,f in product(range(1, 20), range(20), range(20)):
    assert lam*s-max(lam*s-f,0)==min(lam*s,f)
    counts[3]+=1
print('round 53:', counts, 'total',sum(counts))
