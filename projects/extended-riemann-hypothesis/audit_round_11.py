"""Finite regression checks for sections 13–14, not a proof of the ERH."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import sqrt, log
import re, sys
import mpmath as mp
# Unique mixed-sign generators of q^j ideals, with residue digits 0..q-1.
count=0
for q in (2,3,5,7):
    for signs in product((-1,1), repeat=3):
        beta=[1]+[signs[j-1]*q**j for j in range(1,4)]
        values={(sum(a*b for a,b in zip(ds,beta)))%q**4 for ds in product(range(q),repeat=4)}
        assert len(values)==q**4
        count+=1
print('mixed-sign digit bijections:',count)
# Complete enumeration of three shares modulo q^N for small q; check successive carries.
count=0
for q in (2,3,5):
    m,N=1,3
    M=q**N
    for y,o1,o2,U1,U2 in product(range(q),range(q),range(q),range(M),range(M)):
        w=y-q*o1-q*q*o2
        U3=(w-U1-U2)%M
        shares=(U1,U2,U3)
        assert (sum(u%q for u in shares)-y)%q==0
        for j in (1,2):
            prior=y-(q*o1 if j==2 else 0)-sum(u%(q**j) for u in shares)
            assert prior%q**j==0
            oj=(o1,o2)[j-1]
            assert (sum((u//q**j)%q for u in shares)-prior//q**j+oj)%q==0
        assert (w-sum(shares))%M==0
        count+=1
print('successive share/carry checks:',count)
# Support and aperture profile exact rational calculations.
count=0
for L,t,s in product((20,100,1000),(Q(i,1000) for i in range(1700,3301)),(Q(1,2),Q(1),Q(2))):
    r=t*s
    a=L*(2*s-r); b=L*(-3*s+r)
    h=max(0,a,b)
    f=min(s,max(0,2*s-a),max(0,2*s-b))
    assert f/s==min(1,max(0,2-h/s))
    if 2<=t<=3: assert h==0 and f==s
    if t<=2-Q(2,L) or t>=3+Q(2,L): assert f==0
    if h<=Q(3,4)*s: assert f==s and Q(19,10)<=t<=Q(31,10)
    count+=1
print('aperture/support checks:',count)
mp.mp.dps=45
D=(3/mp.sqrt(10)-2/mp.sqrt(5))/2
assert abs(mp.quad(lambda x:1/(2*(1+x*x)**mp.mpf('1.5')),[2,3])-D)<mp.mpf('1e-40')
for L in (20,100,1000,10000):
    I=mp.quad(lambda t:min(1,max(0,2-L*max(0,2-t,t-3)))/(2*(1+t*t)**mp.mpf('1.5')),[2-mp.mpf(2)/L,2-mp.mpf(1)/L,2,3,3+mp.mpf(1)/L,3+mp.mpf(2)/L])
    assert 0<I-D<=mp.mpf(2)/L
print('aperture integral and 4 taper integrals: passed; Delta=',mp.nstr(D,15))
# AM-GM optimum for the error model.
count=0
for R,k in product((1,4,100,10000),(Q(1,10),Q(1,2),Q(1),Q(2),Q(10))):
    opt=Q(1,int(sqrt(R))); tau=k*opt
    if tau<=1:
        assert tau+1/(R*tau)>=2*opt
        count+=1
print('precision balance checks:',count)
# Verify the explicit finite examples and preservation of the original source numbering.
assert (2-3+9*2)==17
assert 11-3*2-9== -4 and (8+7+8+4)%27==0
s=Path(sys.argv[1]).read_text()
ch13=s.split(r'\paperchapter{单个数位的重数与信息贡献}',1)[1].split(r'\paperchapter{各数位的组装}',1)[0]
ch14=s.split(r'\paperchapter{各数位的组装}',1)[1].split(r'\paperchapter{按方向分割整数信号}',1)[0]
assert re.findall(r'\\tag\{(13\.\d+)\}',ch13)==['13.1','13.2']
assert re.findall(r'\\tag\{(14\.\d+)\}',ch14)==[f'14.{i}' for i in range(1,9)]
assert all(x in ch13 for x in ('原文定义13.1','原文定理13.2'))
assert all(x in ch14 for x in ('原文引理14.1','原文引理14.2','原文命题14.3'))
print('structure: 5 numbered statements, 10 numbered equations')
