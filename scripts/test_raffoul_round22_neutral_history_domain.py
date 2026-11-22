#!/usr/bin/env python3
"""Raffoul 7.2.9--11: causal bounded-delay half-line is the true Banach domain.

Every numeric test is exact Fraction arithmetic. It tests the domain
obstruction independently of previously repaired constant-delay kernel
and the J(r) commutator for genuinely varying delays.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]/
     "books/raffoul-difference-equations-applications-zh/chapters"/
     "chapter-07-part-723.tex")
T0=0
K=2
V=F(1,4)


def z(t):
    return F(1,4) if t == -3 else F(0)


def w(t):
    return F(0)


def kernel_mass(t):
    return sum((V**(t-r) for r in range(t)), F(0))


def fixed_point_value(seq,t):
    """Corrected neutral formula for a=b=c=0, g=2, v=1/4, t>=0."""
    if t<0:
        raise ValueError("not specified outside actual forward-time domain")
    return seq(0)*V**t-sum((V**(t-r)*seq(r) for r in range(t)),F(0))


def identity_extension(seq,t):
    return seq(t) if t < -K else (F(0) if -K<=t<=T0
                                  else fixed_point_value(seq,t))


class RaffoulRound22NeutralDomain(unittest.TestCase):
    def test_01_fixed_history_interval_exact(self):
        self.assertEqual(list(range(-K,T0+1)),[-2,-1,0])

    def test_02_full_domain_starts_at_minus_k(self):
        self.assertEqual(min(range(-K,12)),-2)

    def test_03_data_minus_three_outside_history(self):
        self.assertLess(-3,T0-K)

    def test_04_two_inputs_agree_on_entire_history(self):
        for t in range(-2,1):
            self.assertEqual(z(t),w(t))

    def test_05_only_unprescribed_remote_history_differs(self):
        for t in range(-20,25):
            if t!=-3:
                self.assertEqual(z(t),w(t))
        self.assertEqual(z(-3)-w(-3),F(1,4))

    def test_06_v_product_bound_at_t0(self):
        self.assertEqual(V**0,1)

    def test_07_auxiliary_product_is_nonzero(self):
        for t in range(20):
            self.assertGreater(V**t,0)

    def test_08_auxiliary_product_decays(self):
        self.assertLess(V**15,F(1,1000000))

    def test_09_exact_kernel_sum_formula(self):
        for t in range(70):
            self.assertEqual(kernel_mass(t),F(1,3)*(1-V**t))

    def test_10_kernel_sum_is_strictly_under_one_third(self):
        for t in range(70):
            self.assertLess(kernel_mass(t),F(1,3))

    def test_11_source_741_bound_with_alpha_one_half(self):
        for t in range(70):
            self.assertLessEqual(kernel_mass(t),F(1,2))

    def test_12_source_741_bound_is_not_about_free_negative_history(self):
        self.assertEqual(kernel_mass(0),0)
        self.assertEqual(kernel_mass(1),F(1,4))

    def test_13_forward_operator_not_defined_before_t0(self):
        with self.assertRaises(ValueError):
            fixed_point_value(z,-3)

    def test_14_forward_operator_agrees_at_initial_point(self):
        self.assertEqual(fixed_point_value(z,0),0)
        self.assertEqual(fixed_point_value(w,0),0)

    def test_15_forward_operator_agrees_on_both_inputs(self):
        for t in range(1,60):
            self.assertEqual(fixed_point_value(z,t),
                             fixed_point_value(w,t))

    def test_16_extension_leaves_t_minus_three_different(self):
        self.assertEqual(identity_extension(z,-3),F(1,4))
        self.assertEqual(identity_extension(w,-3),0)

    def test_17_extension_fixed_history_is_preserved(self):
        for t in (-2,-1,0):
            self.assertEqual(identity_extension(z,t),0)
            self.assertEqual(identity_extension(w,t),0)

    def test_18_extension_forward_outputs_equal(self):
        for t in range(1,60):
            self.assertEqual(identity_extension(z,t),
                             identity_extension(w,t))

    def test_19_input_two_sided_norm_difference(self):
        self.assertEqual(max(abs(z(t)-w(t)) for t in range(-20,60)),F(1,4))

    def test_20_output_two_sided_norm_difference(self):
        self.assertEqual(max(abs(identity_extension(z,t)-identity_extension(w,t))
                             for t in range(-20,60)),F(1,4))

    def test_21_no_strict_contraction_on_two_sided_extension(self):
        din=max(abs(z(t)-w(t)) for t in range(-20,60))
        dout=max(abs(identity_extension(z,t)-identity_extension(w,t))
                 for t in range(-20,60))
        self.assertEqual(dout,din)
        self.assertGreater(din,0)

    def test_22_on_correct_halfline_difference_is_zero(self):
        self.assertEqual(max(abs(z(t)-w(t)) for t in range(-2,60)),0)

    def test_23_different_history_fixed_point_is_still_not_identity(self):
        start=lambda t:F(1,5) if t==0 else F(0)
        self.assertEqual(fixed_point_value(start,1),0)
        self.assertEqual(fixed_point_value(start,2),0)

    def test_24_causal_corrected_operator_only_uses_known_past(self):
        seq=lambda t:F(t+5,7)
        for t in range(0,8):
            self.assertEqual(fixed_point_value(seq,t),
                             seq(0)*V**t-
                             sum((V**(t-r)*seq(r) for r in range(t)),F(0)))

    def test_25_source_uses_actual_halfline_for_original_729(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"S=\{z:I_{t_0,k}\to\mathbb R:",s)
        self.assertIn(r"I_{t_0,k}=\{t_0-k,t_0-k+1,\ldots\}",s)

    def test_26_source_has_a_formal_identity_extension_counterexample(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"v=1/4",s)
        self.assertIn(r"\frac13(1-4^{-t})",s)
        self.assertIn("t=-3",s)

    def test_27_source_fixes_asymptotic_space_too(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"S^*=\{\phi:I_{t_0,k}\to\mathbb R:",s)
        self.assertIn(r"\phi(t)\to0\ (t\to+\infty)",s)

    def test_28_source_still_records_undistorted_original_formula(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\tag{7.2.40}",s)
        self.assertIn(r"\tag{7.2.40*}",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
