"""Finite checks of Section 8; not an independent proof of ERH."""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, sin, pi, sqrt, log, exp
from pathlib import Path
import re,sys
counts={}
# A direction dependent shell: positive homogeneous gauges on rational rays.
n=0
for q,a,b,j,s,r in product((2,3,5,7,11),(1,2,3),(1,2,5),range(6),range(-3,4),range(-3,4)):
    if s==r==0: continue
    gauge=max(a*abs(s),b*abs(r)); lo=Q(1,gauge); hi=q*lo
    assert hi/lo==q
    assert gauge*q**j*lo==q**j and gauge*q**j*hi==q**(j+1)
    assert q**j*hi==q**(j+1)*lo
    n+=1
counts['shell_dilation']=n
# Piecewise affine cutoffs: quantitative L choice and shrinking annuli.
n=0
for q,e,alpha,beta in product((2,3,5,7),(Q(1,4),Q(1,10),Q(1,100)),(1,2,4),(1,3,5)):
    L=q*max(alpha,beta)/e
    for k in range(101):
        rho=1+(q-1)*Q(k,100)
        H=max(alpha*rho,beta*rho)
        assert min(H,L*max(0,rho-1+e),L*max(0,q+e-rho))==H
        n+=1
    for rho in (0,1-2*e,1-e,q+e,q+2*e):
        assert min(max(alpha*rho,beta*rho),L*max(0,rho-1+e),L*max(0,q+e-rho))==0
        n+=1
counts['shell_cutoff']=n
# Finite field indicator polynomial, including characteristic 2.
n=0
for q in (2,3,5,7,11,13,17,19,23,29):
    for a,x in product(range(q),repeat=2):
        coeff=[(int(j==0)-comb(q-1,j)*pow(-a,q-1-j,q))%q for j in range(q)]
        assert sum(c*pow(x,j,q) for j,c in enumerate(coeff))%q==int(a==x)
        n+=1
counts['indicator_decoding']=n
# Error calculus and simultaneous positive-part deficits.
n=0
for h,e1,e2 in product((1,2,3,4,5,8,9,25),(Q(1,10),Q(1,100),Q(1,1000)),(Q(1,10),Q(1,100),Q(1,1000))):
    e=max(e1,e2); assert 3*(3*h*3*e1+3*h*3*e2)<=54*h*e; n+=1
counts['error_propagation']=n
n=0
for s,r,g in product(range(-10,11),range(-10,11),range(11)):
    assert max(s-g,0)+max(r-g,0)>=max(max(0,s,r)-g,0); n+=1
counts['joint_deficit']=n
# Half-perimeter angular normalization and shell integral with nonconstant gauge.
n=0
for q,a,b in product((2,3,5,7),(1,2,3),(1,2,4)):
    N=16384
    norm=0.0; tri=0.0
    for k in range(N):
        phi=(k+.5)*2*pi/N; s=cos(phi);r=sin(phi);rho=max(a*abs(s),b*abs(r));lo=1/rho;hi=q/rho
        norm+=max(0,s)*log(hi/lo)*pi/N
        tri+=max(0,s,r)*log(hi/lo)*pi/N
    assert abs(norm-log(q))<1e-6
    assert abs(tri-(2+sqrt(2))/2*log(q))<1e-6
    n+=1
counts['angular_normalization']=n
# Finite Frobenius binomial identity, not formal-variable fixed point.
n=0
for p in (2,3,5,7,11,13):
    for x in range(p):
        coeff=[(comb(p,j)*pow(x,p-j,p)*(-1)**j+int(j==p))%p for j in range(p+1)]
        assert coeff==[x]+[0]*p;n+=1
counts['formal_frobenius']=n
# Source structure.
s=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').read_text()
a=s.index(r'\paperchapter{有限张量的径向探测}');b=s.index(r'\paperchapter{',a+20);c=s[a:b]
assert len(re.findall(r'\\subsection\{',c))==3
assert len(re.findall(r'\\stmt\{(?:定义|定理|推论|例) 8\.[1-4]',c))==4
assert re.findall(r'\\tag\{(8\.\d+)\}',c)==['8.1','8.2']
assert '恰由每个 $i$ 的一项' in c and '对每个 $i$ 包含一项' not in c
assert len(re.findall(r'\\textbf\{例[1-5]（',c))==5
for k,v in counts.items():print(k,v)
print('total',sum(counts.values()),'all checks passed; structure passed')
