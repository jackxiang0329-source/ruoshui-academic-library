"""Exact algebraic checks for Askey-Wilson and Wilson normalized moments."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
aw = wilson = 0
for vs in product((F(-1,2),F(-1,4),F(1,4),F(1,2)),repeat=4):
    a,b,c,d=vs; P=prod(vs); e1=sum(vs); e3=sum(prod(v) for v in combinations(vs,3))
    for q in (F(1,4),F(1,2),F(3,4)):
        M1=prod(1-a*v for v in (b,c,d))/(1-P)
        M2=M1*prod(1-q*a*v for v in (b,c,d))/(1-q*P)
        mean=(1+a*a-M1)/(2*a)
        var=(M2-(1-q)*(1-a*a*q)*M1-q*M1*M1)/(4*q*a*a)
        assert mean==(e1-e3)/(2*(1-P))
        assert var==(1-q)*prod(1-x*y for x,y in combinations(vs,2))/(4*(1-P)**2*(1-q*P))>0
        aw+=2
for vs in product((F(1,4),F(1,2),F(1),F(2),F(3)),repeat=4):
    a,b,c,d=vs; A=sum(vs)
    M1=prod(a+v for v in (b,c,d))/A
    M2=M1*prod(a+v+1 for v in (b,c,d))/(A+1)
    assert M1-a*a==sum(prod(v) for v in combinations(vs,3))/A
    assert M2-(2*a+1)*M1-M1*M1==prod(x+y for x,y in combinations(vs,2))/(A*A*(A+1))>0
    wilson+=2
print(f'I264: {aw}; I266: {wilson}; total: {aw+wilson}')
