"""Finite regression checks for Section 10; not a proof of the transfer theorem."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
import sys

def positive(x): return max(0,x)
# Check central/noncentral signs, support confinement and the pointwise strip bound.
cases=0
for bs in [(-2,3),(1,2),(-1,-3)]:
    us=((1,0),(0,1)); C=F(3); G=F(1); M=8
    sigmas=list(product((-1,1),repeat=2)); central=tuple(1 if b>0 else -1 for b in bs)
    def clause(sig,p):
        L=[sum(u*x for u,x in zip(ui,p))+b for ui,b in zip(us,bs)]
        vals=[F(2)+F(i+1,10)-M*si*li for i,(si,li) in enumerate(zip(sig,L))]
        return max(vals+([0] if sig!=central else []))
    assert clause(central,(0,0))<0
    assert all(clause(s,(0,0))>0 for s in sigmas if s!=central)
    for p in product(range(-5,6),repeat=2):
        L=[sum(u*x for u,x in zip(ui,p))+b for ui,b in zip(us,bs)]
        assert positive(min(clause(s,p) for s in sigmas))<=sum(positive(C-M*abs(li)) for li in L)
        for s in sigmas:
            if not all(si*li>0 for si,li in zip(s,L)):
                assert max(0,clause(s,p))>G
        cases+=1
print('strip bound and confinement:', cases, 'points')
# Triangle area and support away from zero, exact rational arithmetic.
n=0
for b,C in product([F(1),F(-2),F(3,2)],[F(1),F(3),F(7,2)]):
    for M in (10,20,40):
        assert M>=2*C/abs(b)
        a=-b-C/M; mid=-b; d=-b+C/M
        assert min(abs(a),abs(d))>=abs(b)/2 and a*d>0
        assert (d-a)*C/2==C*C/M
        n+=1
print('triangle budget:',n,'cases')
# The integer tag split used when a1+a2>=r but max(a1,a2)<r.
n=0
for r in range(1,21):
    for a,b in product(range(r),repeat=2):
        if a+b>=r:
            assert any(1<=r-i<=b for i in range(1,a+1))
            n+=1
print('positive tag split:',n,'cases')
# Exact minimum of max(2-2s,1/2+2s) on [0,1].
s=F(3,8); assert 2-2*s==F(1,2)+2*s==F(5,4)
print('finite cover example: minimum 5/4')
if len(sys.argv)>1:
    s=Path(sys.argv[1]).read_text()
    start=s.index(r'\paperchapter{从谱切分到有限证书}')
    end=s.index(r'\paperchapter{幂次的激活不等式}',start)
    chapter=s[start:end]
    assert re.findall(r'\\tag\{(10\.\d+)\}',chapter)==['10.1','10.2']
    assert re.findall(r'\\stmt\{原文(?:定理|引理)(10\.\d+)',chapter)==['10.1','10.2']
    print('numbered statements and equations: 2 + 2')
