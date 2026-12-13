from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import re, sys
# Tent positivity and coverage condition, exact rational calculations.
n=0
for eta,a,v,s in product([F(1,10),F(1,100),F(1,1000)],[F(1),F(3,2)],[F(1),F(2)],[F(i,100) for i in range(1,201)]):
    W=(1+eta)*v*s-v/eta*abs(s-a)
    assert (W>0)==(abs(1-a/s)<eta*(1+eta))
    if abs(1-a/s)<=eta**2: assert W>=v*s
    n+=1
print('tent checks:',n)
# Highest coefficient via forward finite differences on 1..degree+1.
n=0
for e1,e2,z1,z2,w1,w2 in product(range(4),range(4),[-2,0,3],[-1,2],[-2,0,1],[0,3]):
    d=e1+e2
    import math
    coeff=sum(F((-1)**(d-j)*comb(d,j),math.factorial(d))*(z1+(j+1)*w1)**e1*(z2+(j+1)*w2)**e2 for j in range(d+1))
    assert coeff==w1**e1*w2**e2
    n+=1
print('shared interpolation checks:',n)
# Exponents: m^(2+60xi)/X -> 0 under a=1/2-delta and xi=delta/1000.
for delta in [F(i,100000) for i in range(1,100)]:
    xi=delta/1000
    assert (2+60*xi)*(F(1,2)-delta)<1
    assert (2+50*xi)*(F(1,2)-delta)<1
print('scale exponent checks: 99 parameter pairs')
# Stage depth and successive-depth separation.
for old,new in [(F(1,2),F(1,5)),(F(1,5),F(1,16))]: assert F(4,5)*old>F(11,10)*new
for tau,eps in product([F(1,10),F(1,2),F(1)],[F(1,100),F(1,1000)]):
    u=3*tau/4
    depths=[u-b*eps for b in (2,3,4)]
    assert u-5*eps<depths[-1]-eps/4
    assert depths[0]+eps/4<3*tau*(1-eps)/4
    assert all(depths[i]-eps/4>depths[i+1]+eps/4 for i in (0,1))
print('depth separation checks: 8')
s=Path(sys.argv[1]).read_text(); ch=s.split(r'\paperchapter{从素数超额到精确副本}',1)[1].split(r'\paperchapter{单个数位的重数与信息贡献}',1)[0]
assert re.findall(r'\\tag\{(12\.\d+)\}',ch)==[f'12.{i}' for i in range(1,7)]
assert all(x in ch for x in ['原文引理12.1','原文引理12.2','原文推论12.3'])
print('structure: 3 statements, 6 numbered equations')
