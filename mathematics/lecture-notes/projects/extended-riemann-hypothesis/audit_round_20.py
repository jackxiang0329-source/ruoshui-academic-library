"""Finite checks for Section 5, not a proof of the two bounds or ERH."""
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from collections import Counter
from pathlib import Path
import math,re,sys
counts={}
# Exact loss accounting, including negative excess.
count=0
for n,r,u,l,h in product(range(1,6),range(8),range(5),range(5),range(3)):
    j=h-l; blow=u+3; low=j+3; final=low+r
    assert Q(final-h-blow,n)==Q(r-u-l,n)
    count+=1
counts['excess identity']=count
# Horizontal budget; verify integral by numerical quadrature.
count=0
N=4096
angles=[-math.pi/2+(k+.5)*math.pi/N for k in range(N)]
integ=math.pi/(2*N)*sum(math.cos(t) for t in angles)
assert abs(integ-1)<1e-7
for a,v,h,s in product(range(7),range(1,6),range(4),range(1,5)):
    assert abs(max(v-a,0)*integ-max(v-a,0))<1e-6
    assert abs((1+h)/s*integ*(2*v>=a)-(1+h)/s*(2*v>=a))<1e-6
    count+=1
counts['segment budget']=count
# Inductive horizontal bounds in Example 5.2, exact rational grid.
count=0
for m in range(2,15):
    for k in range(10):
        beta=Q(1,m)+Q(k,10)*(Q(1,m-1)-Q(1,m))
        for j in range(2,m+1):
            for z in range(11):
                s=1-(m-j)*beta+Q(z,10)*(j*beta-(1-(m-j)*beta))
                if s>j*beta:continue
                s1=s-beta;s2=s-(j-1)*beta
                assert s1>=1-(m-j+1)*beta>0
                assert s2>=1-(m-1)*beta>0
                count+=1
counts['tag induction']=count
# Reverse carries: all short power sums in a bounded exponent range
# must be found by reversing the canonical base-p representation.
def canonical(n,p):
    ans=[];j=0
    while n:
        n,d=divmod(n,p);ans.extend([j]*d);j+=1
    return tuple(ans)
def reverse_states(c,p,M):
    seen={c};pending=[c]
    while pending:
        v=pending.pop()
        if len(v)+p-1>M:continue
        for j in set(v):
            w=list(v);w.remove(j);w.extend([j-1]*p);w=tuple(sorted(w))
            if w not in seen:seen.add(w);pending.append(w)
    return seen
count=0
for p in (2,3,5,7):
    M=6
    for k in range(M+1):
        for tup in combinations_with_replacement(range(6),k):
            n=sum(p**i for i in tup)
            assert tup in reverse_states(canonical(n,p),p,M)
            count+=1
counts['reverse carries']=count
# Finite Laurent-polynomial Frobenius; no infinite-tail assertion.
count=0
for p in (2,3,5,7):
    for coeff in product(range(p),repeat=3):
        poly={i-1:a for i,a in enumerate(coeff) if a}
        power={0:1}
        for _ in range(p):
            out=Counter()
            for i,a in power.items():
                for j,b in poly.items():out[i+j]+=a*b
            power={k:v%p for k,v in out.items() if v%p}
        assert power=={p*i:a for i,a in poly.items()}
        count+=1
counts['Frobenius']=count
# Exact exponent slack (2+c*xi)*(1/2-delta)<1.
count=0
for i in range(1,100):
    d=Q(i,100000);xi=d/1000
    for c in (12,50,60):
        assert (2+c*xi)*(Q(1,2)-d)<1
        count+=1
counts['parameter slack']=count
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text(); a=s.index(r'\paperchapter{每个输出的超额及其上下界}'); b=s.index(r'\paperchapter{',a+10); c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==4
assert re.findall(r'\\tag\{(5\.\d+)\}',c)==[f'5.{i}' for i in range(1,7)]
assert len(re.findall(r'\\stmt\{原文',c))==6
assert all(f'算例{i}。' in c for i in range(1,4))
for k,v in counts.items():print(f'{k}: {v} passed')
print('structure: 4 subsections, 6 statements, 6 equations, 3 examples')
