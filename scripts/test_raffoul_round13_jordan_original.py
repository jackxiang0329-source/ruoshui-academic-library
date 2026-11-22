#!/usr/bin/env python3
"""Raffoul 2025 PDF physical p342: rigorous Jordan block source errata.

This distinguishes the author's erroneous displayed recurrence, missing n
in the upper-right Jordan coefficient, false invariant-axis claim and
non-general logarithmic curve from exact matrix powers.
"""
import math
import unittest
from fractions import Fraction as Q
from pathlib import Path

CHAPTER=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh"/"chapters/chapter-05-part-56.tex"


def step(lam,u,v):
    return lam*u+v,lam*v


def orbit(lam,u,v,n):
    lam=Q(lam);u=Q(u);v=Q(v)
    if n==0:return u,v
    return lam**n*u+n*lam**(n-1)*v,lam**n*v


def power(lam,n):
    lam=Q(lam)
    if n==0:return ((Q(1),Q(0)),(Q(0),Q(1)))
    return ((lam**n,n*lam**(n-1)),(Q(0),lam**n))


def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1))
                       for j in (0,1)) for i in (0,1))


class RaffoulJordanSourceRound13(unittest.TestCase):
    def test_01_correct_coupled_recurrence(self):
        for lam in (Q(-2),Q(-1,2),Q(1,2),Q(1),Q(2)):
            for u,v in ((Q(2),Q(3)),(Q(0),Q(1)),(Q(-3,7),Q(2,9))):
                for n in range(35):
                    self.assertEqual(orbit(lam,u,v,n+1),step(lam,*orbit(lam,u,v,n)))

    def test_02_exact_power_matches_repeated_multiplication(self):
        for lam in (Q(-3,2),Q(-1),Q(1,2),Q(1),Q(2)):
            J=((lam,Q(1)),(Q(0),lam))
            P=((Q(1),Q(0)),(Q(0),Q(1)))
            for n in range(25):
                self.assertEqual(P,power(lam,n))
                P=matmul(P,J)

    def test_03_offdiagonal_has_factor_n(self):
        for n in range(2,15):
            self.assertEqual(power(Q(2),n)[0][1],n*2**(n-1))

    def test_04_source_missing_n_fails_at_n2(self):
        self.assertEqual(orbit(Q(2),0,1,2),(4,4))
        self.assertNotEqual(orbit(Q(2),0,1,2)[0],2)

    def test_05_initial_condition_n0_exact(self):
        for lam in (Q(-1),Q(1,2),Q(2)):
            self.assertEqual(orbit(lam,Q(3),Q(4),0),(3,4))
            self.assertEqual(power(lam,0),((1,0),(0,1)))

    def test_06_original_wrong_second_equation_counterexample(self):
        lam=Q(2);u,v=Q(1),Q(3)
        self.assertEqual(step(lam,u,v)[1],6)
        self.assertNotEqual(lam*u,step(lam,u,v)[1])

    def test_07_first_equation_coupled_not_decoupled(self):
        lam=Q(3,4)
        self.assertNotEqual(step(lam,Q(2),Q(0))[0],
                            step(lam,Q(2),Q(1))[0])

    def test_08_initial_w10_zero_does_not_stay_on_w2_axis(self):
        for lam in (Q(-2),Q(1,2),Q(2)):
            self.assertEqual(orbit(lam,0,1,1)[0],1)

    def test_09_w10_zero_offaxis_for_every_n_ge1(self):
        for n in range(1,25):
            self.assertNotEqual(orbit(Q(1,2),0,Q(3),n)[0],0)

    def test_10_w20_zero_is_true_eigendirection(self):
        for n in range(25):
            self.assertEqual(orbit(Q(1,2),Q(3),0,n),(3*Q(1,2)**n,0))

    def test_11_nilpotent_part_square_zero(self):
        N=((Q(0),Q(1)),(Q(0),Q(0)))
        self.assertEqual(matmul(N,N),((0,0),(0,0)))

    def test_12_stable_positive_Jordan_has_polynomial_exponential_decay(self):
        x,y=orbit(Q(1,2),0,1,100)
        self.assertLess(abs(x),Q(1,10**20))
        self.assertLess(abs(y),Q(1,10**20))

    def test_13_stable_negative_root_second_coordinate_alternates(self):
        for n in range(40):
            y=orbit(Q(-1,2),0,Q(1),n)[1]
            self.assertEqual(y>0,n%2==0)

    def test_14_negative_root_first_coordinate_parity(self):
        for n in range(1,40):
            x=orbit(Q(-1,2),0,1,n)[0]
            self.assertEqual(x>0,n%2==1)

    def test_15_unstable_positive_Jordan_expands(self):
        x,y=orbit(Q(2),0,1,30)
        self.assertGreater(x,10**9)
        self.assertGreater(y,10**8)

    def test_16_unit_root_positive_shear(self):
        for n in (0,1,2,10,1000):
            self.assertEqual(orbit(Q(1),Q(2),Q(3),n),(2+3*n,3))

    def test_17_unit_root_negative_Jordan_parity_growth(self):
        for n in (0,1,2,15,200):
            self.assertEqual(orbit(Q(-1),Q(2),Q(3),n),
                             ((-1)**n*(2-3*n),(-1)**n*3))

    def test_18_minus_one_axis_is_two_cycle_not_fixed(self):
        self.assertEqual(orbit(Q(-1),Q(5),0,0),(5,0))
        self.assertEqual(orbit(Q(-1),Q(5),0,1),(-5,0))
        self.assertEqual(orbit(Q(-1),Q(5),0,2),(5,0))

    def test_19_plus_one_axis_all_points_fixed(self):
        for x in (Q(-5),Q(0),Q(2,7)):
            self.assertEqual(orbit(Q(1),x,0,1000),(x,0))

    def test_20_original_log_curve_undefined_when_w10_zero(self):
        u0=Q(0)
        self.assertNotEqual(orbit(Q(2),u0,Q(1),1)[0],0)
        with self.assertRaises(ZeroDivisionError):
            _=Q(1)/u0

    def test_21_log_base_one_undefined(self):
        lam=1
        self.assertEqual(abs(lam),1)
        with self.assertRaises(ZeroDivisionError):
            math.log(3)/math.log(abs(lam))

    def test_22_original_generic_log_curve_numeric_counterexample(self):
        # Original p342 formula uses w1(n)/w10 and log_{|lam|};
        # lambda=2, W0=(1,1), n=1 gives w1=3,w2=2.
        u,v=orbit(Q(2),Q(1),Q(1),1)
        bad=float(u)/2*math.log(float(u),2)+float(u)
        self.assertEqual((u,v),(3,2))
        self.assertGreater(bad,3)
        self.assertNotAlmostEqual(bad,float(v),places=10)

    def test_23_rational_negative_lambdas_work_for_all_n(self):
        for lam in (Q(-4,3),Q(-2,5),Q(3,7),Q(5,3)):
            for n in range(50):
                x,y=orbit(lam,Q(5,7),Q(-3,11),n)
                self.assertEqual(orbit(lam,Q(5,7),Q(-3,11),n+1),
                                 (lam*x+y,lam*y))

    def test_24_corrected_tex_documents_each_original_error(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("第十三轮：源原书第342页Jordan公式逐式修复",s)
        self.assertIn("因子$n$漏掉",s)
        self.assertIn("两个解耦的一阶差分方程",s)
        self.assertIn("无定义",s)


    def test_25_single_trajectory_revisits_w1_at_different_w2(self):
        lam=Q(3,4)
        first=orbit(lam,Q(8),Q(3),1)
        second=orbit(lam,Q(8),Q(3),2)
        self.assertEqual(first,(9,Q(9,4)))
        self.assertEqual(second,(9,Q(27,16)))
        self.assertEqual(first[0],second[0])
        self.assertNotEqual(first[1],second[1])

    def test_26_original_log_curve_cannot_be_generic_single_valued(self):
        first=orbit(Q(3,4),Q(8),Q(3),1)
        second=orbit(Q(3,4),Q(8),Q(3),2)
        self.assertGreater(first[0]/8,0)
        self.assertNotEqual(abs(Q(3,4)),1)
        self.assertEqual(first[0],second[0])
        self.assertNotEqual(first[1],second[1])
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("普适单值轨迹关系",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
