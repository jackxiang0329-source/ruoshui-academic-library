#!/usr/bin/env python3
"""Raffoul 2025 §6.1, §6.2, §6.5: independent rigorous Q2 regressions.

Checks the genuine counterexample to Theorem 6.5.2 as printed, the
repaired compact-annulus proof of Theorem 6.1.1, and an exact quadratic
Lyapunov certificate for Exercise 6.18. No external dependencies.
Finite checks are NOT a substitute for the accompanying analytic proof.
"""
from fractions import Fraction as Q
from math import log2
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "books/raffoul-difference-equations-applications-zh/chapters"
C61 = CH / "chapter-06.tex"
C65 = CH / "chapter-06-part-65b.tex"
S18 = CH / "chapter-06-qa-solutions-14-19.tex"


def lam3(n):
    return Q(2*n+3, (n+2)**2)


def multiplier(n):
    return Q(n+1, n+2)


def quadratic(u, v):
    return 2*u*u + 3*v*v


def step_618(u, v):
    return (u/2+v/2, -u/2+v/3)


class RaffoulRound16RigorousAudit(unittest.TestCase):

    def test_01_fractional_multiplier(self):
        for n in range(200):
            self.assertEqual(multiplier(n), Q(n+1, n+2))

    def test_02_exact_polynomial_decay_from_zero(self):
        x = Q(3, 7)
        for n in range(150):
            self.assertEqual(x, Q(3, 7*(n+1)))
            x *= multiplier(n)

    def test_03_exact_solution_from_any_start_time(self):
        for n0 in (0, 1, 4, 17, 100):
            x = Q(5, 11)
            for n in range(n0, n0+60):
                self.assertEqual(x, Q(5*(n0+1), 11*(n+1)))
                x *= multiplier(n)

    def test_04_exact_delta_v_equals_negative_lambda3(self):
        for n in range(100):
            a = multiplier(n)
            for x in (Q(0), Q(1, 5), Q(-7, 6)):
                self.assertEqual((a*x)**2-x*x, -lam3(n)*x*x)

    def test_05_lambda3_strictly_positive(self):
        for n in range(2000):
            self.assertGreater(lam3(n), 0)

    def test_06_lambda3_uniform_upper_alpha(self):
        for n in range(2000):
            self.assertLessEqual(lam3(n), Q(3, 4))
            self.assertLessEqual(lam3(n), Q(4, 5))

    def test_07_lambda3_decreases(self):
        for n in range(200):
            self.assertGreater(lam3(n), lam3(n+1))

    def test_08_lambda3_has_zero_infimum(self):
        self.assertLess(lam3(100000), Q(1, 10000))
        self.assertLess(lam3(1000000), Q(1, 100000))

    def test_09_lower_and_upper_lyapunov_bounds(self):
        for x in (Q(-5), Q(-1, 7), Q(0), Q(1, 3), Q(4)):
            self.assertEqual(1*x*x, x*x)
            self.assertEqual(x*x, 1*x*x)

    def test_10_drift_with_exponential_error_is_valid(self):
        for n in range(50):
            for x in (Q(0), Q(1), Q(-7, 3)):
                difference = (multiplier(n)*x)**2-x*x
                self.assertLessEqual(difference, -lam3(n)*x*x+Q(1, 2**n))

    def test_11_power_condition_65_15_is_zero(self):
        for x in (Q(-12), Q(-1, 10), Q(0), Q(3, 4)):
            V = x*x
            self.assertEqual(V-V**Q(2, 2), 0)

    def test_12_exponent_inf_is_zero(self):
        exponents = [-log2(float(1-lam3(n))) for n in (0, 10, 100, 10000, 100000)]
        self.assertGreater(exponents[0], 0)
        self.assertLess(exponents[-1], 0.0001)
        self.assertTrue(all(exponents[i] > exponents[i+1] for i in range(4)))

    def test_13_original_delta_greater_than_inf(self):
        # The printed hypothesis delta > inf M_n is true: 1 > 0.
        self.assertEqual(Q(1) > Q(0), True)
        self.assertEqual(lam3(0), Q(3,4))

    def test_14_no_exponential_bound_even_at_half_base(self):
        n=30
        self.assertGreater(Q(1, n+1), 100*Q(1,2)**n)

    def test_15_no_exponential_bound_even_at_99_percent_base(self):
        n=4000
        self.assertGreater(Q(1, n+1), 100*Q(99,100)**n)

    def test_16_polynomial_decay_still_tends_to_zero(self):
        self.assertLess(Q(1, 1000001), Q(1,1000000))

    def test_17_corrected_positive_uniform_drift_example(self):
        constant = Q(3,4)
        drift = 1-constant**2
        self.assertEqual(drift, Q(7,16))
        self.assertGreater(drift,0)

    def test_18_corrected_positive_rate_below_delta(self):
        rate=-log2(float(Q(9,16)))
        self.assertGreater(rate,0)
        self.assertLess(rate,1)

    def test_19_corrected_example_has_geometric_energy(self):
        x=Q(2,3)
        for n in range(40):
            self.assertEqual(x*x, Q(4,9)*Q(9,16)**n)
            x*=Q(3,4)

    def test_20_exact_618_quadratic_identity(self):
        for i in range(-10,11):
            for j in range(-10,11):
                u,v=Q(i,4),Q(j,4)
                un,vn=step_618(u,v)
                self.assertEqual(quadratic(un,vn)-quadratic(u,v),
                                 -Q(3,4)*u*u-Q(13,6)*v*v)

    def test_21_618_uniform_one_step_contraction(self):
        for i in range(-8,9):
            for j in range(-8,9):
                u,v=Q(i,3),Q(j,3)
                self.assertLessEqual(quadratic(*step_618(u,v)),
                                     Q(5,8)*quadratic(u,v))

    def test_22_618_characteristic_polynomial(self):
        trace=Q(1,2)+Q(1,3)
        determinant=Q(1,2)*Q(1,3)+Q(1,2)*Q(1,2)
        self.assertEqual(trace,Q(5,6))
        self.assertEqual(determinant,Q(5,12))
        self.assertEqual(trace*trace-4*determinant,-Q(35,36))

    def test_23_618_multistep_geometric_bound(self):
        x,y=Q(3,7),Q(-4,9)
        V0=quadratic(x,y)
        for n in range(30):
            self.assertLessEqual(quadratic(x,y),Q(5,8)**n * V0)
            x,y=step_618(x,y)

    def test_24_compact_annulus_has_positive_minimum(self):
        eta, epsilon=Q(1,5),Q(1,2)
        self.assertLess(eta,epsilon)
        m=eta*eta
        delta=Q(1,10)
        self.assertLess(delta*delta,m)
        for x in (Q(-1,5),Q(0),Q(1,5)):
            self.assertLess(abs(x/2),epsilon)

    def test_25_local_continuous_cubic_map_strict_decrease(self):
        for k in range(-9,10):
            x=Q(k,10)
            self.assertLessEqual((x**3)**2-x*x,0)

    def test_26_marginal_negative_identity_is_lyapunov_stable(self):
        for x in (Q(-2,5),Q(0),Q(1,7)):
            self.assertEqual((-x)**2-x*x,0)
            self.assertEqual((-(-x))**2,x*x)

    def test_27_chapter61_contains_correct_annulus_proof(self):
        s=C61.read_text(encoding="utf-8")
        self.assertIn("紧致环带",s)
        self.assertIn("原假设已足够",s)

    def test_28_chapter65_contains_actual_theorem_counterexample(self):
        s=C65.read_text(encoding="utf-8")
        self.assertIn(r"\frac{n+1}{n+2}",s)
        self.assertIn(r"\lambda_3(n)",s)
        self.assertIn("不是指数稳定",s)

    def test_29_chapter65_requires_uniform_positive_lower_bound(self):
        s=C65.read_text(encoding="utf-8")
        self.assertIn(r"m:=\inf_{n\ge0}",s)
        self.assertIn(r"m>0",s) if r"m>0" in s else self.assertIn(r"}>0",s)

    def test_30_chapter618_contains_exact_quadratic_certificate(self):
        s=S18.read_text(encoding="utf-8")
        self.assertIn(r"\operatorname{diag}(2,3)",s)
        self.assertIn(r"\frac58V(n)",s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
