#!/usr/bin/env python3
"""Round20 Raffoul §6.5 Example 6.19: two rigorous instability families.

These are tests of the transcribed model and partial printed inequalities.
They DO NOT assert that all unknown original-book parameter restrictions hold.
Numeric sample checks supplement, not replace, the written proofs.
"""
from fractions import Fraction as F
from math import asin, sin, pi, isclose, sqrt
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]
     /"books/raffoul-difference-equations-applications-zh/chapters"
     /"chapter-06-part-65b.tex")
EPS=F(1,16)
R=F(1,4)


def f_positive(n,x):
    if x<0:
        raise ValueError("positive-branch certificate uses x >= 0")
    return float(R)*x**(1/3)+(2**n)*sin(x)


def inverse_sine_trajectory(N,target=.25):
    x=[0.]*(N+1)
    x[N]=target
    for j in range(N-1,-1,-1):
        x[j]=asin((2.0**(-j))*x[j+1])
    return x


class RaffoulRound20Example619Instability(unittest.TestCase):
    def test_01_displayed_first_condition_exact(self):
        self.assertEqual(F(1,4)*(abs(F(0))+F(1,3)),F(1,12))

    def test_02_displayed_first_condition_is_strict(self):
        self.assertLess(F(1,12),1)

    def test_03_displayed_second_condition_exact(self):
        self.assertEqual(1-2,-1)

    def test_04_displayed_second_condition_bound(self):
        self.assertLessEqual(-1,-F(1,2))

    def test_05_linear_part_zero(self):
        self.assertEqual(F(0)*EPS,0)

    def test_06_zero_is_equilibrium_even_with_cube_root(self):
        for n in range(30):
            self.assertEqual(f_positive(n,0.),0.)

    def test_07_fixed_epsilon_value(self):
        self.assertEqual(EPS,F(1,16))

    def test_08_epsilon_is_within_positive_sine_interval(self):
        self.assertLess(float(EPS),pi/2)

    def test_09_epsilon_cubed_ratio_exact(self):
        # R*x^(1/3)>=1.5*x when x<=1/16 follows from
        # x^2 < (R/(3/2))^3 = 1/216.
        self.assertLess(EPS**2,F(1,216))

    def test_10_exact_ratio_cube_equals_four(self):
        # (R*epsilon^(-2/3))^3 = R^3/epsilon^2 = 4.
        self.assertEqual(R**3/EPS**2,F(4))

    def test_11_ratio_greater_than_three_halves(self):
        self.assertGreater(4,F(27,8))

    def test_12_positive_sine_term_below_epsilon(self):
        for n in (0,1,2,5,15):
            for x in (float(EPS)/1024,float(EPS)/10,float(EPS)*.99):
                self.assertGreaterEqual((2**n)*sin(x),0)

    def test_13_one_step_growth_has_uniform_factor(self):
        for n in (0,1,2,5,15):
            for x in (float(EPS)/1024,float(EPS)/10,float(EPS)*.99):
                self.assertGreater(f_positive(n,x),1.5*x)

    def test_14_factor_proof_does_not_need_sine_growth(self):
        for x in (float(EPS)/1024,float(EPS)/10,float(EPS)*.99):
            self.assertGreater(float(R)*x**(1/3),1.5*x)

    def test_15_tiny_initial_values_still_exit(self):
        for k in (7,10,15,20,25,35):
            x=2.0**(-k)
            t=0
            while 0<x<float(EPS) and t<50:
                x=f_positive(t,x)
                t+=1
            self.assertGreaterEqual(x,float(EPS))
            self.assertLess(t,50)

    def test_16_exit_can_occur_in_finite_small_step_count(self):
        x=2.0**(-35)
        for n in range(3):
            x=f_positive(n,x)
        self.assertGreaterEqual(x,float(EPS))

    def test_17_generalized_positive_R_region(self):
        for RR in (.01,.1,.25,.7,1.,2.):
            e=min(pi/4,RR**1.5/2)
            self.assertGreater(RR*e**(-2/3),1)

    def test_18_generalized_nonnegative_sigma(self):
        for sigma in (0,.01,1.,5.):
            x=.001
            for n in (0,2,5):
                step=sigma*x+.25*x**(1/3)+(2**n)*sin(x)
                self.assertGreater(step,1.5*x)

    def test_19_backward_trajectory_targets_exact_quarter(self):
        for N in (2,3,5,8,12,16,20):
            self.assertEqual(inverse_sine_trajectory(N)[-1],.25)

    def test_20_backward_trajectory_is_nonnegative(self):
        for N in (2,3,5,8,12,16,20):
            self.assertTrue(all(x>0 for x in inverse_sine_trajectory(N)))

    def test_21_backward_values_are_in_small_domain(self):
        for N in (2,3,5,8,12,16,20):
            self.assertTrue(all(x<.5 for x in inverse_sine_trajectory(N)))

    def test_22_inverse_step_recovers_exact_forward_equation(self):
        for N in (2,3,5,8,12,16,20):
            x=inverse_sine_trajectory(N)
            for j in range(N):
                self.assertTrue(isclose((2**j)*sin(x[j]),x[j+1],
                                        rel_tol=2e-12,abs_tol=1e-90))

    def test_23_starting_amplitudes_decrease_with_goal_time(self):
        samples=[inverse_sine_trajectory(N)[0] for N in (2,3,5,8,12,16,20)]
        self.assertTrue(all(samples[i]>samples[i+1] for i in range(len(samples)-1)))

    def test_24_initial_amplitude_satisfies_certified_bound(self):
        for N in (2,3,5,8,12,16,20):
            x0=inverse_sine_trajectory(N)[0]
            upper=.25*2.0**(N-N*(N-1)/2)
            self.assertLessEqual(x0,upper)

    def test_25_asin_comparison_holds_in_full_interval(self):
        for j in range(501):
            x=.5*j/500
            self.assertLessEqual(asin(x),2*x+1e-14)

    def test_26_sine_at_zero_is_zero(self):
        for n in (0,1,10,20):
            self.assertEqual((2**n)*sin(0),0)

    def test_27_forward_iteration_recovers_target(self):
        for N in (2,3,5,8,12,16,20):
            x=inverse_sine_trajectory(N)[0]
            for j in range(N):
                x=(2**j)*sin(x)
            self.assertAlmostEqual(x,.25,places=12)

    def test_28_instability_is_not_a_claim_about_original_full_hypotheses(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("尚未读回英文全套参数条件",s)
        self.assertIn("额外限制",s)

    def test_29_tex_contains_both_counterexample_constructions(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"x_j=\arcsin(2^{-j}x_{j+1})",s)
        self.assertIn(r"2^{2/3}x_n",s)

    def test_30_tex_includes_uniform_region_statement(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\sigma\ge0",s)
        self.assertIn(r"R>0",s)
        self.assertIn(r"R\varepsilon^{-2/3}>1",s)

    def test_31_nontrivial_state_departs_from_origin(self):
        for N in (8,12,16):
            x=inverse_sine_trajectory(N)
            self.assertLess(x[0],.01)
            self.assertGreater(x[N],.2)

    def test_32_mathematically_stronger_distinction(self):
        # Equal endpoint alone is not strict violation of a <= epsilon
        # stability definition; we take epsilon_stability=1/8.
        epsilon_stability=F(1,8)
        for N in (8,12,16):
            x=inverse_sine_trajectory(N)
            self.assertGreater(x[N],float(epsilon_stability))


if __name__=="__main__":
    unittest.main(verbosity=2)
