"""Exact adaptive Stieltjes transcript and cube-section certificates."""
from fractions import Fraction as F
from itertools import combinations_with_replacement


def null_direction(rows, free):
    a = [[row[j] for j in free] for row in rows]
    pivots = []
    for col in range(len(free)):
        r = len(pivots)
        pivot = next((i for i in range(r,len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r],a[pivot] = a[pivot],a[r]
        v = a[r][col]
        a[r] = [z/v for z in a[r]]
        for i in range(len(a)):
            if i != r and a[i][col]:
                v = a[i][col]
                a[i] = [u-v*z for u,z in zip(a[i],a[r])]
        pivots.append(col)
    spare = next((j for j in range(len(free)) if j not in pivots),None)
    if spare is None:
        return None
    d = [F(0)]*len(free)
    d[spare] = F(1)
    for i,col in enumerate(pivots):
        d[col] = -a[i][spare]
    return d


def saturate(rows, m):
    v = [F(0)]*m
    while True:
        free = [j for j,z in enumerate(v) if abs(z)<1]
        d = null_direction(rows,free)
        if d is None:
            return v
        step = min((1-v[j])/z if z>0 else (-1-v[j])/z
                   for j,z in zip(free,d) if z)
        for j,z in zip(free,d):
            v[j] += step*z


def transform(x,p,t):
    return sum(a/(1+t*y) for a,y in zip(p,x))


def verify(n,nodes):
    m = 2*n+2
    x = [F(j,m-1) for j in range(m)]
    rows = [[F(1)]*m]+[[1/(1+t*y) for y in x] for t in nodes]
    v = saturate(rows,m)
    p = [(1+z)/m for z in v]
    q = [(1-z)/m for z in v]
    base = [F(1,m)]*m
    assert all(abs(z)<=1 for z in v)
    assert sum(abs(z)==1 for z in v)>=m-(len(nodes)+1)
    assert all(sum(a*z for a,z in zip(row,v))==0 for row in rows)
    assert min(p+q)>=0 and sum(p)==sum(q)==1
    assert [(a+b)/2 for a,b in zip(p,q)]==base
    tv = sum(abs(a-b) for a,b in zip(p,q))/2
    assert tv>=F(1,2)
    d = F(0)
    w1 = F(0)
    for a,b in zip(p[:-1],q[:-1]):
        d += a-b
        w1 += abs(d)/(m-1)
    assert w1>=tv/(m-1)>=F(1,2*(2*n+1))
    checks = 7
    for t in nodes:
        assert transform(x,p,t)==transform(x,q,t)==transform(x,base,t)
        checks += 1
    return x,p,q,base,checks


checks = 0
values = [F(0),F(1,4),F(1),F(3),F(12)]
for n in range(1,5):
    for nodes in combinations_with_replacement(values,n):
        *_,c = verify(n,nodes)
        checks += c
    # Explicit deterministic adaptive policies, including repeat/zero nodes.
    m = 2*n+2
    x = [F(j,m-1) for j in range(m)]
    base = [F(1,m)]*m
    for seed in range(3):
        def transcript(p):
            t = F(seed)
            out = []
            for j in range(n):
                y = transform(x,p,t)
                out.append((t,y))
                # Keep rational denominators modest; depend on exact answer.
                t = F((y*(j+3)*7).__floor__()%9,2)
            return out
        tr = transcript(base)
        _,p,q,_,c = verify(n,[t for t,y in tr])
        assert transcript(p)==tr==transcript(q)
        checks += c+1
print(f'Adaptive Stieltjes: {checks} exact assertions passed')
