"""Finite regression checks for Section 12; not an independent proof of ERH."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log, exp, comb
from pathlib import Path
import re, sys
counts=Counter()
# Exact support and core of the low tents.
for e,a,v,t in product([Q(1,5),Q(1,10),Q(1,20),Q(1,50),Q(1,100)],range(1,9),[Q(1,3),Q(1),Q(2)],range(-20,21)):
    s=a*(1+Q(t,100));b=e*(1+e);w=(1+e)*v*s-v/e*abs(s-a)
    assert (w>0)==(a/(1+b)<s<a/(1-b))
    assert w<=(1+e)*v*s
    counts['tent support']+=1
for e,a,v,t in product([Q(1,5),Q(1,10),Q(1,20),Q(1,50)],range(1,6),range(1,6),range(-10,11)):
    s=a*(1+Q(t,10)*e**3);w=(1+e)*v*s-v/e*abs(s-a)
    assert w>=v*s
    counts['tent core']+=1
# Exact Lagrange coefficient functionals at equally spaced nodes.
def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
for n in range(1,13):
    pol=[]
    for i in range(1,n+1):
        l=[Q(1)]
        for j in range(1,n+1):
            if j!=i:l=mul(l,[Q(-j,i-j),Q(1,i-j)])
        pol.append(l)
    for k,j in product(range(n),repeat=2):
        assert sum(l[k]*i**j for i,l in enumerate(pol,1))==int(k==j)
        counts['Lagrange moments']+=1
# Direct polynomial evaluation and exact leading-coefficient extraction, including zero values.
for z1,z2,w1,w2,a,b in product(range(-2,3),range(-2,3),range(-2,3),range(-2,3),range(4),range(4)):
    d=a+b
    values=[(z1+c*w1)**a*(z2+c*w2)**b for c in range(1,d+2)]
    from math import factorial
    diff=sum((-1)**(d-j)*comb(d,j)*v for j,v in enumerate(values))
    assert diff==factorial(d)*w1**a*w2**b
    counts['shared coefficient']+=1
# Exact labels, not residues: indicator polynomials on distinct integer alphabets.
for n in range(2,11):
    for u,v in product(range(n),repeat=2):
        p=Q(1)
        for w in range(n):
            if w!=u:p*=Q(v-w,u-w)
        assert p==int(u==v)
        counts['exact label indicators']+=1
# Integer boxes: exact upper bounds on the cardinality ratio and uniform shift inclusion.
for R,e,d in product(range(1,81),[Q(1,100),Q(1,20),Q(1,10),Q(1,2)],range(1,9)):
    Rp=R*(1+e); ratio=Q(2*(Rp.numerator//Rp.denominator)+1,2*R+1)
    assert 1<=ratio<=1+e
    assert 0<=d*log(float(ratio))<=d*float(e)+1e-12
    counts['box cardinality']+=1
# Uniform slope separations in every pass.
for tau,e in product([Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(1)], [Q(1,k) for k in range(20,101)]):
    u=3*tau/4
    assert u*(1-e)-(u-Q(7,4)*e)>=e
    for b in (2,3):assert (u-(b+Q(1,4))*e)-(u-(b+Q(3,4))*e)==e/2
    assert (u-Q(17,4)*e)-(u-5*e)==Q(3,4)*e
    counts['depth gaps']+=1
for delta in [Q(1,i) for i in range(3,501)]:
    xi=delta/1000
    assert (2+60*xi)*(Q(1,2)-delta)<1
    counts['parameter exponent']+=1
# Explicit numerical examples and final error exponents.
assert [(2+3*c)**2*(-1+5*c) for c in range(1,5)]==[100,576,1694,3724]
assert 3724-3*1694+3*576-100==6*45
assert Q(2,40)-Q(1,2)/2==Q(-1,5)
assert 2+Q(2,40)-Q(1,8)*48/2==Q(-19,20)
# Verify every geometric phase and original numbered statement/formula is retained.
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text();a=s.index(r'\paperchapter{从素数超额到精确副本}');b=s.index(r'\paperchapter{',a+20);c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==4
assert len(re.findall(r'\\stmt\{',c))==3
assert all(c.count(r'\tag{12.'+str(i)+'}')==1 for i in range(1,7))
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for k,v in counts.items():print(f'{k}: {v}')
print('total:',sum(counts.values()),'finite checks passed; structural checks passed')
