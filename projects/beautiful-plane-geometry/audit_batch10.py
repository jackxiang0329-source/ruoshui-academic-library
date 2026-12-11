"""第十批有限整数回归，不代替一般证明。"""
from itertools import product
n=0
for x,y,z in product(range(1,13),repeat=3):
    p,q,t=x+y+z,x*y+y*z+z*x,x*y*z
    D=(x-y)**2*(y-z)**2*(z-x)**2
    assert D==p*p*q*q-4*q**3-4*p**3*t-27*t*t+18*p*q*t
    assert p**3-4*p*q+9*t>=0
    assert p*p*q*q+2*p*q*t+9*t*t-4*p**3*t==D+4*(q**3-4*p*q*t+9*t*t)
    L=p*q-t
    W=8*p**3*t-L*L-20*L*t+8*t*t
    assert 16*p**3*t*D==L*(L-8*t)**3-W*W
    n+=4
print(f"第十批有限整数回归：{n}次比较通过")
