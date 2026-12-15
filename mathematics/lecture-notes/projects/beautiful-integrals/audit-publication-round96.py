"""Finite exact and high-precision regressions for the symmetric Mellin kernel."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from functools import lru_cache
import mpmath as mp
mp.mp.dps=70
tol=mp.mpf('1e-45'); counts={}; maxerr=mp.mpf(0)
def check(name,ok):
    assert ok,name
    counts[name]=counts.get(name,0)+1
def equal(name,a,b):
    global maxerr
    e=abs(a-b)/max(1,abs(b)); check(name,e<tol); maxerr=max(maxerr,e)
@lru_cache(None)
def B(n,s):
    return sum((-1)**j*comb(n,j)*F(1,(j+1)**s) for j in range(n+1))
def det(rows):
    a=[list(r) for r in rows]; ans=F(1)
    for i in range(len(a)):
        if not a[i][i]: return F(0)
        z=a[i][i]; ans*=z
        for j in range(i+1,len(a)):
            f=a[j][i]/z
            for k in range(i+1,len(a)): a[j][k]-=f*a[i][k]
            a[j][i]=F(0)
    return ans
# Exact ordered minors of the Newton coefficient matrix and truncated Gram kernel.
for r in (1,2,3):
    for ss in combinations(range(1,5),r):
        for nn in combinations(range(6),r):
            check('Newton minor',det([[B(n,s) for n in nn] for s in ss])>0)
        for tt in combinations(range(1,5),r):
            check('finite kernel minor',det([[sum(B(n,s)*B(n,t) for n in range(8)) for t in tt] for s in ss])>0)
# Enumerate shuffle positions independently of the grouped coefficient formula.
def choose(a,b): return comb(a,b) if 0<=b<=a else 0
for k in range(1,6):
    for m in range(1,5):
        counts_word={}; L=k+m-1
        for bits in product('01',repeat=k-1):
            word=''.join(bits)+'1'
            for pos in combinations(range(L),m-1):
                selected=set(pos); it=iter(word)
                v=''.join('1' if i in selected else next(it) for i in range(L))
                counts_word[v]=counts_word.get(v,0)+1
        for bits in product('01',repeat=L-1):
            v=''.join(bits)+'1'; h=v.count('1'); r=len(v)-len(v.rstrip('1'))
            check('shuffle multiplicity',counts_word.get(v,0)==choose(h,m-1)-choose(h-r,m-1-r))
        check('shuffle total',sum(counts_word.values())==2**(k-1)*comb(L,m-1))
# Exact rational finite differences for integer parameters; complex cases by high precision.
def bn(n,s):
    return mp.fsum((-1)**j*comb(n,j)*mp.power(j+1,-s) for j in range(n+1))
def const(s,d):
    a=mp.re(s); p=a-1
    return (1 if p<=0 else mp.gamma(1-d)*(p/(mp.e*d))**p)/abs(mp.gamma(s))
for s in (mp.mpf('.5'),mp.mpf(1),mp.mpf(2),mp.mpf('3.5'),mp.mpc('.75','.5'),mp.mpc('2.25','-.4')):
    for d in (mp.mpf('.125'),mp.mpf('.25')):
        C=const(s,d)
        for n in (1,2,4,8,16,32):
            z=bn(n,s)
            check('coefficient bound',abs(z)<=C*mp.mpf(n)**(d-1)+tol)
    # Direct integral for the finite difference, using stable expm1.
    for n in (0,2,5):
        z=mp.quad(lambda t:4*t**(4*s-1)*mp.exp(-t**4)*(-mp.expm1(-t**4))**n,[0,1,2,mp.inf])/mp.gamma(s)
        equal('direct coefficient integral',z,bn(n,s))
for s,w,ref in [(mp.mpf(1),v,v*mp.zeta(v+1)) for v in (mp.mpf('.5'),mp.mpf(1),mp.mpf(2),mp.mpc('1.25','.4'))]+[(mp.mpf(2),mp.mpf(2),mp.mpf(17)/4*mp.zeta(4))]:
    d=mp.mpf('.25')
    for N in (1,4,16,32):
        partial=mp.fsum(bn(n,s)*bn(n,w) for n in range(N+1))
        bound=const(s,d)*const(w,d)*mp.mpf(N)**(2*d-1)/(1-2*d)
        check('Newton tail bound',abs(ref-partial)<=bound+tol)
# Direct complex one-variable Mellin identity on the s=1 slice.
for w in (mp.mpf(1),mp.mpf(2),mp.mpc('1.5','.3')):
    val=mp.quad(lambda v:v**w*mp.exp(-v)/(-mp.expm1(-v)),[0,1,mp.inf])/mp.gamma(w)
    equal('zeta slice integral',val,w*mp.zeta(w+1))
print(counts)
print(f'{sum(counts.values())} assertions passed; dps={mp.mp.dps}; max normalized comparison error={mp.nstr(maxerr,12)}')
