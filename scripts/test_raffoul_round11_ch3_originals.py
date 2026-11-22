#!/usr/bin/env python3
"""Original Raffoul PDF p193/p212/p214/p218: rigorously check source-indexed exercises.
No third-party dependencies, no invented answer to ill-posed Ex.3.30.
"""
import math
import unittest
from fractions import Fraction as Q


def a26(k):
    assert k>=1
    return (k+1)//2 if k%2 else -(k//2)


def coef30(n,K):
    return 2*int(n==0)+4*int(n>=11)+(K*math.comb(n+5,6) if n>=1 else 0)


def x58a(xi,n):
    return xi if n==0 else 15-4*xi


def x58b(xi,n):
    return xi if n==0 else Q(3,2)*(1+xi)*4**(n-1)+Q(3,2)*(1-xi)*(-2)**(n-1)


class Round11SourceOriginals(unittest.TestCase):
    def test_01_326_source_convolution_starts_at_one(self):
        for n in range(1,81):
            got=sum(a26(k)*(n-k+1) for k in range(1,n+1))
            m=(n+1)//2
            self.assertEqual(got,m*(m+1)//2)

    def test_02_326_paired_outputs(self):
        outputs=[sum(a26(k)*(n-k+1) for k in range(1,n+1)) for n in range(1,13)]
        self.assertEqual(outputs,[1,1,3,3,6,6,10,10,15,15,21,21])

    def test_03_330_conditional_constant_is_not_defined_n_factorial(self):
        self.assertNotEqual(coef30(1,Q(720)),coef30(1,Q(5)))
        for K in (Q(-5),Q(0),Q(1),Q(720),Q(37,4)):
            self.assertEqual(coef30(0,K),2)
            self.assertEqual(coef30(1,K),K)
            self.assertEqual(coef30(11,K),4+K*math.comb(16,6))

    def test_04_330_formal_power_series_five_K_values(self):
        for K in (Q(-5),Q(0),Q(1),Q(720),Q(37,4)):
            for n in range(121):
                t0=2 if n==0 else 0
                t1=4 if n>=11 else 0
                t2=K*math.comb((n-1)+6,6) if n>=1 else 0
                self.assertEqual(coef30(n,K),t0+t1+t2)

    def test_05_358a_exact_original_volterra_recurrence(self):
        for xi in (Q(-7),Q(0),Q(1),Q(2,3),Q(47,11)):
            x=[x58a(xi,n) for n in range(36)]
            for n in range(35):
                self.assertEqual(x[n+1],3*5**(n+1)-4*sum(5**(n-m)*x[m] for m in range(n+1)))

    def test_06_358b_exact_original_volterra_recurrence(self):
        for xi in (Q(-7),Q(0),Q(1),Q(2,3),Q(47,11)):
            x=[x58b(xi,n) for n in range(36)]
            for n in range(35):
                self.assertEqual(x[n+1],3+9*sum((n-m)*x[m] for m in range(n+1)))

    def test_07_358_missing_initial_value_gives_nonunique_family(self):
        for model in (x58a,x58b):
            self.assertNotEqual(model(Q(0),0),model(Q(1),0))
        self.assertEqual(x58a(Q(0),1),15)
        self.assertEqual(x58a(Q(1),1),11)
        self.assertEqual(x58b(Q(0),1),3)
        self.assertEqual(x58b(Q(1),1),3)
        self.assertNotEqual(x58b(Q(0),2),x58b(Q(1),2))

    def test_08_339_repeated_pole_inverse_Z_exact_recurrence(self):
        def v(n):
            return Q(5,8)*n*2**n-Q(5,16)*2**n+Q(5,16)*(-2)**n
        self.assertEqual([v(n) for n in range(3)],[0,0,5])
        for n in range(3,80):
            self.assertEqual(v(n),2*v(n-1)+4*v(n-2)-8*v(n-3))

    def test_09_351_source_sine_false_from_index_zero(self):
        a=[0]*12
        a[0]=1
        for n in range(2,12):a[n]=-a[n-2]
        self.assertEqual(a,[1,0,-1,0,1,0,-1,0,1,0,-1,0])
        self.assertNotEqual(a[0],0)

    def test_10_356_convolution_two_geometric_factors(self):
        for n in range(80):
            s=Q(1,2)*sum(Q(1,2)**j for j in range(n+1))
            self.assertEqual(s,1-Q(1,2)**(n+1))


if __name__=='__main__':
    unittest.main(verbosity=2)
