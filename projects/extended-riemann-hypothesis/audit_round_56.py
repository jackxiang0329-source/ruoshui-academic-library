"""Exact finite checks for the ordered factorization and colored recursion of §19."""
from itertools import product
from math import comb
from random import Random
N=3
Z=(0,)*9
I=tuple(int(i==j) for i in range(N) for j in range(N))
T=(0,1,3)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(c,a): return tuple(c*x for x in a)
def mul(a,b):
    return tuple(sum(a[i*N+k]*b[k*N+j] for k in range(N)) for i in range(N) for j in range(N))
def power(a,n):
    b=I
    for _ in range(n): b=mul(b,a)
    return b
def proj(a,n,u):
    return tuple(a[i*N+j] if T[i]-T[j]>=n*u else 0 for i in range(N) for j in range(N))
def subs(m):
    s=m
    while True:
        yield s
        if not s: break
        s=(s-1)&m
def convolution(a,b):
    out=[]
    for m in range(len(a)):
        v=Z
        for h in subs(m): v=add(v,mul(a[h],b[m^h]))
        out.append(v)
    return out
def factor(E,u):
    F,S=[I]+[Z]*(len(E)-1),[I]+[Z]*(len(E)-1)
    for m in sorted(range(1,len(E)),key=int.bit_count):
        v=E[m]
        for h in subs(m):
            if 0<h<m: v=add(v,scale(-1,mul(F[h],S[m^h])))
        F[m]=proj(v,m.bit_count(),u)
        S[m]=add(v,scale(-1,F[m]))
    return F,S
def inv(F):
    W=[I]+[Z]*(len(F)-1)
    for m in sorted(range(1,len(F)),key=int.bit_count):
        v=Z
        for h in subs(m):
            if h: v=add(v,mul(F[h],W[m^h]))
        W[m]=scale(-1,v)
    return W
def colored(A,B,r,s,u):
    F,W={(0,0):I},{(0,0):I}
    for n in range(1,r+s+1):
        for i in range(r+1):
            j=n-i
            if not 0<=j<=s: continue
            f=w=Z
            for a,b in product(range(i+1),range(j+1)):
                if a+b:
                    c=comb(i,a)*comb(j,b)
                    e=mul(power(A,a),power(B,b))
                    f=add(f,scale(c*(-1)**(a+b),mul(e,F[i-a,j-b])))
            F[i,j]=scale(-1,proj(f,n,u))
            for a,b in product(range(i+1),range(j+1)):
                if a+b:
                    w=add(w,scale(comb(i,a)*comb(j,b),mul(F[a,b],W[i-a,j-b])))
            W[i,j]=scale(-1,w)
    return F,W
def colored_product(A,B,i,j):
    v=Z
    for a,b in product(range(i+1),range(j+1)):
        v=add(v,scale(comb(i,a)*comb(j,b),mul(A[a,b],B[i-a,j-b])))
    return v
rng=Random(56)
count=[0,0,0]
for _ in range(12):
    A=tuple(rng.randrange(-2,3) for _ in Z)
    B=add(power(A,2),scale(rng.randrange(-2,3),I))
    assert mul(A,B)==mul(B,A)
    r,s=3,2
    E=[mul(power(A,(m&7).bit_count()),power(B,(m>>3).bit_count())) for m in range(1<<(r+s))]
    for a,b in [(-1,0),(0,1),(1,2),(2,4)]:
        Fa,Sa=factor(E,a); Fb,Sb=factor(E,b)
        Wa=inv(Fa)
        Fc,Wc=colored(A,B,r,s,a); Gc,_=colored(A,B,r,s,b)
        direct=convolution(Wa,Fb)
        for m in range(len(E)):
            i,j=(m&7).bit_count(),(m>>3).bit_count()
            assert Fa[m]==Fc[i,j] and Wa[m]==Wc[i,j]
            assert direct[m]==colored_product(Wc,Gc,i,j)
            count[0]+=3
            if m:
                n=m.bit_count()
                assert all(x==0 or a*n<=T[k//N]-T[k%N]<b*n for k,x in enumerate(direct[m]))
                count[1]+=1
        assert convolution(Fa,Sa)==E and convolution(Fb,Sb)==E
        assert convolution(Fa,Wa)==[I]+[Z]*(len(E)-1)
        count[2]+=3
print('round 56:',count,'total',sum(count))
