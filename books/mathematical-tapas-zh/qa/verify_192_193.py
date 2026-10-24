#!/usr/bin/env python3
"""Finite exact checks for Tapas 192-193, not proofs of Birkhoff theorem."""
from fractions import Fraction as F
from itertools import permutations, product


def determinant(m):
    n=len(m)
    if n==1:return m[0][0]
    return sum(((-1)**j)*m[0][j]*determinant([row[:j]+row[j+1:] for row in m[1:]]) for j in range(n))


def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def project(m):
    n=len(m)
    rs=[sum(row)/n for row in m]
    cs=[sum(m[i][j] for i in range(n))/n for j in range(n)]
    mean=sum(map(sum,m))/(n*n)
    return [[m[i][j]-rs[i]-cs[j]+mean+F(1,n) for j in range(n)] for i in range(n)]


def check_projection():
    for n in (2,3,4):
        m=[[F((7*i*i+11*j+3*i*j-2)%17-8, i+j+2) for j in range(n)] for i in range(n)]
        p=project(m)
        assert all(sum(row)==1 for row in p)
        assert all(sum(p[i][j] for i in range(n))==1 for j in range(n))
        # T is spanned by E_ij-E_i,n-E_n,j+E_n,n, i,j<n.
        for i in range(n-1):
            for j in range(n-1):
                residual=m[i][j]-p[i][j]-m[i][n-1]+p[i][n-1]-m[n-1][j]+p[n-1][j]+m[n-1][n-1]-p[n-1][n-1]
                assert residual==0
    print('192: affine projection and Frobenius normality exact checks passed')


def check_vertices():
    for n in (2,3,4):
        perms=list(permutations(range(n)))
        for pi in perms:
            matrix=[[F(int(j==pi[i])) for j in range(n)] for i in range(n)]
            assert all(sum(row)==1 for row in matrix)
            assert all(sum(matrix[i][j] for i in range(n))==1 for j in range(n))
        for i in range(min(10,len(perms)-1)):
            a,b=perms[i],perms[i+1]
            # Nontrivial average of distinct permutation matrices is bistochastic and not extreme.
            m=[[F(int(j==a[r])+int(j==b[r]),2) for j in range(n)] for r in range(n)]
            assert all(sum(row)==1 for row in m)
            assert all(sum(m[r][j] for r in range(n))==1 for j in range(n))
            assert any(0<m[r][j]<1 for r in range(n) for j in range(n))
    print('193: permutations and nonextreme midpoint examples passed')


def check_integral_inverses():
    n=3
    examples=0
    for flat in product((0,1,2),repeat=9):
        a=[list(flat[i*3:(i+1)*3]) for i in range(3)]
        det=determinant(a)
        if abs(det)!=1:continue
        cof=[[(-1)**(i+j)*determinant([row[:j]+row[j+1:] for r,row in enumerate(a) if r!=i]) for j in range(3)] for i in range(3)]
        inv=[[F(cof[j][i],det) for j in range(3)] for i in range(3)]
        if all(v>=0 and v.denominator==1 for row in inv for v in row):
            examples+=1
            assert all(sum(row)==1 for row in a)
            assert all(sum(a[i][j] for i in range(n))==1 for j in range(n))
    assert examples==6,examples
    print('193: exhaustive 3x3 entries 0/1/2 nonnegative integral inverse -> exactly 6 permutations passed')


if __name__=='__main__':
    check_projection()
    check_vertices()
    check_integral_inverses()
    print('All finite exact checks passed; none substitutes full source/PDF QA.')
