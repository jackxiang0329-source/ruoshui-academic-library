#!/usr/bin/env python3
"""Exact discrete checks inspired by the infinite-dimensional Moreau problem.

These finite-dimensional examples do not prove the L2 statements, which use
an admitted measure-preserving characterization and the bipolar theorem.
"""
from fractions import Fraction as Q
from itertools import product, permutations


def isotonic_projection(values):
    """Project onto x1<=...<=xn using exact-fraction PAVA."""
    blocks = []
    for item in values:
        blocks.append([Q(item), 1])  # block sum and block size
        while len(blocks) > 1 and blocks[-2][0]/blocks[-2][1] > blocks[-1][0]/blocks[-1][1]:
            a, na = blocks.pop()
            b, nb = blocks.pop()
            blocks.append([a+b, na+nb])
    return [total/count for total, count in blocks for _ in range(count)]


def dot(a, b):
    return sum((x*y for x,y in zip(a,b)), Q(0))


def verify():
    count=0
    for x in product(range(-2,3), repeat=4):
        x=tuple(map(Q,x))
        g=isotonic_projection(x)
        h=[xi-gi for xi,gi in zip(x,g)]
        assert all(g[i] <= g[i+1] for i in range(3))
        assert sum(h)==0
        assert all(sum(h[:j+1]) >= 0 for j in range(3))
        assert dot(g,h)==0
        assert dot(g,h)==0 and dot(x,g)==dot(g,g)
        count+=1
    # A discrete version of the admitted (5): a sorted g maximizes
    # sum(g_i * id_i) over permutations of id_i by rearrangement.
    for g in ((Q(-3),Q(-1),Q(0),Q(2)),(Q(0),)*4,(Q(-1),Q(0),Q(0),Q(5))):
        identity=tuple(map(Q,range(4)))
        for p in permutations(identity):
            assert dot(g,[p[i]-identity[i] for i in range(4)])<=0
    # Matrix-cone diagonal example for original part (4).
    eigenvalues=(Q(-4),Q(0),Q(7))
    positive=tuple(max(x,0) for x in eigenvalues)
    negative=tuple(min(x,0) for x in eigenvalues)
    assert all(positive[i]+negative[i]==eigenvalues[i] for i in range(3))
    assert dot(positive,negative)==0
    print(f'PASS Tapa205: {count} exact isotonic Moreau decompositions')
    print('PASS Tapa205: finite measure-preserving permutation inequality')
    print('PASS Tapa205: positive/negative diagonal matrix polar projections')
    print('Limits: finite tests do not establish arbitrary-Hilbert-space results')


if __name__=='__main__':
    verify()
