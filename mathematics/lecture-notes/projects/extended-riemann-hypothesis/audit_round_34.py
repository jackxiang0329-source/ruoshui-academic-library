"""Finite exact regression for section 19. Not an independent ERH proof."""
from itertools import product
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import sys
from collections import Counter
count=Counter()
def ck(cond,name):
    assert cond,name
    count[name]+=1
Z=(0,)*9; I=(1,0,0,0,1,0,0,0,1)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(a,c): return tuple(c*x for x in a)
def mul(a,b): return tuple(sum(a[3*i+k]*b[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
def times(A,B):
    C={}
    for a,x in A.items():
        for b,y in B.items():
            if not a&b: C[a|b]=add(C.get(a|b,Z),mul(x,y))
    return {k:v for k,v in C.items() if v!=Z}
def inv(A,h):
    U={k:v for k,v in A.items() if k}; V={0:I}; W={0:I}
    for j in range(1,h+1):
        V=times(V,U)
        for k,v in V.items(): W[k]=add(W.get(k,Z),sc(v,(-1)**j))
    return {k:v for k,v in W.items() if v!=Z}
def project(m,n,t,lo,hi):
    return tuple(v if (lo is None or t[i//3]-t[i%3]>=n*lo) and (hi is None or t[i//3]-t[i%3]<n*hi) else 0 for i,v in enumerate(m))
def fac(E,h,t,cuts):
    bounds=list(reversed(list(zip([None]+cuts,cuts+[None])))); F=[{0:I} for _ in bounds]
    for n in range(1,h+1):
        P={0:I}
        for A in F: P=times(P,A)
        for b in range(1,1<<h):
            if b.bit_count()!=n: continue
            R=add(E.get(b,Z),sc(P.get(b,Z),-1))
            for A,(lo,hi) in zip(F,bounds):
                x=project(R,n,t,lo,hi)
                if x!=Z: A[b]=x
    return F,bounds
def exponential(Ms):
    E={0:I}
    for j,M in enumerate(Ms): E=times(E,{0:I,1<<j:M})
    return E
# Test factorization, refinement, inverse supports for noncommuting letters too.
M=(1,2,0,0,-1,1,1,0,0); N=(0,1,2,1,1,0,0,0,-1); L=(0,0,0,1,0,0,0,1,0)
for t,letters in product([(0,1,3),(-2,0,5),(0,0,1)],product([M,N,L],repeat=3)):
    E=exponential(letters); h=len(letters)
    for cuts in [[Q(-1),Q(0),Q(1)],[Q(-1,2),Q(3,2)]]:
        F,B=fac(E,h,t,cuts); P={0:I}
        for A,(lo,hi) in zip(F,B):
            P=times(P,A); AI=inv(A,h)
            ck(times(A,AI)=={0:I},'inverse')
            for C in [A,AI]:
                for b,v in C.items():
                    if b: ck(project(v,b.bit_count(),t,lo,hi)==v,'support')
        ck(P==E,'factorization')
        coarse,_=fac(E,h,t,[cuts[0]])
        q={0:I}
        for A in F[:-1]:q=times(q,A)
        ck(coarse==[q,F[-1]],'refinement')
# Commuting pure positive/negative shift letters on an integer lattice of cells.
for t in [(0,1,2),(0,2,4),(0,3,6)]:
    for m in [L,tuple(reversed(L))]:
        for c in [-2,-1,1,3]:
            for h in [2,3,4]:
                E=exponential([sc(m,c)]*h); F,B=fac(E,h,t,[Q(-1,2),Q(1,2)])
                ck(inv(F[1],h).get((1<<h)-1,Z)==Z,'one_slot')
# P and Hasse derivatives, exact integer coefficients, including in torsion.
def pol(k):
    n=2*k-1; a=[0]*(n+1)
    for u in range(k,n+1):
        for v in range(n-u+1): a[u+v]+=comb(n,u)*comb(n-u,v)*(-1)**v
    return a
for k in range(2,31):
    a=pol(k); n=len(a)-1
    ck(sum(abs(x) for x in a)<=3**n,'coefficient_bound')
    for i in range(n+1):
        h0=a[i]; h1=sum(a[j]*comb(j,i) for j in range(i,n+1))
        ck(h1==(1-h0 if i==0 else -(-1)**i*h0),'Hasse')
        if i<k: ck(h0==0 and h1==(1 if i==0 else 0),'vanishing')
# Bit identity using idempotents of rank one, powers of E and cutoff windows.
for u,v in product(range(-2,3),repeat=2):
    # M = a b^T, b^T a=1, valid even modulo a composite.
    aa=(1,u,v); bb=(1,0,0); m=tuple(x*y for x in aa for y in bb)
    ck(mul(m,m)==m,'idempotent')
    for k in [2,3]:
        h=2*k-1; E=exponential([m]*h); a=pol(k)
        for cut in [Q(-1),Q(0),Q(1,2),Q(1)]:
            F,_=fac(E,h,(0,1,3),[cut]); S=F[1]; W=inv(F[0],h); R=Z
            for n in range(1,h+1): R=add(R,sc(S.get((1<<n)-1,Z),a[n]))
            for i in range(k,h+1):
                R=add(R,mul(W.get((1<<i)-1,Z),add(sc(I,-a[i]),sc(m,(1+(-1)**i)*a[i]))))
            ck(R==m,'bit_identity')
# Exact clock stability and multi-color costs.
for delta in [Q(1,10),Q(1,20),Q(1,100)]:
    for ep,eq,sp,sq in product([-delta,0,delta],[-delta,0,delta],range(-3,4),range(-3,4)):
        lp=1+ep; tp=Q(sp,1)/lp; change=Q(sp+sq,1)/(lp+eq)-tp
        ck(change==(sq-tp*eq)/(lp+eq),'clock_identity')
        ck(abs(change-sq)<=delta*(abs(tp)+2*abs(sq))/(1-2*delta),'clock_bound')
for eta in product(range(5),repeat=3):
    r=sum(eta)
    if not r:continue
    ck(r+1<=prod(x+1 for x in eta)<=(r+1)**3,'color_count')
    for rho in product(*(range(x+1) for x in eta)):
        ck(prod(comb(x,y) for x,y in zip(eta,rho))<=r**sum(rho),'color_weight')
if len(sys.argv)>1:
    s=Path(sys.argv[1]).read_text(); a=s.index(r'\paperchapter{按角位移有序分解}'); b=s.index(r'\paperchapter{',a+20); ch=s[a:b]
    assert ch.count(r'\subsection{')==4 and ch.count(r'\stmt{原文引理19.')==4
    assert all(r'\tag{19.'+str(i)+'}' in ch for i in (1,2))
    assert ch.count(r'\textbf{例')==5 and '图19.1' in ch
for k,v in sorted(count.items()): print(k,v)
print('TOTAL',sum(count.values()))
