#!/usr/bin/env python3
"""Independent exact QA: Raffoul 2025 original pp334,339--341.
Checks invertible linear map vs fixed-point uniqueness, individual vs set
stability, and positive Jordan vs source Fig5.6(c) shape inconsistency.
No floating-point assumptions; standard library only.
"""
import unittest
from fractions import Fraction as F


def diag_orbit(mu,x,y,n):
    return (x, mu**n*y)


def jordan_orbit(lam,gamma,x,y,n):
    if n==0: return x,y
    return (lam**n*x+n*gamma*lam**(n-1)*y,lam**n*y)


class RaffoulRound12Exact(unittest.TestCase):
    def test_01_invertible_not_unique_fixed(self):
        A=(F(1),F(2));self.assertNotEqual(A[0]*A[1],0)
        for x in (F(-3),F(0),F(4,7)):self.assertEqual(diag_orbit(F(2),x,F(0),100),(x,0))

    def test_02_identity_plane_fixed(self):
        for x in (F(-5),F(0),F(1,3)):
            for y in (F(-7,11),F(0),F(9)):self.assertEqual(diag_orbit(F(1),x,y,73),(x,y))

    def test_03_unique_if_det_I_minus_A_nonzero(self):
        a,b=F(2),F(3)
        self.assertNotEqual((1-a)*(1-b),0)
        for x,y in ((F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(2),F(3))):
            self.assertEqual((a*x,b*y)==(x,y),(x,y)==(0,0))

    def test_04_singular_I_minus_A_fixed_axis(self):
        for x in (F(-7),F(0),F(5,2)):
            for y in (F(-3),F(0),F(2,7)):
                fixed=(x,2*y)==(x,y)
                self.assertEqual(fixed,y==0)

    def test_05_negative_two_is_less_than_one_but_unstable(self):
        self.assertLess(F(-2),1)
        self.assertGreater(abs(diag_orbit(F(-2),0,F(1,100000),25)[1]),1)

    def test_06_lambda_minus_one_two_cycle(self):
        a,b=F(2,7),F(3,11)
        for n in range(60):self.assertEqual(diag_orbit(F(-1),a,b,n+2),diag_orbit(F(-1),a,b,n))
        self.assertNotEqual(diag_orbit(F(-1),a,b,0),diag_orbit(F(-1),a,b,1))

    def test_07_lambda_plus_one_all_points_fixed(self):
        self.assertEqual(diag_orbit(F(1),F(2),F(5),1000),(2,5))

    def test_08_positive_half_exponentially_attracts_line(self):
        x,y=F(8,13),F(2,7)
        for n in range(100):self.assertEqual(abs(diag_orbit(F(1,2),x,y,n)[1]),abs(y)*F(1,2)**n)

    def test_09_negative_half_alternates_and_attracts(self):
        for n in range(80):
            y=diag_orbit(F(-1,2),F(0),F(3),n)[1]
            self.assertEqual(abs(y),F(3,2**n))
            self.assertEqual(y>0,n%2==0)

    def test_10_zero_multiplier_singular_extension(self):
        self.assertEqual(diag_orbit(F(0),F(2),F(3),1),(2,0))
        self.assertEqual(diag_orbit(F(0),F(2),F(3),100),(2,0))

    def test_11_axis_points_not_individually_asymptotically_stable(self):
        origin=(F(0),F(0));neighbor=(F(1,10**10),F(0))
        for n in (0,10,1000000):
            self.assertNotEqual(diag_orbit(F(1,2),*neighbor,n),origin)

    def test_12_lambda_minus_one_Lyapunov_bound(self):
        x,y=F(2,3),F(1,10**6)
        for n in range(100):self.assertEqual(max(abs(diag_orbit(F(-1),x,y,n)[0]-x),abs(diag_orbit(F(-1),x,y,n)[1])),abs(y))

    def test_13_positive_two_instability(self):
        self.assertGreater(diag_orbit(F(2),0,F(1,10**9),40)[1],1)

    def test_14_negative_two_growing_reflection(self):
        for n in range(60):
            y=diag_orbit(F(-2),0,F(1,10**9),n)[1]
            self.assertEqual(y>0,n%2==0)
            self.assertEqual(abs(y),F(2**n,10**9))

    def test_15_positive_jordan_preserves_second_coordinate_sign(self):
        for y in (F(-2),F(-1,7),F(1,9),F(3)):
            for n in range(100):
                out=jordan_orbit(F(39,50),F(3,10),F(2),y,n)
                self.assertEqual(out[1]>0,y>0)

    def test_16_positive_jordan_exact_closed_form(self):
        for x in (F(-5),F(0),F(1,4)):
            for y in (F(-1,5),F(0),F(4)):
                for n in range(1,50):
                    a,b=jordan_orbit(F(39,50),F(3,10),x,y,n)
                    c,d=jordan_orbit(F(39,50),F(3,10),x,y,n-1)
                    self.assertEqual((a,b),(F(39,50)*c+F(3,10)*d,F(39,50)*d))

    def test_17_positive_jordan_polynomial_exponential_decay(self):
        lam=F(39,50)
        self.assertLess(abs(jordan_orbit(lam,F(3,10),F(0),F(1),200)[0]),F(1,10**10))

    def test_18_source_crossing_not_a_positive_jordan_orbit(self):
        for n in range(1,101):
            self.assertGreater(jordan_orbit(F(39,50),F(3,10),F(-2),F(1),n)[1],0)
            self.assertLess(jordan_orbit(F(39,50),F(3,10),F(2),F(-1),n)[1],0)

    def test_19_unit_jordan_signed_horizontal_motion(self):
        for y in (F(-3),F(-1,3),F(1,7),F(3)):
            for x in (F(-3),F(0),F(3)):
                a,_=jordan_orbit(F(1),F(3,25),x,y,1)
                self.assertEqual(a-x,F(3,25)*y)
                self.assertEqual(a>x,y>0)

    def test_20_unit_jordan_entire_horizontal_axis_fixed(self):
        for x in (F(-5),F(0),F(11,13)):
            for n in (0,1,10,500):self.assertEqual(jordan_orbit(F(1),F(3,25),x,F(0),n),(x,0))

    def test_21_unit_jordan_origin_unstable(self):
        epsilon=F(1,10**8)
        self.assertGreater(abs(jordan_orbit(F(1),F(3,25),0,epsilon,10**10)[0]),1)

    def test_22_minus_one_axis_is_not_fixed(self):
        x=F(5,7);gamma=F(3,25)
        self.assertEqual(jordan_orbit(F(-1),gamma,x,F(0),0),(x,0))
        self.assertEqual(jordan_orbit(F(-1),gamma,x,F(0),1),(-x,0))
        self.assertEqual(jordan_orbit(F(-1),gamma,x,F(0),2),(x,0))
        self.assertNotEqual(jordan_orbit(F(-1),gamma,x,F(0),1),(x,0))


if __name__=='__main__':unittest.main(verbosity=2)
