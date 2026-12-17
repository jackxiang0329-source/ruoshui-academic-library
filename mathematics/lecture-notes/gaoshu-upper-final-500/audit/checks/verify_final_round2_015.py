"""第十五批：端点相容和一元积分方差的独立回归。"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import sympy as S

x,t=S.symbols("x t", real=True)
checks=0
def eq(a,b):
    global checks
    assert S.expand(a-b)==0,(a,b)
    checks+=1

for f in (S.S(1), t, t*t, 2*t**3-t+1, (t-1)**6, 1-2*t):
    u=S.expand(S.integrate((x-t)**3*f,(t,0,x))+S.integrate((t-x)**3*f,(t,x,1)))
    eq(S.diff(u,x,4),12*f.subs(t,x))
    for k in range(0,4):
        eq(S.diff(u,x,k).subs(x,1)+sum(S.diff(u,x,j).subs(x,0)/factorial(j-k) for j in range(k,4)),0)
w=S.symbols("a:4")
P=sum(w[i]*x**i for i in range(4))
mat=S.Matrix([[S.diff(S.diff(P,x,k).subs(x,1)+sum(S.diff(P,x,j).subs(x,0)/factorial(j-k) for j in range(k,4)), z) for z in w] for k in range(4)])
assert mat.det()!=0
checks+=1

def add(a,b): return [x+y for x,y in zip(a,b)]
def i(a,l,r): return sum(v*(r**(k+1)-l**(k+1))/(k+1) for k,v in enumerate(a))
def scale(a,s): return [s*v for v in a]
def mul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for j,v in enumerate(a):
        for k,w in enumerate(b):r[j+k]+=v*w
    return r
def cov(a,b,l,r):
    return i(mul(a,b),l,r)/(r-l)-i(a,l,r)*i(b,l,r)/(r-l)**2

# Cubic f with derivative a Bernstein combination of three slopes in [-1,1].
for v in product((Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)),repeat=3):
    d=[Q(0)]*3
    for k,val in enumerate(v):
        for j in range(3-k):
            d[k+j]+=val*comb(2,k)*(-1)**j*comb(2-k,j)
    f=[Q(2,7)]+[z/(k+1) for k,z in enumerate(d)]
    u=add([Q(0),Q(1),Q(0),Q(0)],f)
    z=add([Q(0),Q(1),Q(0),Q(0)],scale(f,-1))
    C=cov(u,z,Q(0),Q(1))
    diff=i(d,Q(1,4),Q(3,4))
    assert C==Q(1,12)-cov(f,f,Q(0),Q(1))
    assert C>=(Q(1,4)-diff**2)/16>=0
    assert (C==0)==(v==(Q(1),)*3 or v==(Q(-1),)*3)
    checks+=3
print(f'第十五批：{checks} 项精确符号或有理断言通过。')

