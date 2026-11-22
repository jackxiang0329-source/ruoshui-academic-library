#!/usr/bin/env python3
"""Raffoul §7.2.3: corrected time-varying neutral delay, exact Fractions.

Verifies the missing delay-switching commutator J, a uniform augmented
contraction inequality, and an explicit alternating-delay exponential
stability certificate. Source-page fidelity is not claimed.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

CH=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-723.tex"
A,B,C,V=F(1,10),F(0),F(1,20),F(1,4)
PHI=C-C*V
TOTAL=abs(A-V)+abs(B-PHI)+2*abs(C)


def g(t):
    return 1 if t%2==0 else 2


def g_constant(t):
    return 1


def recurrence(history, n0, steps, delay=g):
    x={n0-2:history[0],n0-1:history[1],n0:history[2]}
    for n in range(n0,n0+steps):
        d=delay(n)
        x[n+1]=A*x[n]+B*x[n-d]+C*(x[n+1-d]-x[n-d])
    return x


def switching_term(x,r,delay=g):
    return C*(x[r+1-delay(r)]-x[r+1-delay(r+1)])


def variation_rhs(x,t,n0,delay=g,include_switch=True):
    y0=x[n0]-C*x[n0-delay(n0)]
    rhs=y0*V**(t-n0)+C*x[t-delay(t)]
    for r in range(n0,t):
        force=(A-V)*x[r]+(B-PHI)*x[r-delay(r)]
        if include_switch:
            force+=switching_term(x,r,delay)
        rhs+=force*V**(t-1-r)
    return rhs


def contraction_coefficient(t,n0):
    return abs(C)+TOTAL*sum((V**(t-1-r) for r in range(n0,t)),F(0))


def window(x,t):
    return max((abs(x[i]) for i in range(t-2,t+1)))


class RaffoulRound17VariableDelay(unittest.TestCase):
    def test_01_coefficients_exact(self):
        self.assertEqual((A,B,C,V),(F(1,10),F(0),F(1,20),F(1,4)))

    def test_02_phi_exact(self):
        self.assertEqual(PHI,F(3,80))

    def test_03_augmented_kernel_exact(self):
        self.assertEqual(TOTAL,F(23,80))

    def test_04_geometric_kernel_bound_exact(self):
        self.assertEqual(C+TOTAL*F(4,3),F(13,30))

    def test_05_uniform_alpha_one_half(self):
        self.assertLess(F(13,30),F(1,2))

    def test_06_products_of_auxiliary_v_decay(self):
        for t in range(1,80):
            self.assertEqual(V**t,F(1,4**t))

    def test_07_contraction_at_zero_is_c(self):
        self.assertEqual(contraction_coefficient(0,0),C)

    def test_08_contraction_all_finite_times(self):
        for n0 in (0,1,4,11):
            for t in range(n0,n0+75):
                self.assertLessEqual(contraction_coefficient(t,n0),F(13,30))

    def test_09_delay_alternates(self):
        for t in range(40):
            self.assertEqual((g(t),g(t+1)),(1,2) if t%2==0 else (2,1))

    def test_10_time_varying_delays_both_bounded(self):
        self.assertTrue(all(1<=g(t)<=2 for t in range(100)))

    def test_11_sample_first_step(self):
        x=recurrence([F(0),F(0),F(1)],0,4)
        self.assertEqual(x[1],F(3,20))

    def test_12_original_formula_is_wrong_when_delay_switches(self):
        x=recurrence([F(0),F(0),F(1)],0,5)
        self.assertEqual(x[1]-variation_rhs(x,1,0,include_switch=False),F(1,20))

    def test_13_commutator_restores_missing_term(self):
        x=recurrence([F(0),F(0),F(1)],0,5)
        self.assertEqual(switching_term(x,0),F(1,20))
        self.assertEqual(x[1],variation_rhs(x,1,0))

    def test_14_second_switching_term_exact(self):
        x=recurrence([F(0),F(0),F(1)],0,5)
        self.assertEqual(switching_term(x,1),F(17,400))

    def test_15_exact_variation_all_times_first_history(self):
        x=recurrence([F(0),F(0),F(1)],0,38)
        for t in range(39):
            self.assertEqual(x[t],variation_rhs(x,t,0))

    def test_16_exact_variation_all_times_signed_history(self):
        x=recurrence([F(2),F(-3,5),F(7,4)],0,35)
        for t in range(36):
            self.assertEqual(x[t],variation_rhs(x,t,0))

    def test_17_exact_variation_odd_start_phase(self):
        n0=1
        x=recurrence([F(2,3),F(1,4),F(-5,9)],n0,25)
        for t in range(n0,n0+26):
            self.assertEqual(x[t],variation_rhs(x,t,n0))

    def test_18_constant_delay_commutator_vanishes(self):
        x=recurrence([F(1,4),F(-1,3),F(1)],0,25,g_constant)
        for r in range(24):
            self.assertEqual(switching_term(x,r,g_constant),0)

    def test_19_original_formula_valid_for_constant_delay(self):
        x=recurrence([F(1,4),F(-1,3),F(1)],0,25,g_constant)
        for t in range(26):
            self.assertEqual(x[t],variation_rhs(x,t,0,g_constant,False))

    def test_20_one_step_norm_bound(self):
        x=recurrence([F(1),F(-2),F(3,4)],0,36)
        for t in range(36):
            self.assertLessEqual(abs(x[t+1]),F(1,5)*window(x,t))

    def test_21_three_step_window_contracts(self):
        x=recurrence([F(1),F(-2),F(3,4)],0,40)
        for t in range(38):
            self.assertLessEqual(window(x,t+3),F(1,5)*window(x,t))

    def test_22_exponential_history_bound(self):
        x=recurrence([F(1),F(-2),F(3,4)],0,50)
        H=window(x,0)
        for k in range(51):
            self.assertLessEqual(abs(x[k]),F(1,5)**(k//3)*H)

    def test_23_exponential_history_bound_odd_phase(self):
        n0=1
        x=recurrence([F(2,3),F(1,4),F(-5,9)],n0,40)
        H=window(x,n0)
        for k in range(41):
            self.assertLessEqual(abs(x[n0+k]),F(1,5)**(k//3)*H)

    def test_24_zero_history_is_exact_solution(self):
        x=recurrence([F(0),F(0),F(0)],0,25)
        self.assertTrue(all(v==0 for v in x.values()))

    def test_25_commutator_is_bounded_by_two_c(self):
        x=recurrence([F(4,3),F(-1),F(2)],0,25)
        for r in range(24):
            H=max(abs(v) for v in x.values())
            self.assertLessEqual(abs(switching_term(x,r)),2*abs(C)*H)

    def test_26_source_contains_augmented_kernel_and_proof(self):
        s=CH.read_text(encoding="utf-8")
        self.assertIn(r"\tag{7.2.41*}",s)
        self.assertIn(r"2|c(r)|",s)
        self.assertIn(r"\mathcal P_{\mathrm{var}}",s)

    def test_27_source_has_explicit_alternating_delay_example(self):
        s=CH.read_text(encoding="utf-8")
        self.assertIn("实际变时滞而非恒定时滞",s)
        self.assertIn(r"\frac{13}{30}",s)
        self.assertIn(r"H_{t+3}\le H_t/5",s)

    def test_28_source_does_not_claim_new_theorem_is_original(self):
        s=CH.read_text(encoding="utf-8")
        self.assertIn("并非原书定理7.2.9—7.2.11的原始假设",s)

if __name__=="__main__":
    unittest.main(verbosity=2)
