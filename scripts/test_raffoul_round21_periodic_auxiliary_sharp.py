#!/usr/bin/env python3
"""Round21 Raffoul Example 7.2: universal obstruction of theorem 7.2.8's
coarse coefficient and a corrected exact-residual periodic contraction.

Mathematical statement is proved in chapter-07-part-722.tex. Samples below
are independent exact Fraction regressions, not full English-source Q1.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]
     /"books/raffoul-difference-equations-applications-zh/chapters"
     /"chapter-07-part-722.tex")

def a(t):
    return F(0) if t%2==0 else F(2)

def v(t):
    return F(1,10) if t%2==0 else F(2)

def vf(t,u,w):
    return u if t%2==0 else w

def prod(g,start,end):
    out=F(1)
    for j in range(start,end):
        out*=g(j)
    return out

def f(x,k=F(1,10)):
    return k*x/(1+x*x)

def coarse_kernel(u,w,k,t):
    g=lambda j:vf(j,u,w)
    p=u*w
    if p==1:
        raise ZeroDivisionError("auxiliary monodromy equals 1")
    return sum(((abs(a(r))+abs(g(r))+k)*abs(prod(g,r+1,t))
                for r in range(t-2,t)),F(0))/abs(1-p)

def sharp_kernel(u,w,k,t):
    g=lambda j:vf(j,u,w)
    p=u*w
    if p==1:
        raise ZeroDivisionError("auxiliary monodromy equals 1")
    return sum(((abs(a(r)-g(r))+k)*abs(prod(g,r+1,t))
                for r in range(t-2,t)),F(0))/abs(1-p)

def Qop(phi,t,k=F(1,10)):
    p=prod(v,t-2,t)
    return sum(((((a(r)-v(r))*phi(r))+f(phi(r),k))*prod(v,r+1,t)
                for r in range(t-2,t)),F(0))/(1-p)

def sample_phi(t):
    return F(3,5) if t%2==0 else F(-2,7)

def sample_psi(t):
    return F(-1,2) if t%2==0 else F(4,9)


class RaffoulRound21PeriodicSharp(unittest.TestCase):
    def test_01_a_has_zero_even_and_two_odd(self):
        for t in range(-10,11):
            self.assertEqual(a(t),0 if t%2==0 else 2)

    def test_02_coarse_formula_exact_for_even_time(self):
        for u in (F(1,10),F(-1,3),F(3,2)):
            for w in (F(2),F(-1,2),F(3)):
                if u*w==1:continue
                expect=(abs(u*w)+2+abs(w)+F(1,10)*(1+abs(w)))/abs(1-u*w)
                self.assertEqual(coarse_kernel(u,w,F(1,10),2),expect)

    def test_03_universal_coarse_obstruction_by_triangle(self):
        for u in (F(-5),F(-1,3),F(1,10),F(2)):
            for w in (F(-4),F(-1,2),F(1,10),F(2),F(5)):
                if u*w==1:continue
                numerator=abs(u*w)+2+abs(w)
                self.assertGreater(numerator,1+abs(u*w))
                self.assertLessEqual(abs(1-u*w),1+abs(u*w))

    def test_04_coarse_kernel_always_greater_than_one_samples(self):
        for u in (F(-5),F(-1,3),F(1,10),F(2)):
            for w in (F(-4),F(-1,2),F(1,10),F(2),F(5)):
                if u*w==1:continue
                self.assertGreater(coarse_kernel(u,w,F(0),2),1)

    def test_05_monodromy_one_is_inadmissible(self):
        with self.assertRaises(ZeroDivisionError):
            coarse_kernel(F(1,2),F(2),F(0),2)

    def test_06_printed_auxiliary_given_example(self):
        # v(t)=(-1)^t/2 gives u=1/2,w=-1/2
        self.assertEqual(coarse_kernel(F(1,2),F(-1,2),F(0),2),F(11,5))

    def test_07_selected_auxiliary_nonzero_both_phases(self):
        self.assertEqual((v(0),v(1)),(F(1,10),F(2)))

    def test_08_selected_auxiliary_period_two(self):
        for t in range(-10,11):
            self.assertEqual(v(t),v(t+2))

    def test_09_selected_auxiliary_monodromy(self):
        for t in range(-10,11):
            self.assertEqual(prod(v,t-2,t),F(1,5))

    def test_10_one_minus_auxiliary_monodromy(self):
        self.assertEqual(1-v(0)*v(1),F(4,5))

    def test_11_exact_residual_even(self):
        self.assertEqual(abs(a(0)-v(0)),F(1,10))

    def test_12_exact_residual_odd(self):
        self.assertEqual(abs(a(1)-v(1)),F(0))

    def test_13_sharp_even_kernel_at_k_zero(self):
        self.assertEqual(sharp_kernel(v(0),v(1),F(0),2),F(1,4))

    def test_14_sharp_odd_kernel_at_k_zero(self):
        self.assertEqual(sharp_kernel(v(0),v(1),F(0),1),F(1,8))

    def test_15_sharp_even_kernel_at_ten_percent(self):
        self.assertEqual(sharp_kernel(v(0),v(1),F(1,10),2),F(5,8))

    def test_16_sharp_odd_kernel_at_ten_percent(self):
        self.assertEqual(sharp_kernel(v(0),v(1),F(1,10),1),F(21,80))

    def test_17_both_phase_contractions_strict(self):
        for t in range(-9,10):
            self.assertLess(sharp_kernel(v(0),v(1),F(1,10),t),1)

    def test_18_even_threshold_k_one_fifth(self):
        self.assertEqual(sharp_kernel(v(0),v(1),F(1,5),2),1)

    def test_19_even_below_threshold_strict(self):
        for k in (F(0),F(1,100),F(1,10),F(19,100)):
            self.assertLess(sharp_kernel(v(0),v(1),k,2),1)

    def test_20_both_kernel_phases_below_one_fifth(self):
        for k in (F(0),F(1,100),F(1,10),F(19,100)):
            self.assertLess(sharp_kernel(v(0),v(1),k,1),1)
            self.assertLess(sharp_kernel(v(0),v(1),k,2),1)

    def test_21_original_coarse_bound_fails_for_good_auxiliary(self):
        self.assertGreater(coarse_kernel(v(0),v(1),F(1,10),2),1)

    def test_22_nonlinear_forcing_global_lipschitz_samples(self):
        vals=[F(-4),F(-1),F(0),F(1,5),F(2),F(3)]
        k=F(1,10)
        for x in vals:
            for y in vals:
                self.assertLessEqual(abs(f(x,k)-f(y,k)),k*abs(x-y))

    def test_23_fixed_point_zero_for_both_phases(self):
        zero=lambda t:F(0)
        for t in range(-12,13):
            self.assertEqual(Qop(zero,t),0)

    def test_24_periodic_Qop_maps_periodic_input_to_periodic(self):
        for t in range(-10,11):
            self.assertEqual(Qop(sample_phi,t),Qop(sample_phi,t+2))

    def test_25_sharp_bound_controls_exact_Qop_difference(self):
        d=max(abs(sample_phi(t)-sample_psi(t)) for t in (0,1))
        for t in range(-10,11):
            lhs=abs(Qop(sample_phi,t)-Qop(sample_psi,t))
            bound=sharp_kernel(v(0),v(1),F(1,10),t)*d
            self.assertLessEqual(lhs,bound)

    def test_26_true_Qop_is_strict_contraction_in_example(self):
        d=max(abs(sample_phi(t)-sample_psi(t)) for t in (0,1))
        for t in (0,1):
            self.assertLess(abs(Qop(sample_phi,t)-Qop(sample_psi,t)),d)

    def test_27_source_contains_universal_nonzero_v_obstruction(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("任何非零二周期辅助数列",s)
        self.assertIn(r"C_{\mathrm{src}}(2)",s)

    def test_28_source_has_exact_residual_sharpened_theorem(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("保留精确残差的辅助周期压缩判据",s)
        self.assertIn(r"|a(r)-v(r)|+k",s)

    def test_29_source_has_sharp_valid_example(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"C_{\mathrm{even}}=\frac58<1",s)
        self.assertIn(r"C_{\mathrm{odd}}=\frac{21}{80}<1",s)

    def test_30_source_distinguishes_rough_sharp_true_thresholds(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("原印的$|a|+|v|+k$判据",s)
        self.assertIn(r"k\le\sqrt2-1",s)


    def test_31_optimized_auxiliary_is_nonzero_below_one_third(self):
        for k in (F(0),F(1,10),F(1,5),F(3,10),F(8,25),F(83,250)):
            u=(1-3*k)/8
            self.assertGreater(u,0)
            self.assertLess(2*u,1)

    def test_32_optimized_coefficients_at_k_zero(self):
        self.assertEqual((1-3*F(0))/8,F(1,8))
        self.assertEqual(sharp_kernel(F(1,8),F(2),F(0),2),F(1,3))
        self.assertEqual(sharp_kernel(F(1,8),F(2),F(0),1),F(1,6))

    def test_33_optimized_at_one_tenth(self):
        k=F(1,10); u=(1-3*k)/8
        self.assertEqual(u,F(7,80))
        self.assertEqual(sharp_kernel(u,F(2),k,2),F(19,33))
        self.assertEqual(sharp_kernel(u,F(2),k,1),F(157,660))

    def test_34_optimized_at_one_fifth(self):
        k=F(1,5); u=(1-3*k)/8
        self.assertEqual(u,F(1,20))
        self.assertEqual(sharp_kernel(u,F(2),k,2),F(7,9))
        self.assertEqual(sharp_kernel(u,F(2),k,1),F(13,45))

    def test_35_optimized_at_three_tenths(self):
        k=F(3,10); u=(1-3*k)/8
        self.assertEqual(u,F(1,80))
        self.assertEqual(sharp_kernel(u,F(2),k,2),F(37,39))
        self.assertEqual(sharp_kernel(u,F(2),k,1),F(253,780))

    def test_36_optimized_near_one_third(self):
        k=F(83,250); u=(1-3*k)/8
        self.assertEqual(u,F(1,2000))
        self.assertEqual(sharp_kernel(u,F(2),k,2),F(997,999))

    def test_37_both_optimized_kernel_phases_are_strict(self):
        for k in (F(0),F(1,10),F(1,5),F(3,10),F(8,25),F(83,250)):
            u=(1-3*k)/8
            for t in (1,2):
                self.assertLess(sharp_kernel(u,F(2),k,t),1)

    def test_38_even_margin_is_exact_positive(self):
        for k in (F(0),F(1,10),F(1,5),F(3,10),F(8,25)):
            u=(1-3*k)/8
            self.assertEqual(1-2*u-(2*u+3*k),(1-3*k)/2)
            self.assertGreater((1-3*k)/2,0)

    def test_39_odd_margin_is_exact_positive(self):
        for k in (F(0),F(1,10),F(1,5),F(3,10),F(8,25)):
            u=(1-3*k)/8
            self.assertEqual(1-2*u-(u+(1+u)*k),(5+3*k*k)/8)
            self.assertGreater((5+3*k*k)/8,0)

    def test_40_universal_sharp_obstruction_for_k_at_least_one_third(self):
        for k in (F(1,3),F(2,5),F(1),F(2)):
            for u in (F(-3),F(-1,10),F(1,20),F(3,2)):
                for w in (F(-4),F(-1,10),F(1,5),F(2),F(3)):
                    if u*w==1:continue
                    self.assertGreaterEqual(sharp_kernel(u,w,k,2),1)

    def test_41_optimal_auxiliary_approaches_zero_as_k_to_one_third(self):
        self.assertEqual((1-3*F(1,3))/8,0)
        # v(t) != 0 is part of the theorem, so k=1/3 is excluded
        self.assertGreater((1-3*F(83,250))/8,0)

    def test_42_source_states_optimized_iff_certification_threshold(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("充要范围正好是",s)
        self.assertIn(r"0\le k<\frac13",s)
        self.assertIn(r"C_{\rm sharp}(2)",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
