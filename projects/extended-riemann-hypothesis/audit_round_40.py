from itertools import product, permutations, combinations
from fractions import Fraction as F

def rank(rows):
    basis={}
    for v in rows:
        while v:
            k=v.bit_length()-1
            if k in basis: v^=basis[k]
            else: basis[k]=v; break
    return len(basis)

def network(d,R,S):
    box=list(product(range(R),repeat=d))
    ports={}
    for o in box:
        for i in S:
            u=tuple(x+(k==i) for k,x in enumerate(o))
            ports.setdefault(u,{})[i]=('z',o)
    for u,p in ports.items():
        for i in S: p.setdefault(i,('e',u,i))
    return box,ports

def sweep(ports,S,g):
    top=max(S,key=lambda i:g[i]); vals={}; ext={}; n=0
    for u,p in sorted(ports.items(),key=lambda up:sum(a*b for a,b in zip(up[0],g)),reverse=True):
        value=0
        for i in S:
            if i==top: continue
            v=p[i]
            if v[0]=='e': vals[v]=1<<n; n+=1
            assert v in vals
            value^=vals[v]
        assert p[top] not in vals
        vals[p[top]]=value
        for i in S:
            if p[i][0]=='e': ext[p[i]]=vals[p[i]]
        assert rank([vals[p[i]] for i in S])<=len(S)-1
        assert not __import__('functools').reduce(int.__xor__,(vals[p[i]] for i in S),0)
    return n,ext

counts=dict(networks=0,cuts=0,boundary=0,mesh=0,exponents=0)
for d in range(1,5):
    for R in range(1,4):
        for r in range(1,d+1):
            for S in combinations(range(d),r):
                box,p=network(d,R,S); M=len(box); A=len(p)
                assert 0<=A-M<=r*R**(d-1)
                assert (r-1)*A-r*M==-M+(r-1)*(A-M)
                counts['boundary']+=1
                for perm in permutations(range(d)):
                    g=perm; n,e=sweep(p,S,g); nn,ee=sweep(p,S,tuple(-x for x in g))
                    assert n==nn==(r-1)*(A-M)==rank(e.values())==rank(ee.values())
                    counts['networks']+=1
                    h=lambda u:sum(a*b for a,b in zip(u,g))
                    for cut in sorted({h(u) for u in p}):
                        high=[v for k,v in e.items() if h(k[1])>cut]
                        low=[v for k,v in e.items() if h(k[1])<=cut]
                        cross=sum(min(h(o)+g[i] for i in S)<=cut<max(h(o)+g[i] for i in S) for o in box)
                        assert rank(high)+rank(low)-n==cross
                        counts['cuts']+=1
for N in range(14,81):
    for i in range(N):
        dep=lambda i:{(j%N,k) for k,js in [('U',range(i-1,i+3)),('V',range(i-1,i+2))] for j in js}
        for j in range(N):
            if min((i-j)%N,(j-i)%N)>6:
                assert not dep(i)&dep(j)
                counts['mesh']+=1
for k in range(1,1000):
    delta=F(k,10**6); a=F(1,2)-delta; xi=delta/1000
    assert 1/a+2*xi<8 and -6*delta+a*xi<0 and a*xi<7*delta
    counts['exponents']+=1
print(counts, 'total:',sum(counts.values()))
