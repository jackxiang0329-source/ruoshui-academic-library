#!/usr/bin/env python3
"""PD028: verify the separator, exact branch constraints and realizability."""
import itertools
from fractions import Fraction as Q
import sympy as S

L=S.symbols('L', real=True)
xp=S.symbols('x', positive=True)
xn=S.symbols('x', negative=True)
n=0
def check(v):
    global n
    assert v
    n+=1
for x in (xp,xn):
    check(S.simplify(S.diff(x*S.Abs(x)/4,x)-S.Abs(x)/2)==0)
    check(S.diff(L*x*x/2,x,2)==L)
    check(S.diff(-x**3,x)==-3*x*x)
expected={("lower","lower"):S.FiniteSet(0),
          ("lower","upper"):S.Interval(1,S.oo),
          ("upper","lower"):S.Interval(-S.oo,-1),
          ("upper","upper"):S.EmptySet}
branches=[("lower",S.Interval(0,S.oo),S.Interval(-S.oo,0)),
          ("upper",S.Interval(-S.oo,-1),S.Interval(1,S.oo))]
for left,right in itertools.product(branches,repeat=2):
    check(left[1].intersect(right[2])==expected[left[0],right[0]])
for i in range(-45,46):
    a=Q(i,10)
    for t in (Q(1,100),Q(2,5),Q(999,1000)):
        test=all(a*x <=0 or a*x>=abs(x) for x in (t,-t))
        check(test==(a==0 or abs(a)>=1))
print(f'第二十三批：{n} 项符号和精确有理数检查通过。')

