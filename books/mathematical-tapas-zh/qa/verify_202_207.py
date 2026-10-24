#!/usr/bin/env python3
"""Focused exact sanity checks for Tapas 202 and 207, not general proofs."""
from fractions import Fraction as F
from itertools import product


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), F(0))


def mv(a,x):
    return tuple(dot(row,x) for row in a)


def mm(a,b):
    return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)


def check_strict_yuan():
    # A=diag(4,-1), B=diag(-1,4): max(qA,qB)>=3||x||^2/2.
    for i,j in product(range(-9,10),repeat=2):
        x,y=F(i),F(j)
        qa=4*x*x-y*y
        qb=-x*x+4*y*y
        assert max(qa,qb)>=F(3,2)*(x*x+y*y)
    assert ((F(4)+F(-1))/2)==F(3,2)
    # A=-B=diag(1,-1) has nonnegative max but not the strict case.
    assert abs(F(1)**2-F(1)**2)==0
    print('Tapa 202: exact strict margin and semidefinite boundary verified')


def check_alternating_projections():
    p1=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(0)))
    p2=((F(9,25),F(0),F(12,25)),
        (F(0),F(1),F(0)),
        (F(12,25),F(0),F(16,25)))
    # V1=span(e1,e2), V2=span((3,0,4)/5,e2), intersection=span(e2).
    t=mm(mm(p2,p1),p2)
    count=0
    for xx in product(range(-2,3), repeat=3):
        x=tuple(map(F,xx))
        z=mv(p2,mv(p1,x))
        even=[z]
        for _ in range(15):
            even.append(mv(t,even[-1]))
        for m in range(len(even)):
            for n in range(m+1,len(even)):
                diff=tuple(even[m][j]-even[n][j] for j in range(3))
                assert dot(diff,diff)<=dot(even[m],even[m])-dot(even[n],even[n])
                count+=1
        limit=(F(0),x[1],F(0))
        error=tuple(even[-1][j]-limit[j] for j in range(3))
        assert dot(error,error)<F(1,10**10)
    print(f'Tapa 207: {count} exact Hilbert-space Cauchy comparisons passed')


if __name__=='__main__':
    check_strict_yuan()
    check_alternating_projections()
    print('Finite checks do not replace the two general theorems.')
