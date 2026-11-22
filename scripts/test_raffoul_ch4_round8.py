#!/usr/bin/env python3
"""Raffoul 2025 Chapter 4, physical source pp263-279: exact matrix recurrence QA."""
import unittest
from fractions import Fraction as Q
from math import sqrt


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def ident(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]


def power(a,n):
    z=ident(len(a))
    for _ in range(n):z=mm(a,z)
    return z


class RaffoulCh4Round8(unittest.TestCase):
    def test_401_companion_last_row(self):
        a=[[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1],[1,-6,-3,2,0]]
        initial=[1,2,3,4,5]
        self.assertEqual(mv(a,initial),[2,3,4,5,-12])

    def test_402_eigenvectors(self):
        a=[[1,3],[5,3]]
        self.assertEqual(mv(a,[1,-1]),[-2,2])
        self.assertEqual(mv(a,[3,5]),[18,30])

    def test_403_projector_and_complex_pair(self):
        a=[[1,-12,-14],[1,2,-3],[1,1,-2]]
        a2=mm(a,a)
        p=[[Q(a2[i][j]+25*(i==j),26) for j in range(3)] for i in range(3)]
        x0=[4,6,-7]
        self.assertEqual(mv(p,x0),[-25,7,-6])
        self.assertEqual(mm(p,p),p)

    def test_404_three_eigenvectors(self):
        a=[[1,2,-1],[1,0,1],[4,-4,5]]
        vv=[[1,-1,-2],[2,-1,-4],[-2,2,8]]
        for k,v in enumerate(vv,1):self.assertEqual(mv(a,v),[k*t for t in v])
        self.assertEqual([sum(v[i] for v in vv) for i in range(3)],[1,0,2])

    def test_405_nilpotent_and_jordan(self):
        a=[[3,-1],[9,-3]]
        self.assertEqual(mm(a,a),[[0,0],[0,0]])
        b=[[-1,3],[-3,5]]
        n=[[b[i][j]-2*(i==j) for j in range(2)] for i in range(2)]
        self.assertEqual(mm(n,n),[[0,0],[0,0]])

    def test_406a_triangular_powers(self):
        a=[[2,0,0],[1,2,0],[1,0,3]]
        for n in range(1,10):
            expected=[[2**n,0,0],[n*2**(n-1),2**n,0],[3**n-2**n,0,3**n]]
            self.assertEqual(power(a,n),expected)

    def test_406b_putzer_cayley(self):
        a=[[2,-4,2],[-2,1,2],[4,2,5]]
        a2=mm(a,a);a3=mm(a,a2)
        self.assertEqual(a2,[[20,-8,6],[2,13,8],[24,-4,37]])
        self.assertEqual([[a3[i][j]-8*a2[i][j]-3*a[i][j]+86*(i==j)
                            for j in range(3)] for i in range(3)],[[0]*3 for _ in range(3)])

    def test_407_eigen_decomposition(self):
        a=[[-1,-2,2],[3,5,-3],[3,4,-2]]
        for lam,v in [(-1,[-1,1,1]),(1,[1,0,1]),(2,[0,1,1])]:
            self.assertEqual(mv(a,v),[lam*t for t in v])
        self.assertEqual([-1+2,1-2,1+2-2],[1,-1,1])

    def test_408_two_component_closed_form(self):
        a=[[2,0],[4,-2]]
        for n in range(11):
            z=[2**n,2**n-2*(-2)**n]
            self.assertEqual(mv(a,z),[2**(n+1),2**(n+1)-2*(-2)**(n+1)])

    def test_409_jordan_solution(self):
        a=[[3,0],[7,3]]
        for n in range(1,11):
            z=[-3**n,3**n-7*n*3**(n-1)]
            nextz=[-3**(n+1),3**(n+1)-7*(n+1)*3**n]
            self.assertEqual(mv(a,z),nextz)

    def test_410_zero_eigen_boundary(self):
        a=[[8,-2,2],[-2,5,4],[2,4,5]]
        self.assertEqual(mv(a,[1,-1,0]),[10,-7,-2])
        self.assertEqual(mv(a,[10,-7,-2]),[90,-63,-18])

    def test_411_skew_matrix(self):
        a=[[0,4],[-4,0]]
        for n in range(8):
            self.assertEqual(power(a,2*n),[[(-16)**n,0],[0,(-16)**n]])
            self.assertEqual(power(a,2*n+1),[[0,4*(-16)**n],[-4*(-16)**n,0]])

    def test_412_affine_particular(self):
        a=[[1,4],[4,3]]
        u=[Q(1,8),-Q(1,4)];v=[-Q(37,64),Q(1,32)]
        for n in range(12):
            z=[u[i]*n+v[i] for i in range(2)]
            zn=[u[i]*(n+1)+v[i] for i in range(2)]
            self.assertEqual([mv(a,z)[i]+[n,2][i] for i in range(2)],zn)

    def test_412_spectral_2x2_cayley(self):
        a=[[1,4],[4,3]]
        a2=mm(a,a)
        self.assertEqual([[a2[i][j]-4*a[i][j]-13*(i==j) for j in range(2)] for i in range(2)],[[0,0],[0,0]])
        self.assertAlmostEqual((2+sqrt(17))*(2-sqrt(17)),-13)

    def test_413_original_answer_fails_n1(self):
        self.assertNotEqual(Q(2)+Q(1)-Q(3,4),Q(2))

    def test_413_correct_resonant_solution(self):
        for n in range(1,15):
            x=2**n+n*2**(n-1)-n; y=2**n-1
            xn=2**(n+1)+(n+1)*2**n-(n+1)
            yn=2**(n+1)-1
            self.assertEqual(xn,2*x+y+n)
            self.assertEqual(yn,2*y+1)

    def test_414_416_same_solution(self):
        a=[[-1,0,4],[0,-1,2],[0,0,1]]
        for n in range(13):
            def sol(k):return [Q(k,2)+Q(7,4)+Q(21,4)*(-1)**k,2+(-1)**k,1]
            self.assertEqual([mv(a,sol(n))[i]+[n,2,0][i] for i in range(3)],sol(n+1))
        self.assertEqual(sol(0),[7,3,1])

    def test_415_projectors_and_solution(self):
        a=[[2,2,1],[1,3,1],[1,2,2]]
        p5=[[Q(a[i][j]-(i==j),4) for j in range(3)] for i in range(3)]
        p1=[[Q(5*(i==j)-a[i][j],4) for j in range(3)] for i in range(3)]
        self.assertEqual(mm(p5,p5),p5)
        self.assertEqual(mm(p1,p1),p1)
        self.assertEqual(mv(p5,[1,2,0]),[Q(5,4)]*3)
        self.assertEqual(mv(p1,[1,2,0]),[-Q(1,4),Q(3,4),-Q(5,4)])
        def sol(n):return [Q(13*5**n+3,16)-Q(n,4),Q(13*5**n+3,16)+Q(3*n,4),Q(13*5**n-29,16)-Q(5*n,4)]
        self.assertEqual(sol(0),[1,1,-1])
        for n in range(12):
            self.assertEqual([mv(a,sol(n))[i]+[1,2,0][i] for i in range(3)],sol(n+1))

    def test_416_alternating_sum(self):
        for n in range(17):
            S=sum((-1)**(n-1-j)*j for j in range(n))
            expected=Q(n,2)-Q(1,4)+Q((-1)**n,4)
            self.assertEqual(S,expected)


if __name__=='__main__':
    unittest.main(verbosity=2)
