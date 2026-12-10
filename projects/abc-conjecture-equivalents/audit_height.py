"""加权插值行列式与有限群正交计数的有限回归，不替代定理证明。"""
from fractions import Fraction
from math import gcd, lcm, comb, prod
from itertools import product

def vectors(m, k):
    if m == 0:
        yield ()
    else:
        for a in range(k + 1):
            for tail in vectors(m - 1, k - a):
                yield (a,) + tail

def pivots(rows, prime=1009):
    basis, selected = {}, []
    for j, col in enumerate(zip(*rows)):
        row = [a % prime for a in col]
        for k in range(len(row)):
            if not row[k]:
                continue
            if k in basis:
                a = row[k]
                row = [(x-a*y) % prime for x,y in zip(row,basis[k])]
            else:
                a = pow(row[k], -1, prime)
                basis[k] = [x*a % prime for x in row]
                selected.append(j)
                break
        if len(selected) == len(rows):
            return selected
    raise AssertionError("未取得满秩子式")

def det(a):
    a = [list(row) for row in a]
    n, prev, sign = len(a), 1, 1
    for k in range(n-1):
        i = next((i for i in range(k,n) if a[i][k]),None)
        if i is None:
            return 0
        if i != k:
            a[k], a[i] = a[i], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v = a[i][j]*p-a[i][k]*a[k][j]
                assert v % prev == 0
                a[i][j] = v//prev
            a[i][k] = 0
        prev = p
    return sign*a[-1][-1]

for Q,v in product((2,4,6),((0,1),(2,-1))):
    m=q=2
    D=(m+1)*q
    K=D+q
    V={((j-sum(a*b for a,b in zip(v,y)))//(m*q),y)
       for y in vectors(m,K) for j in range(K)
       if (j-sum(a*b for a,b in zip(v,y)))%(m*q)==0}
    S=sorted(V|{(x+1,y) for x,y in V})
    rho0=Q+1
    rho=(2*Q+1,3*Q+1)
    z=Fraction(Q+1+Q**q,Q+1)
    w=tuple(Fraction(rho0+Q*(i+1),rho[i]) for i in range(m))
    psi=[z**(x+(K+1)//2)*prod(wi**yi for wi,yi in zip(w,y)) for x,y in S]
    den=lcm(*(t.denominator for t in psi))
    bs=[int(t*den) for t in psi]
    g=gcd(*bs)
    bs=[b//g for b in bs]
    A=[[comb(x+(K+1)//2,r)*prod(comb(yi,ni) for yi,ni in zip(y,nu))
        for x,y in S] for r in range(m+1) for nu in vectors(m,D-1-q*r)]
    betas=list(vectors(m,(D-1)//2))
    C=[[b*prod(comb(yi,bi) for yi,bi in zip(y,beta))*rho0**(K-sum(y))*
        prod(ri**(yi-bi) for ri,yi,bi in zip(rho,y,beta))
        if all(yi>=bi for yi,bi in zip(y,beta)) else 0
        for b,(x,y) in zip(bs,S)] for beta in betas]
    rows=A+C
    cols=pivots(rows)
    delta=det([[row[j] for j in cols] for row in rows])
    E=sum(D-sum(beta) for beta in betas)
    assert delta and delta%Q**E==0
    print(f"Q={Q}, v={v}：{len(rows)}阶非零子式，Q^{E}整除通过")

count=0
for A in range(1,41):
    for J in (list(range(A)),list(range(0,A,2)),list(range(min(A,7)))):
        for b in range(1,13):
            hist={}
            for j in J:
                r=b*j%A
                hist[r]=hist.get(r,0)+1
            n=sum(t*t for t in hist.values())
            direct=sum((b*(j-k))%A==0 for j in J for k in J)
            assert n==direct and n<=len(J)*gcd(A,b)
            count+=1
print(f"有限群正交数对比较：{count}组通过")
