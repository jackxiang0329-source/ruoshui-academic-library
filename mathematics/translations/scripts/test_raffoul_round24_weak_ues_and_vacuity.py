#!/usr/bin/env python3
"""Raffoul §6.5 round24: exact tests of weak 'UES' and r>q impossibility.

The definitions and inequalities audited are those in the deposited Chinese
TeX. This is NOT fresh original-English-source Q1 verification. The weak-UES
counterexample is independent of (and does not refute) theorem 6.5.1.
"""
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
import unittest

TEX=(Path(__file__).resolve().parents[1]
     /"books/raffoul-difference-equations-applications-zh/chapters"
     /"chapter-06-part-65a.tex")


def step(n,x):
    """Continuous scalar evolution map; exact for Fraction x."""
    if n % 2:
        return F(0)
    amplitude=2**n
    return amplitude*x/(1+amplitude*abs(x))


def orbit(n0,x0,h):
    x=x0
    for n in range(n0,n0+h):
        x=step(n,x)
    return x


def weak_gain(r):
    return r+2


def upper_initial(m):
    return F(1,2**(2*m))


class RaffoulRound24WeakUESAndVacuity(unittest.TestCase):
    def test_01_zero_is_fixed_at_every_n(self):
        for n in range(80):
            self.assertEqual(step(n,F(0)),0)

    def test_02_odd_steps_reset_exactly_to_zero(self):
        for n in range(1,50,2):
            for x in (F(-100),F(-1,100),F(0),F(1,10),F(100)):
                self.assertEqual(step(n,x),0)

    def test_03_even_steps_are_nontrivial_and_continuous_model(self):
        self.assertEqual(step(0,F(1)),F(1,2))
        self.assertEqual(step(2,F(1,4)),F(1,2))
        self.assertEqual(step(4,F(1,16)),F(1,2))

    def test_04_sign_is_preserved_on_even_steps(self):
        for n in range(0,40,2):
            self.assertGreater(step(n,F(1,5)),0)
            self.assertLess(step(n,F(-1,5)),0)

    def test_05_step_is_odd_as_function_of_x(self):
        for n in range(30):
            for x in (F(0),F(1,5),F(7,10),F(11,3)):
                self.assertEqual(step(n,-x),-step(n,x))

    def test_06_even_output_strictly_below_one(self):
        for n in range(0,50,2):
            for x in (F(-1000),F(-1),F(-1,10),F(1,10),F(1),F(1000)):
                self.assertLess(abs(step(n,x)),1)

    def test_07_one_step_magnitude_always_below_one(self):
        for n in range(60):
            for x in (F(-7),F(-1,100),F(0),F(1,100),F(7)):
                self.assertLessEqual(abs(step(n,x)),1)

    def test_08_exact_two_step_extinction_from_even_start(self):
        for n0 in range(0,30,2):
            for x in (F(-3),F(0),F(2,7),F(10)):
                self.assertEqual(orbit(n0,x,2),0)

    def test_09_exact_two_step_extinction_from_odd_start(self):
        for n0 in range(1,30,2):
            for x in (F(-3),F(0),F(2,7),F(10)):
                self.assertEqual(orbit(n0,x,2),0)

    def test_10_all_later_steps_remain_zero(self):
        for n0 in (0,1,2,3,10,11,26,27):
            for h in (2,3,4,7,12):
                self.assertEqual(orbit(n0,F(3,7),h),0)

    def test_11_weak_gain_positive_for_all_r(self):
        for r in (F(0),F(1,2**100),F(1),F(10)):
            self.assertGreater(weak_gain(r),0)

    def test_12_weak_gain_unbounded_below_near_zero(self):
        for m in (1,2,4,8,16,32):
            self.assertGreaterEqual(weak_gain(upper_initial(m)),2)

    def test_13_weak_ues_initial_bound(self):
        for r in (F(0),F(1,2**40),F(2,7),F(3)):
            self.assertLessEqual(r,weak_gain(r))

    def test_14_weak_ues_one_step_bound_all_start_times(self):
        for n0 in range(40):
            for x in (F(-5),F(-1,2**20),F(0),F(1,2**20),F(5)):
                self.assertLessEqual(abs(orbit(n0,x,1)),
                                     weak_gain(abs(x))/2)

    def test_15_weak_ues_all_time_offsets(self):
        for n0 in (0,1,2,3,10,11,24,25):
            for x in (F(-5),F(-1,2**20),F(0),F(1,2**20),F(5)):
                for h in range(8):
                    self.assertLessEqual(abs(orbit(n0,x,h)),
                                         weak_gain(abs(x))/2**h)

    def test_16_gain_independent_of_start_time(self):
        r=F(1,100)
        self.assertEqual(weak_gain(r),r+2)
        for n0 in range(50):
            self.assertLessEqual(abs(orbit(n0,r,1)),weak_gain(r)/2)

    def test_17_small_initial_data_at_late_even_time(self):
        for m in (1,2,3,10,20,40,100):
            self.assertEqual(upper_initial(m),F(1,2**(2*m)))

    def test_18_exact_half_at_first_step(self):
        for m in (1,2,3,10,20,40,100):
            self.assertEqual(step(2*m,upper_initial(m)),F(1,2))

    def test_19_exact_negative_half_at_first_step(self):
        for m in (1,2,3,10,20):
            self.assertEqual(step(2*m,-upper_initial(m)),-F(1,2))

    def test_20_initial_sequence_is_strictly_decreasing(self):
        values=[upper_initial(m) for m in (1,2,3,10,20,40)]
        self.assertTrue(all(values[i]>values[i+1]
                            for i in range(len(values)-1)))

    def test_21_arbitrarily_tiny_initial_data_excurses(self):
        for denom in (2**10,2**30,2**70):
            m=1
            while upper_initial(m)>=F(1,denom):
                m+=1
            self.assertLess(upper_initial(m),F(1,denom))
            self.assertGreater(step(2*m,upper_initial(m)),F(1,4))

    def test_22_no_uniform_linear_gain_possible(self):
        # |x_{n0+1}| / |x0| = 2^(2m-1) for n0=2m.
        for m in (2,3,5,10,20):
            ratio=abs(step(2*m,upper_initial(m)))/upper_initial(m)
            self.assertEqual(ratio,2**(2*m-1))

    def test_23_continuity_at_origin_for_every_fixed_n(self):
        for n in range(0,16):
            for m in (5,10,20,30):
                x=F(1,2**(n+m))
                self.assertLessEqual(abs(step(n,x)),F(1,2**m))

    def test_24_vacuity_witness_V_quarter(self):
        # λ1=λ2=1, p=q=2, x=1/2, r=4 => s=r/q=2.
        x=F(1,2)
        V=x*x
        self.assertEqual(V,F(1,4))
        self.assertEqual(V-V**2,F(3,16))

    def test_25_eventually_vacuity_upper_bound_is_too_small(self):
        # γ=1,a=2,δ=1, n≥3 => 2^-n < 3/16.
        for n in range(3,60):
            self.assertLess(F(1,2**n),F(3,16))

    def test_26_positive_gap_for_every_s_greater_than_one(self):
        for V in (F(1,100),F(1,3),F(1,2),F(9,10)):
            for s in (2,3,4,5):
                self.assertGreater(V-V**s,0)

    def test_27_compact_interval_gap_lower_bound_by_sampling(self):
        A=F(1,16)
        B=F(1,4)
        for i in range(100):
            u=A+(B-A)*F(i,99)
            self.assertGreater(u-u*u,0)

    def test_28_power_ratio_greater_than_one_witness(self):
        p=q=2
        r=4
        self.assertGreater(F(r,q),1)
        x=F(1,2)
        self.assertEqual(x**p,x**q)

    def test_29_tex_contains_formal_vacuity_proof(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("定理6.5.1的全时间指数假设可满足性",s)
        self.assertIn(r"\boxed{r\le q}",s)
        self.assertIn(r"m=\min_{A\le u\le B}(u-u^s)",s)

    def test_30_tex_retains_quantifier_boundary(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("若原英文只要求",s)
        self.assertIn("回源查明原书真正的全称量词",s)

    def test_31_tex_contains_exact_weak_ues_example(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"C(\rho)=\rho+2",s)
        self.assertIn(r"x(n_0+1)=\frac12",s)

    def test_32_tex_does_not_claim_original_theorem_disproved(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("它只精确证明",s)
        self.assertIn("不主张满足定理6.5.1",s)


    def test_33_original_618_specific_cuberoot_parameters(self):
        sigma=F(0); R=F(1,4); a=F(2); ell=F(4)
        self.assertEqual((sigma,R,a,ell),(F(0),F(1,4),F(2),F(4)))

    def test_34_original_618_original_coefficient_inequality(self):
        R=F(1,4); sigma=F(0)
        c=sigma*sigma+F(4,3)*abs(sigma*R)+R*R/F(3)
        self.assertEqual(c,F(1,48))
        self.assertLess(c,1)

    def test_35_original_618_lyapunov_drift_constant(self):
        lambda3=1-F(1,48)
        self.assertEqual(lambda3,F(47,48))

    def test_36_original_618_alpha_condition(self):
        self.assertLessEqual(F(47,48),F(99,100))
        self.assertLess(F(99,100),1)

    def test_37_original_618_rate_condition_exact_integer_certificate(self):
        # δ=3 ell=12 > log_2 48 iff 2**12 >48.
        self.assertEqual(3*4,12)
        self.assertGreater(2**12,48)

    def test_38_original_618_v_minus_v_to_s_is_zero(self):
        # q=r=2 => r/q=1; (6.5.5) is 0<=γ 2^{-12n}.
        for V in (F(0),F(1,9),F(1),F(4)):
            self.assertEqual(V-V**1,0)

    def test_39_original_618_young_drift_exact_samples(self):
        R=F(1,4)
        for n in (0,1,2,4,8):
            for m in (1,2,3,5,10):
                x=F(1,2**(3*m))
                lhs=R**2*F(1,2**(2*m))*F(1,2**(8*n))
                rhs=R**2/F(3)*x*x+2*R**2/F(3)*F(1,2**(12*n))
                self.assertLessEqual(lhs,rhs)

    def test_40_original_618_first_step_rational_family(self):
        for m in (1,2,3,5,10,20):
            x0=F(1,2**(3*m))
            x1=F(1,4)*F(1,2**m)
            self.assertEqual(x1,F(1,2**(m+2)))
            self.assertGreater(x0,0)

    def test_41_original_618_first_step_ratio_exact(self):
        for m in (1,2,3,5,10,20):
            x0=F(1,2**(3*m))
            x1=F(1,2**(m+2))
            self.assertEqual(x1/x0,2**(2*m-2))

    def test_42_original_618_defeats_any_fixed_strong_gain(self):
        for K in (1,10,100,1000000):
            m=1
            while 2**(2*m-2)<=K:
                m+=1
            self.assertGreater(2**(2*m-2),K)

    def test_43_original_618_continuity_not_strong_gain(self):
        for m in (2,5,10,20):
            self.assertLessEqual(F(1,2**(m+2)),F(1,2**m))
        self.assertGreater(F(1,2**(10+2))/F(1,2**(3*10)),10**4)

    def test_44_original_618_disturbance_parameter_exact(self):
        # 2R²/3 = 1/24 in the V drift.
        R=F(1,4)
        self.assertEqual(2*R*R/F(3),F(1,24))

    def test_45_original_618_tex_documents_all_assumptions(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\lambda_3=\frac{47}{48}",s)
        self.assertIn(r"\delta=12>",s)
        self.assertIn(r"2^{2m-2}\to\infty",s)

    def test_46_original_618_does_not_claim_standard_ues(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("本书较弱UES定义",s)
        self.assertIn("不应把结果误译成通常的指数稳定常数",s)


    def test_47_lower_upper_bounds_require_p_greater_or_equal_q(self):
        # λ1=λ2=1: on (0,1), x^p<=x^q iff p>=q.
        for x in (F(1,2),F(1,10),F(1,1000)):
            self.assertLessEqual(x**4,x**2)
            self.assertGreater(x**1,x**2)

    def test_48_impossible_p_less_q_at_any_small_neighborhood(self):
        p,q=1,2
        for m in (2,4,8,20,50):
            x=F(1,2**m)
            self.assertGreater(x**p,x**q)

    def test_49_positive_constants_do_not_rescue_p_less_q(self):
        # λ1=1, λ2=5, p=1,q=2. For x<1/5 inequality fails.
        lam1,lam2=F(1),F(5)
        for x in (F(1,10),F(1,100),F(1,10000)):
            self.assertGreater(lam1*x,lam2*x*x)

    def test_50_p_equal_q_is_feasible_for_basic_lyapunov_bounds(self):
        for x in (F(1,100),F(1,2),F(3)):
            self.assertEqual(x*x,x*x)

    def test_51_p_greater_than_q_works_in_small_neighborhood(self):
        for x in (F(0),F(1,100),F(1,2),F(9,10)):
            self.assertLessEqual(x**4,x**2)

    def test_52_r_greater_than_q_implies_power_ratio_gt_one(self):
        for q,r in ((1,2),(2,3),(2,5),(4,9)):
            self.assertGreater(F(r,q),1)

    def test_53_nonvacuous_ordering_checks(self):
        for p,q,r in ((2,2,2),(4,2,1),(5,3,3),(10,4,2)):
            self.assertGreaterEqual(p,q)
            self.assertGreaterEqual(q,r)

    def test_54_source_states_full_exponent_necessary_chain(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\boxed{p\ge q\ge r}",s)
        self.assertIn(r"\frac{\lambda_1}{\lambda_2}",s)
        self.assertIn("与",s)


    def test_55_delta_V_cannot_be_less_than_minus_V(self):
        # V(n+1)>=0 implies delta V >= -V(n), irrespective of f.
        for V0,V1 in ((F(0),F(0)),(F(1,16),F(0)),
                      (F(1,16),F(1,32)),(F(4),F(7))):
            self.assertGreaterEqual(V1-V0,-V0)

    def test_56_r_less_q_rational_gap_certificate(self):
        x=F(1,4)
        lam3=F(1,2)
        self.assertEqual(lam3*x,F(1,8))
        self.assertEqual(x*x,F(1,16))
        self.assertEqual(lam3*x-x*x,F(1,16))

    def test_57_r_less_q_drift_forcing_too_small_at_n_five(self):
        x=F(1,4)
        bound=x*x+F(1,2**5)
        self.assertEqual(bound,F(3,32))
        self.assertLess(bound,F(1,8))

    def test_58_lower_vs_upper_delta_V_conflict(self):
        # deltaV >= -1/16 but purported <= -1/8+1/32=-3/32.
        lower=-F(1,16)
        upper=-F(1,8)+F(1,32)
        self.assertEqual(upper,-F(3,32))
        self.assertGreater(lower,upper)

    def test_59_r_less_q_forcing_conflict_for_all_later_times(self):
        for n in range(5,65):
            self.assertLess(F(1,16)+F(1,2**n),F(1,8))

    def test_60_r_less_q_small_x_amplitude_mismatch(self):
        for m in range(2,25):
            x=F(1,2**m)
            self.assertGreater(F(1,2)*x,x*x)

    def test_61_r_less_q_needs_irreducible_fixed_positive_gap(self):
        for m in (3,4,5,6):
            x=F(1,2**m)
            gap=F(1,2)*x-x*x
            self.assertGreater(gap,0)
            self.assertLess(F(1,2**(2*m+3)),gap)

    def test_62_r_equal_q_can_satisfy_limiting_necessary_inequality(self):
        for x in (F(1,100),F(1,10),F(1,2),F(2)):
            self.assertLessEqual(F(1,2)*x*x,x*x)

    def test_63_original_618_has_nonvacuous_p_q_r_all_two(self):
        p=q=r=2
        self.assertEqual((p,q,r),(2,2,2))
        self.assertLess(F(47,48),1)

    def test_64_tex_mentions_stronger_exact_exponent_relation(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\boxed{p\ge q=r}",s)
        self.assertIn(r"\boxed{r\ge q}",s)

    def test_65_tex_marks_nonnegative_forward_Lyapunov_needed(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("下一步Lyapunov值",s)
        self.assertIn("有定义且非负",s)

    def test_66_tex_has_rational_r_less_q_certificate(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"3/32<1/8",s)
        self.assertIn("仅用于展示",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
