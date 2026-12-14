"""Exact finite models for spectral-tail and moment-gap bounds."""
from fractions import Fraction as F
from itertools import product
from math import prod

spectral = 0
for weights in product(range(1, 4), repeat=3):
    p = [F(w, sum(weights)) for w in weights]
    for sizes in product(range(1, 4), repeat=3):
        lam = sorted((q*a for q,a in zip(p,sizes)), reverse=True)
        V = sum(q*a*a for q,a in zip(p,sizes))-sum(x*x for x in lam)
        for N in range(1, 5):
            l1=l2=F(0)
            tails=[F(0)]*3
            for sample in product(range(3), repeat=N):
                mass=prod(p[i] for i in sample)
                est=sorted((F(sample.count(i)*sizes[i],N) for i in range(3)),reverse=True)
                l1+=mass*sum(abs(x-y) for x,y in zip(est,lam))
                l2+=mass*sum((x-y)**2 for x,y in zip(est,lam))
                for K in range(1,4):
                    tails[K-1]+=mass*sum(est[K:])
            assert l2<=V/N
            spectral+=1
            for K in range(1,4):
                tail=sum(lam[K:])
                assert tails[K-1]<=tail
                assert max(F(0),l1-2*tail)**2<=K*V/N
                spectral+=2

def w1(xs, ps, ys, qs):
    nodes=sorted(set(xs+ys))
    return sum((r-l)*abs(sum(p for x,p in zip(xs,ps) if x<=l)-sum(q for y,q in zip(ys,qs) if y<=l)) for l,r in zip(nodes,nodes[1:]))

moments=0
for a,b in [(F(1),F(3)),(F(1,2),F(5,2)),(F(2),F(7))]:
    xs=[a+(b-a)*F(i,4) for i in range(5)]
    for counts in product(range(3),repeat=5):
        if not sum(counts): continue
        ps=[F(c,sum(counts)) for c in counts]
        m=sum(p*x for x,p in zip(xs,ps)); s=sum(p*x*x for x,p in zip(xs,ps))
        if m in (a,b): continue
        t=(s-a*m)/(m-a); u=(b*m-s)/(b-m)
        w=(m-a)/(t-a); z=(b-m)/(b-u)
        for c,d,qs in [(a,t,[1-w,w]),(b,u,[1-z,z])]:
            distances=[min(abs(x-c),abs(x-d)) for x in xs]
            g=sum(p*abs(x-c)*(x-d)**2 for x,p in zip(xs,ps))
            ed=sum(p*h for p,h in zip(ps,distances))
            ed2=sum(p*h*h for p,h in zip(ps,distances))
            assert g>=abs(c-d)*ed2/2
            W=w1(xs,ps,[c,d],qs)
            assert W<=2*ed
            assert W*W<=8*g/abs(c-d)
            moments+=3
print(f'Spectral: {spectral}; moments: {moments}; total: {spectral+moments}')
