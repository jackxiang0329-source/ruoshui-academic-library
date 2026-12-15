#!/usr/bin/env python3
"""Raffoul §7.2.1: distinguish a forward-time Banach space from Z histories.

Exact rational counterexample: a natural identity extension of the corrected
Volterra fixed-point map to negative times is not a large contraction, even
when K=1/3<1 and the source kernel bound (7.2.27) is satisfied.
"""
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
import unittest

TEX=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-721.tex"
A=F(1,4)
EPS=F(1,4)


def H(x):
    return x-x**3


def z(t):
    return EPS if t==-1 else F(0)


def w(t):
    return F(0)


def z_positive(t):
    return EPS if t%2==1 and t>=1 else F(0)


def forward_B(seq,t,initial=F(0)):
    if t<0:
        raise ValueError("forward-time operator undefined for negative t")
    part=initial*(-A)**t
    part+=sum((A*H(seq(s))*(-A)**(t-1-s) for s in range(t)),F(0))
    return part


def identity_extension(seq,t):
    return seq(t) if t<0 else forward_B(seq,t)


class RaffoulRound20DomainQA(unittest.TestCase):
    def test_01_domain_a_one_quarter(self):
        self.assertEqual(A,F(1,4))

    def test_02_source_kernel_sums_to_one_third(self):
        self.assertEqual(A/(1-A),F(1,3))

    def test_03_strengthened_K_is_strict(self):
        self.assertLess(A/(1-A),1)

    def test_04_source_727_at_zero_initial(self):
        self.assertLess(F(2,9)*A/(1-A),F(1,3))

    def test_05_negative_history_data_within_ball(self):
        self.assertLess(float(EPS),1/sqrt(3))
        for t in range(-30,31):
            self.assertLessEqual(abs(z(t)),EPS)

    def test_06_histories_agree_at_zero(self):
        self.assertEqual(z(0),w(0))

    def test_07_positive_histories_identical(self):
        for t in range(70):
            self.assertEqual(z(t),w(t))

    def test_08_negative_histories_are_different(self):
        self.assertEqual(z(-1)-w(-1),F(1,4))

    def test_09_forward_operator_refuses_negative_times(self):
        with self.assertRaises(ValueError):
            forward_B(z,-1)

    def test_10_forward_outputs_are_all_zero_for_z(self):
        for t in range(55):
            self.assertEqual(forward_B(z,t),0)

    def test_11_forward_outputs_are_all_zero_for_w(self):
        for t in range(55):
            self.assertEqual(forward_B(w,t),0)

    def test_12_identity_extension_retains_negative_history(self):
        for t in range(-20,0):
            self.assertEqual(identity_extension(z,t),z(t))

    def test_13_extended_input_distance_exact(self):
        self.assertEqual(max(abs(z(t)-w(t)) for t in range(-20,55)),EPS)

    def test_14_extended_output_distance_exact(self):
        self.assertEqual(max(abs(identity_extension(z,t)-identity_extension(w,t))
                             for t in range(-20,55)),EPS)

    def test_15_no_strict_contraction_on_two_sided_space(self):
        input_norm=max(abs(z(t)-w(t)) for t in range(-20,55))
        output_norm=max(abs(identity_extension(z,t)-identity_extension(w,t))
                        for t in range(-20,55))
        self.assertEqual(input_norm,output_norm)
        self.assertGreater(output_norm,0)

    def test_16_forward_time_restriction_has_zero_distance(self):
        self.assertEqual(max(abs(z(t)-w(t)) for t in range(55)),0)

    def test_17_nontrivial_forward_time_map_is_well_defined(self):
        for t in range(1,50):
            self.assertLessEqual(abs(forward_B(z_positive,t)),F(1,3)*EPS)

    def test_18_forward_map_preserves_fixed_start(self):
        for initial in (F(-1,4),F(0),F(1,5)):
            self.assertEqual(forward_B(z_positive,0,initial),initial)

    def test_19_forward_map_has_nontrivial_output(self):
        self.assertNotEqual(forward_B(z_positive,2),0)

    def test_20_source_distinguishes_M_and_forward_M_plus(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\mathbb Z_{\ge0}\to\mathbb R",s)
        self.assertIn("M^+",s)

    def test_21_source_contains_identity_extension_obstruction(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"(Bz)(t)=z(t)",s)
        self.assertIn(r"K=\sum_{j\ge1}4^{-j}=1/3",s)

    def test_22_source_uses_forward_space_in_lemma_73(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("非负时间闭球",s)
        self.assertIn(r"B(M^+)\subseteq M^+",s)

    def test_23_source_retains_printed_space_separately(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"M=\left\{\phi:\mathbb Z\to\mathbb R",s)

    def test_24_no_fictional_source_page_verification(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("现存转录",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
