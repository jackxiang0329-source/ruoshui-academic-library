#!/usr/bin/env python3
"""Raffoul §7.2.1: rational counterexample to the unqualified Lemma 7.3.

The transcribed bound (7.2.27) guarantees a self-map of the 1/sqrt(3)
closed ball, but does NOT guarantee that the corrected integral operator
is a large contraction. All substantive tests use exact Fractions.
"""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]
     / "books/raffoul-difference-equations-applications-zh/chapters"
     / "chapter-07-part-721.tex")
A=F(3,5)
EPS=F(1,3)
H=lambda u: u-u**3


def z(t):
    return F(0) if t==0 else (EPS if t%2==0 else -EPS)


def w(t):
    return F(0)


def corrected_B_value(t, sequence=z, a=A):
    if t==0:
        return F(0)
    return sum((a*H(sequence(s))*(-a)**(t-1-s)
                for s in range(t)),F(0))


def original_B_value(t, sequence, a=A):
    return sum((a*H(sequence(s))*a**(t-1-s)
                for s in range(t)),F(0))


def geometric_weight(t,a=A):
    return sum((a**j for j in range(1,t+1)),F(0))


class RaffoulRound19LargeContraction(unittest.TestCase):
    def test_01_fixed_initial_values_agree(self):
        self.assertEqual(z(0),w(0))

    def test_02_both_sequences_belong_to_ball(self):
        self.assertLess(float(EPS),1/sqrt(3))
        for t in range(100):
            self.assertLessEqual(abs(z(t)),EPS)

    def test_03_h_at_test_amplitude_is_eight_over_27(self):
        self.assertEqual(H(EPS),F(8,27))

    def test_04_h_is_odd(self):
        for u in (F(0),F(1,3),F(2,5),F(-7,20)):
            self.assertEqual(H(-u),-H(u))

    def test_05_h_contracts_test_pair(self):
        self.assertLess(abs(H(EPS)-H(0)),EPS)
        self.assertEqual(H(EPS)/EPS,F(8,9))

    def test_06_original_weight_sum_zero_at_t0(self):
        self.assertEqual(geometric_weight(0),0)

    def test_07_weight_sum_closed_form(self):
        for t in range(1,80):
            self.assertEqual(geometric_weight(t),
                             F(3,2)*(1-A**t))

    def test_08_original_source_bound_holds_every_finite_t(self):
        for t in range(100):
            self.assertLessEqual(geometric_weight(t),F(3,2))

    def test_09_kernel_sup_is_three_halves(self):
        self.assertEqual(A/(1-A),F(3,2))
        self.assertGreater(A/(1-A),1)

    def test_10_corrected_B_initial_condition(self):
        self.assertEqual(corrected_B_value(0),0)

    def test_11_corrected_B_first_step(self):
        self.assertEqual(corrected_B_value(1),0)

    def test_12_exact_closed_form_corrected_B(self):
        for t in range(2,65):
            self.assertEqual(corrected_B_value(t),
                             (-1)**(t-1)*F(4,9)*(1-A**(t-1)))

    def test_13_corrected_B_z_bounded_inside_legal_ball(self):
        for t in range(75):
            self.assertLessEqual(abs(corrected_B_value(t)),F(4,9))
            self.assertLessEqual(float(abs(corrected_B_value(t))),1/sqrt(3))

    def test_14_corrected_B_of_zero_is_identically_zero(self):
        for t in range(60):
            self.assertEqual(corrected_B_value(t,w),0)

    def test_15_distance_of_input_pair_is_one_third(self):
        self.assertEqual(max(abs(z(t)-w(t)) for t in range(90)),F(1,3))

    def test_16_first_strict_expansion_occurs_at_t4(self):
        self.assertLess(abs(corrected_B_value(3)),EPS)
        self.assertGreater(abs(corrected_B_value(4)),EPS)

    def test_17_exact_t4_output(self):
        self.assertEqual(abs(corrected_B_value(4)),F(392,1125))

    def test_18_norm_sup_is_four_ninths(self):
        self.assertEqual(F(4,9),F(3,2)*H(EPS))
        for t in range(2,70):
            self.assertLess(abs(corrected_B_value(t)),F(4,9))

    def test_19_expansion_ratio_is_four_thirds(self):
        self.assertEqual(F(4,9)/EPS,F(4,3))

    def test_20_failure_even_of_nonexpansiveness(self):
        self.assertGreater(abs(corrected_B_value(4)-corrected_B_value(4,w)),
                           max(abs(z(t)-w(t)) for t in range(60)))

    def test_21_original_uncorrected_kernel_also_can_expand(self):
        # B_src fails its own large contraction claim, even though B_src
        # itself does not solve the intended original recurrence.
        const=lambda t:F(0) if t==0 else EPS
        for t in range(2,65):
            self.assertEqual(original_B_value(t,const),
                             F(4,9)*(1-A**(t-1)))
        self.assertGreater(original_B_value(4,const),EPS)
        self.assertEqual((F(4,9))/EPS,F(4,3))

    def test_22_sufficient_repair_K_le_one_illustration(self):
        self.assertEqual(F(1,2)/(1-F(1,2)),1)
        self.assertLess(H(EPS)*F(1),EPS)

    def test_23_nonstrict_factor_when_c_goes_to_half(self):
        self.assertEqual(F(1,2)/(1-F(1,2)),F(1))

    def test_24_source_contains_rational_explicit_counterexample(self):
        text=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\frac43\,\|z-w\|_\infty",text)
        self.assertIn(r"K=\sum_{j=1}^{\infty}(3/5)^j",text)
        self.assertIn("交错",text)
        self.assertIn(r"B_{\mathrm{src}}p",text)

    def test_25_source_retains_precise_extra_hypothesis(self):
        text=TEX.read_text(encoding="utf-8")
        self.assertIn(r"K:=\sup_{t\ge0}",text)
        self.assertIn("并额外要求",text)


if __name__=="__main__":
    unittest.main(verbosity=2)
