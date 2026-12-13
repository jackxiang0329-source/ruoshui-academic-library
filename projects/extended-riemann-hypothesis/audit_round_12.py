"""Finite checks for sections 15–16; not a proof of spectral extension results."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys, math
import mpmath as mp
mp.mp.dps=45
# Exact splitting, uniqueness of residues, box alphabet size.
count=0
for L in (2,3,5,10,100):
    for x in range(-8,9):
        pairs={(a%L,(x-a)%L) for a in range(L)}
        assert len(pairs)==L and all((a+b-x)%L==0 for a,b in pairs)
        count+=1
assert len({x-a for x in range(-2,3) for a in range(100)})==104
print('Exact split residue sets:',count)
# pointwise identity and wall lower bounds
count=0
for u,a,b in product(range(8),repeat=3):
    assert max(u,a)+max(u,b)-u-max(u,a,b)==max(0,min(a,b)-u)
    count+=1
print('Support max/min identities:',count)
count=0
for L in (2,5,20,100):
    for x,y in product(range(-15,16),repeat=2):
        ha=max(0,-L*x+2*abs(y)); hb=max(0,L*x+2*abs(y))
        assert min(ha,hb)==max(0,2*abs(y)-L*abs(x))
        if x<=0: assert ha*ha>=x*x+y*y
        if x>=0: assert hb*hb>=x*x+y*y
        count+=1
print('Wall pointwise tests:',count)
for L in (2,5,20,100,1000):
    a=mp.atan(mp.mpf(2)/L)
    val=2*mp.quad(lambda u: 2*mp.cos(u)-L*mp.sin(u),[0,a])
    assert abs(val-2*(mp.sqrt(L*L+4)-L))<mp.mpf('1e-40')
    assert val<=mp.mpf(4)/L
print('Wall integrals: 5')
count=0
for sx,sy,ax,ay in product(range(1,8),range(1,8),range(-4,1),range(1,5)):
    aw=F(sx*ax+sy*ay,sx+sy)
    assert F(sx,sx+sy)==(ay-aw)/(ay-ax)
    count+=1
print('Slope fraction tests:',count)
# regular bipartite matching for d=1, L=2 over small prime fields
count=0
for q in (2,3,5,7):
    A=[a for a in product(range(q),repeat=2) if any(a)]
    for v in range(q):
        adj={a:[b for b in A if sum(x*y for x,y in zip(a,b))%q==v*v%q] for a in A}
        deg={len(bs) for bs in adj.values()}; assert len(deg)==1 and next(iter(deg))>0
        match={}
        def aug(a,seen):
            for b in adj[a]:
                if b in seen: continue
                seen.add(b)
                if b not in match or aug(match[b],seen): match[b]=a; return True
            return False
        assert all(aug(a,set()) for a in A) and len(match)==len(A)
        count+=1
print('Small-field perfect matchings:',count)
for T in (1,2,3,5,10,100,1000):
    T=mp.mpf(T)
    val=mp.quad(lambda u:(u-1)/(2*(1+u*u)**mp.mpf('1.5')),[1,T])
    formula=(mp.sqrt(2)-(T+1)/mp.sqrt(T*T+1))/2
    assert abs(val-formula)<mp.mpf('1e-40')
    assert -mp.mpf('1e-40')<= (mp.sqrt(2)-1)/2-formula <=1/(2*T)
print('Reflection integrals and tail bounds: 7')
text=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
for n in ['15.1','15.2','15.3']+[f'16.{j}' for j in range(1,10)]:
    assert any(f'原文{k}{n}' in text for k in ('引理','推论','定义','定理','断言')),n
for n in ['15.1','16.1','16.2','16.3']: assert text.count(r'\tag{'+n+'}')==1,n
print('Structure: 12 numbered statements, 4 numbered equations')
