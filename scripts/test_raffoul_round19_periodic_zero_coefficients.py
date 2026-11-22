#!/usr/bin/env python3
"""Raffoul §7.2.2: periodic Green kernel without invertible scalar a(t).

Exact-rational tests show that forward recurrence iteration yields the
same periodic fixed-point formula even when some periodic a(t) vanish.
No original-English Q1 source-page matching is claimed.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]
     / "books/raffoul-difference-equations-applications-zh/chapters"
     / "chapter-07-part-722.tex")
K=F(1,5)
EVEN=F(40,7)
ODD=F(15,7)


def a(t):
    return F(0) if t%2==0 else F(2)


def f(x):
    return K*x+F(1)


def f_nonlin(x,k=F(1,4)):
    return k*x/(1+x*x)


def product(low,high):
    result=F(1)
    for s in range(low,high):
        result*=a(s)
    return result


def kernel_sum(t):
    return sum((abs(product(r+1,t)) for r in range(t-2,t)),F(0))


def orbit(t):
    return EVEN if t%2==0 else ODD


def periodic_operator(phi,t,forcing=f):
    A=product(t-2,t)
    return sum((forcing(phi(r))*product(r+1,t)
                for r in range(t-2,t)),F(0))/(1-A)


def nonzero_solution_check(t):
    return a(t)*orbit(t)+f(orbit(t))


class RaffoulRound19PeriodicZeroCoeff(unittest.TestCase):
    def test_01_a_zero_at_even_steps(self):
        for t in range(-12,13):
            self.assertEqual(a(t),0 if t%2==0 else 2)

    def test_02_full_period_monodromy_zero(self):
        for t in range(-12,13):
            self.assertEqual(product(t-2,t),0)

    def test_03_odd_phase_kernel_sum_is_one(self):
        for t in range(-11,12,2):
            self.assertEqual(kernel_sum(t),F(1))

    def test_04_even_phase_kernel_sum_is_three(self):
        for t in range(-12,13,2):
            self.assertEqual(kernel_sum(t),F(3))

    def test_05_global_periodic_kernel_max(self):
        self.assertEqual(max(kernel_sum(t) for t in range(10)),F(3))

    def test_06_linear_forcing_is_lipschitz_one_fifth(self):
        for x in (F(-5),F(-1,2),F(0),F(4,7)):
            for y in (F(-8),F(0),F(13,5)):
                self.assertEqual(f(x)-f(y),K*(x-y))

    def test_07_strict_classical_contraction_bound(self):
        self.assertEqual(K*max(kernel_sum(t) for t in range(6)),F(3,5))
        self.assertLess(F(3,5),F(1))

    def test_08_exact_nonzero_even_coordinate(self):
        self.assertEqual(EVEN,F(40,7))

    def test_09_exact_nonzero_odd_coordinate(self):
        self.assertEqual(ODD,F(15,7))

    def test_10_first_periodic_equation(self):
        self.assertEqual(a(0)*EVEN+f(EVEN),ODD)

    def test_11_second_periodic_equation(self):
        self.assertEqual(a(1)*ODD+f(ODD),EVEN)

    def test_12_periodic_operator_exact_fixed_point_even(self):
        for t in range(-12,13,2):
            self.assertEqual(periodic_operator(orbit,t),EVEN)

    def test_13_periodic_operator_exact_fixed_point_odd(self):
        for t in range(-11,13,2):
            self.assertEqual(periodic_operator(orbit,t),ODD)

    def test_14_periodic_equations_at_all_phases(self):
        for t in range(-10,15):
            self.assertEqual(nonzero_solution_check(t),orbit(t+1))

    def test_15_periodic_operator_maps_periodic_to_periodic(self):
        phi=lambda t:F(3,2) if t%2==0 else F(-7,3)
        for t in range(-10,11):
            self.assertEqual(periodic_operator(phi,t),periodic_operator(phi,t+2))

    def test_16_periodic_operator_is_strict_contraction(self):
        candidates=[
            lambda t:F(3,2) if t%2==0 else F(-7,3),
            lambda t:F(0),
            lambda t:F(-1,3) if t%2==0 else F(2,5),
            orbit
        ]
        for phi in candidates:
            for psi in candidates:
                distance=max(abs(phi(i)-psi(i)) for i in (0,1))
                for t in (0,1):
                    self.assertLessEqual(abs(periodic_operator(phi,t)
                                             -periodic_operator(psi,t)),
                                         F(3,5)*distance)

    def test_17_no_inverse_of_a_used(self):
        for t in range(-3,9):
            self.assertEqual(product(t-2,t),F(0))
            self.assertNotEqual(1-product(t-2,t),0)

    def test_18_forward_identity_without_inverse(self):
        for t in range(-4,10):
            left=orbit(t)
            right=product(t-2,t)*orbit(t-2)
            right+=sum((f(orbit(r))*product(r+1,t)
                        for r in range(t-2,t)),F(0))
            self.assertEqual(left,right)

    def test_19_nonlin_zero_fixed(self):
        for t in range(-8,9):
            self.assertEqual(a(t)*F(0)+f_nonlin(F(0)),0)

    def test_20_nonlin_global_lipschitz_samples(self):
        vals=[F(-5),F(-2),F(-1,3),F(0),F(1,2),F(1),F(4)]
        for u in vals:
            for v in vals:
                self.assertLessEqual(abs(f_nonlin(u)-f_nonlin(v)),
                                     F(1,4)*abs(u-v))

    def test_21_nonlin_classical_contraction_below_one_third(self):
        k=F(1,4)
        self.assertLess(k,F(1,3))
        self.assertLess(3*k,1)

    def test_22_classical_bound_is_stricter_than_exact_threshold(self):
        k=F(2,5)
        self.assertLess(F(1,3),k)
        self.assertGreater(3*k,1)
        # k(k+2)<1 proves k<sqrt(2)-1 without float approximation.
        self.assertLess(k*(k+2),1)

    def test_23_nonzero_forcing_yields_nontrivial_periodic_orbit(self):
        self.assertNotEqual(EVEN,0)
        self.assertNotEqual(ODD,0)
        self.assertNotEqual(EVEN,ODD)

    def test_24_source_contains_genuine_zero_coefficient_strengthening(self):
        text=TEX.read_text(encoding="utf-8")
        self.assertIn("允许零系数的经典周期压缩判据",text)
        self.assertIn(r"\frac{40}{7}",text)
        self.assertIn(r"\frac{15}{7}",text)
        self.assertIn(r"0<k<\frac13",text)


if __name__=="__main__":
    unittest.main(verbosity=2)
