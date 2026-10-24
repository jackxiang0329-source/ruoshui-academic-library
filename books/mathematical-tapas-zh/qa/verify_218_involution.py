#!/usr/bin/env python3
"""Exact finite reconstruction of Zagier's involution in Tapa 218."""
from math import isqrt


def primes(limit):
    for p in range(5,limit+1):
        if all(p%d for d in range(2,isqrt(p)+1)):
            yield p


def members(p):
    triples=set()
    for c in range(1,isqrt(p)+1):
        m=p-c*c
        if m <= 0 or m%4:continue
        n=m//4
        for a in range(1,isqrt(n)+1):
            if n%a==0:
                triples.add((a,n//a,c))
                triples.add((n//a,a,c))
    return triples


def involution(x):
    a,b,c=x
    if c<a-b:
        return (b,a-c-b,c+2*b)
    if a-b<c<2*a:
        return (a,c-a+b,2*a-c)
    if c>2*a:
        return (c-a+b,a,c-2*a)
    raise AssertionError(('unexpected boundary',x))


def run():
    tested=0
    for p in primes(250):
        if p%4!=1:continue
        E=members(p)
        assert E and all(all(x>0 for x in t) for t in E)
        fixed=[]
        for x in E:
            y=involution(x)
            assert y in E,(p,x,y)
            assert involution(y)==x,(p,x,y)
            if y==x:fixed.append(x)
            a,b,c=x
            assert c!=a-b and c!=2*a
        assert fixed==[(1,(p-1)//4,1)],(p,fixed)
        assert len(E)%2==1
        assert any(a==b for a,b,c in E)
        tested+=1
    assert 2*(4+2)==12 and 2*(4+1)!=12
    assert len(members(41))==11
    print(f'PASS: {tested} primes p=1(mod 4), full E(p) and F^2=id; unique fixed point')
    print('PASS: original unqualified factor a(4b+1) is algebraically invalid before a=1')
    print('PASS: p=41 has 11 points; map G, not F, must fix a=b')


if __name__=='__main__':
    run()
