from fractions import Fraction as Q
from collections import Counter
C=Counter()
def ck(tag, ok):
    assert ok, tag
    C[tag]+=1

def pos(x): return max(Q(0), x)
def mean(p,x): return sum(a*b for a,b in zip(p,x))
def cdf(p,x,t): return sum(w for w,z in zip(p,x) if z<=t)
def interval_integral(fun,x,a,b):
    if a>b: return -interval_integral(fun,x,b,a)
    grid=sorted({a,b,*[z for z in x if a<z<b]})
    return sum((v-u)*fun((u+v)/2) for u,v in zip(grid,grid[1:]))
for n in range(2,9):
    x=[Q(i,n) for i in range(n+1)]
    p=[Q(i+1,sum(range(1,n+2))) for i in range(n+1)]
    q=p[::-1]; mu=mean(p,x)
    for alpha in [Q(1,5),Q(1,2),Q(4,5),p[0]]:
        z=next(t for t in x if cdf(p,x,t)>=alpha)
        loss=lambda t:sum(w*(alpha*pos(s-t)+(1-alpha)*pos(t-s)) for w,s in zip(p,x))
        for t in x:
            gap=interval_integral(lambda u:cdf(p,x,u)-alpha,x,z,t)
            ck('quantile gap',loss(t)-loss(z)==gap and gap>=0)
        # Tail risk dual: put maximal weight above threshold, fractional at atom.
        cap=1/(1-alpha)
        tail=sum(w for w,s in zip(p,x) if s>z)
        atom=sum(w for w,s in zip(p,x) if s==z)
        rz=(1-cap*tail)/atom
        density=[cap if s>z else rz if s==z else Q(0) for s in x]
        es=z+cap*sum(w*pos(s-z) for w,s in zip(p,x))
        ck('tail dual feasibility',all(0<=r<=cap for r in density) and mean(p,density)==1)
        ck('tail dual equality',sum(w*r*s for w,r,s in zip(p,density,x))==es)
        for t in x:
            ck('tail threshold minimum',t+cap*sum(w*pos(s-t) for w,s in zip(p,x))>=es)
    for tau in [Q(1,4),Q(1,2),Q(3,4)]:
        # Exact root found by solving the piecewise affine equation on each cell.
        for a,b in zip(x,x[1:]):
            mid=(a+b)/2
            w=[v*(tau if s>mid else 1-tau) for v,s in zip(p,x)]
            e=mean(w,x)/sum(w)
            if a<=e<=b: break
        else: raise AssertionError('missing expectile')
        H=lambda t:sum(w*(tau*pos(s-t)-(1-tau)*pos(t-s)) for w,s in zip(p,x))
        L=lambda t:sum(w*(tau*pos(s-t)**2+(1-tau)*pos(t-s)**2) for w,s in zip(p,x))
        ck('expectile root',H(e)==0)
        for t in x:
            # Integrate affine H exactly using trapezoids on each cell.
            lo,hi=sorted([e,t]); grid=sorted({lo,hi,*[s for s in x if lo<s<hi]})
            gap=-sum((b-a)*(H(a)+H(b)) for a,b in zip(grid,grid[1:]))*(1 if t>=e else -1)
            ck('expectile gap',L(t)-L(e)==gap)
            ck('expectile quadratic bounds',min(tau,1-tau)*(t-e)**2<=gap<=max(tau,1-tau)*(t-e)**2)
    # CRPS on a finite grid, checked against absolute-distance representation.
    score=lambda p,y:interval_integral(lambda t:(cdf(p,x,t)-(t>=y))**2,x,x[0],x[-1])
    within=sum(a*b*abs(s-t) for a,s in zip(p,x) for b,t in zip(p,x))
    for y in x:
        ck('CRPS distance formula',score(p,y)==sum(w*abs(s-y) for w,s in zip(p,x))-within/2)
    gap=sum(w*(score(p,y)-score(q,y)) for w,y in zip(q,x))
    ck('CRPS proper gap',gap==interval_integral(lambda t:(cdf(p,x,t)-cdf(q,x,t))**2,x,x[0],x[-1]))
print(dict(C)); print('TOTAL',sum(C.values()))
