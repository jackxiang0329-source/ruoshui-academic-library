"""Finite regression of Appendix A; not a proof of GRH or of the external theorems."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import log, sqrt, pi, exp, lgamma
from pathlib import Path
import re, sys
counts=Counter()
# Positive local coefficients: evaluate cyclic orthogonality symbolically via residues.
# The sum of all q-th roots of unity is zero except for the trivial character.
for order in range(1,31):
    for inertia in range(1,order+1):
        if order%inertia: continue
        q=order//inertia
        for a in range(q):
            for g in range(q):
                for j in range(1,6):
                    k=(a*j-g)%q
                    residues=Counter((r*k)%q for r in range(q))
                    # polynomial geometric sum: each distinct root of order q/gcd occurs equally often
                    from math import gcd
                    d=gcd(q,k)
                    assert residues==Counter({i*d:d for i in range(q//d)})
                    assert (len(residues)==1)==(k==0)
                    counts['cyclic_orthogonality']+=1
# Explicit conjugacy lifts and centralizers in S_2 through S_5.
def mul(a,b): return tuple(a[i] for i in b)
def inv(a): return tuple(a.index(i) for i in range(len(a)))
for n in range(2,6):
    G=list(permutations(range(n))); one=tuple(range(n))
    for g in G:
        U={one}; u=g
        while u!=one: U.add(u);u=mul(u,g)
        Z={b for b in G if mul(b,g)==mul(g,b)}
        C={mul(mul(b,g),inv(b)) for b in G}
        assert len(C)*len(Z)==len(G)
        for a in G:
            solutions={b for b in G if mul(mul(inv(b),a),b)==g}
            cosets={frozenset(mul(b,u) for u in U) for b in solutions}
            assert len(cosets)*len(U)==len(solutions)==(len(Z) if a in C else 0)
            counts['conjugacy_lifts']+=1
# Real parts in the local zero count.
for b in range(1,20):
    beta=F(b,20)
    for k in range(-20,21):
        d=F(k,20); realpart=(2-beta)/((2-beta)**2+d*d)
        assert realpart>=F(1,5);counts['zero_real_part']+=1
# Truncated tails are below the analytic infinite-sum integral bound.
for q in range(1,33):
    eta=1/q
    for k in (2,3):
        v=sum(eta/(1+eta*j)**k for j in range(100*q))
        assert v<=eta+1/(k-1)+1e-10;counts['mellin_tail']+=1
    for j in range(100):
        assert log(2+j)<=log(1/eta)+log(2+eta*j)+1e-12
        assert log(2+eta*j)<=1+eta*j
        counts['log_scaling']+=1
# The simple interpolation of the two Mellin bounds.
for j in range(1,401):
    v=F(j,20)
    assert min(1,v**-3)<=8/(1+v)**3; counts['mellin_envelope']+=1
# Explicit logarithmic estimate for j>=3 prime powers.
for j in range(1,300):
    y=exp(j/10)
    assert log(y)/y**(1/6)<=6/exp(1)+1e-12;counts['prime_power_log']+=1
# Bibliography and structure; exact original list of 40 labels.
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=s.index(r'\clearpage\section*{附录\quad 短区间内的素理想}')
b=s.index(r'\section*{参考文献与原文索引}',a)
refs=re.findall(r'\\item\[\{\[([^\]]+)\]\}\]',s[b:])
expected='ACH Alp AlpS ArHa Art24 ATG Ax BH Bom Br BT Che CHNVZ Ded DKSS Dw Edm EGK FM Geom Hall HC Hec Heil Hes Hoe IK Liu LO Lü Mer MM Neu QRH Rie Sta Ste Str Twe Zho'.split()
assert refs==expected
assert s[a:b].count(r'\stmt{原文推论A.1')==1
assert len(re.findall(r'\\textbf\{例[1-4]（',s[a:b]))==4
assert s[b:].count('OAI:')==6
for k,v in counts.items():print(f'{k}: {v}')
print('Total finite checks:',sum(counts.values()))
print('Structure: A.1, four examples, 40 ordered references, six OAI identifiers PASS')
