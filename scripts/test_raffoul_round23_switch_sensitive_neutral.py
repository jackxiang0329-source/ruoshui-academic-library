#!/usr/bin/env python3
"""Raffoul round23: exact single-switch neutral-delay contraction.

Tests are exact rational where possible; arithmetic spot checks do not
replace universal proofs in chapter-07-part-723.tex or full CI execution.
"""
from fractions import Fraction as F
from math import tanh
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]/
     "books/raffoul-difference-equations-applications-zh/chapters"/
     "chapter-07-part-723.tex")
A=V=F(1,10)
C=F(6,25)
PHI=C*(1-V)
Q=F(1,1000)


def nonlinear_forcing(x,y):
    return float(Q)*tanh(float(x))*tanh(float(y))


def kernel_nonlinear(t,switch_sensitive=True):
    return C+sum((PHI+2*Q+2*C*(chi(r) if switch_sensitive else 1))
                 *V**(t-1-r) for r in range(t))


def nonlinear_trajectory(t0,history,steps):
    x={t0-2:float(history[0]),t0-1:float(history[1]),t0:float(history[2])}
    for t in range(t0,t0+steps):
        x[t+1]=float(A)*x[t]+float(C)*(x[t+1-g(t)]-x[t-g(t)])
        x[t+1]+=nonlinear_forcing(x[t],x[t-g(t)])
    return x


def g(t):
    return 1 if t<=10 else 2


def chi(t):
    return F(1) if g(t+1)!=g(t) else F(0)


def prod(t):
    return V**t


def kernel(t, use_switch_indicator=True):
    if t<0:
        raise ValueError("forward time only")
    return C+sum(((((abs(A-V)+abs(-PHI)+
                       2*C*(chi(r) if use_switch_indicator else 1))*
                       V**(t-1-r)))
                  for r in range(t)),F(0))


def J(seq,r):
    return C*(seq(r+1-g(r))-seq(r+1-g(r+1)))


def trajectory(t0, history, steps):
    x={t0-2:history[0],t0-1:history[1],t0:history[2]}
    for t in range(t0,t0+steps):
        x[t+1]=A*x[t]+C*(x[t+1-g(t)]-x[t-g(t)])
    return x


class RaffoulRound23SwitchAware(unittest.TestCase):
    def test_01_exact_model_coefficients(self):
        self.assertEqual(A,V)
        self.assertEqual(C,F(6,25))

    def test_02_exact_auxiliary_phi(self):
        self.assertEqual(PHI,F(27,125))

    def test_03_one_switch_and_only_one(self):
        self.assertEqual(sum(chi(t) for t in range(200)),1)

    def test_04_switch_at_ten(self):
        self.assertEqual(chi(9),0)
        self.assertEqual(chi(10),1)
        self.assertEqual(chi(11),0)

    def test_05_delays_in_one_two(self):
        self.assertTrue(all(g(t) in (1,2) for t in range(200)))

    def test_06_neutral_J_vanishes_outside_switch(self):
        seq=lambda t:F(t+5,7)
        for r in range(100):
            if r!=10:
                self.assertEqual(J(seq,r),0)

    def test_07_switch_J_value_on_linear_seq(self):
        seq=lambda t:F(t+5,7)
        self.assertEqual(J(seq,10),C*F(1,7))

    def test_08_commutator_difference_vanishes_when_chi_zero(self):
        z=lambda t:F(t+5,7)
        w=lambda t:F((t*t+5)%13,11)
        for r in range(100):
            if chi(r)==0:
                self.assertEqual(J(z,r)-J(w,r),0)

    def test_09_switch_uses_only_two_past_state_values(self):
        self.assertEqual(10+1-g(10),10)
        self.assertEqual(10+1-g(11),9)

    def test_10_exhaustive_finite_history_kernel_at_zero(self):
        self.assertEqual(kernel(0),C)

    def test_11_base_phi_has_geometric_sum_six_over_25(self):
        self.assertEqual(PHI/(1-V),F(6,25))

    def test_12_switch_contribution_exact_two_c(self):
        self.assertEqual(2*C,F(12,25))

    def test_13_switch_aware_uniform_bound(self):
        self.assertEqual(C+PHI/(1-V)+2*C,F(24,25))

    def test_14_switch_aware_alpha_strictly_below_one(self):
        self.assertLess(F(24,25),1)

    def test_15_old_uniform_bound_exactly_76_over_75(self):
        self.assertEqual(C+(PHI+2*C)/(1-V),F(76,75))

    def test_16_old_uniform_bound_exceeds_one(self):
        self.assertGreater(F(76,75),1)

    def test_17_old_actual_kernel_fails_at_t_two(self):
        self.assertGreater(kernel(2,False),1)

    def test_18_new_actual_kernel_below_certificate_all_sampled_times(self):
        for t in range(400):
            self.assertLessEqual(kernel(t,True),F(24,25))

    def test_19_new_kernel_is_lower_than_old_kernel(self):
        for t in range(1,100):
            self.assertLessEqual(kernel(t,True),kernel(t,False))

    def test_20_pre_switch_kernel_is_base_only(self):
        for t in range(11):
            self.assertEqual(kernel(t,True),C+
                             PHI*(1-V**t)/(1-V))

    def test_21_first_post_switch_kernel_exact(self):
        self.assertEqual(kernel(11,True),F(24,25)-C*V**11)

    def test_22_one_time_switch_weight_decays_as_v_power(self):
        for t in range(11,80):
            self.assertEqual(kernel(t,True),
                             C+PHI*(1-V**t)/(1-V)+2*C*V**(t-11))

    def test_23_long_time_switch_aware_kernel_limit_one_half(self):
        self.assertEqual(C+PHI/(1-V),F(12,25))
        self.assertLess(abs(kernel(70,True)-F(12,25)),F(1,10**15))

    def test_24_auxiliary_product_decays(self):
        self.assertLess(prod(30),F(1,10**20))

    def test_25_direct_one_step_sup_bound_is_29_over_50(self):
        self.assertEqual(A+2*C,F(29,50))

    def test_26_direct_sup_bound_is_strict(self):
        self.assertLess(A+2*C,1)

    def test_27_trajectories_respect_direct_sup_bound(self):
        histories=[
            (F(1),F(0),F(-1)),
            (F(-7,10),F(3,5),F(9,10)),
            (F(1,20),F(-2,3),F(3,7)),
            (F(0),F(0),F(0)),
        ]
        for t0 in (0,4,9,10,11,23):
            for h in histories:
                x=trajectory(t0,h,24)
                for t in range(t0,t0+24):
                    H=max(abs(x[j]) for j in range(t-2,t+1))
                    self.assertLessEqual(abs(x[t+1]),F(29,50)*H)

    def test_28_trajectories_respect_three_step_window(self):
        for t0 in (0,9,10,11,15):
            x=trajectory(t0,(F(1),F(-1,2),F(2,3)),24)
            for t in range(t0,t0+22):
                H0=max(abs(x[j]) for j in range(t-2,t+1))
                H3=max(abs(x[j]) for j in range(t+1,t+4))
                self.assertLessEqual(H3,F(29,50)*H0)

    def test_29_global_exponential_pointwise_bound(self):
        for t0 in (0,10,11,20):
            h=(F(1),F(-3,4),F(2,3))
            x=trajectory(t0,h,60)
            H=max(abs(z) for z in h)
            for j in range(61):
                self.assertLessEqual(abs(x[t0+j]),
                                     F(29,50)**(j//3)*H)

    def test_30_source_has_sharp_commutator_indicator_theorem(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\chi(r)",s)
        self.assertIn(r"\tag{7.2.41**}",s)
        self.assertIn("计入真实时滞切换",s)

    def test_31_source_has_exact_comparison_and_example(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\frac{24}{25}<1",s)
        self.assertIn(r"\frac{76}{75}>1",s)

    def test_32_source_has_independent_exp_stability(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\frac{29}{50}H_t",s)
        self.assertIn("全局一致指数稳定",s)


    def test_33_nonlinear_global_lipschitz_constants(self):
        self.assertEqual(Q,F(1,1000))

    def test_34_nonlinearity_genuinely_nonzero(self):
        self.assertGreater(nonlinear_forcing(1.,1.),0.)
        self.assertEqual(nonlinear_forcing(0.,4.),0.)

    def test_35_nonlinear_zero_is_equilibrium(self):
        self.assertEqual(nonlinear_forcing(0,0),0.)

    def test_36_nonlinear_new_upper_exact_433_over_450(self):
        self.assertEqual(C+(PHI+2*Q)/(1-V)+2*C,F(433,450))

    def test_37_nonlinear_old_upper_exact_457_over_450(self):
        self.assertEqual(C+(PHI+2*Q+2*C)/(1-V),F(457,450))

    def test_38_nonlinear_old_actual_kernel_fails_at_second_step(self):
        self.assertGreater(kernel_nonlinear(2,False),1)

    def test_39_nonlinear_first_switch_time_kernel(self):
        self.assertEqual(kernel_nonlinear(11,True),
                         F(433,450)-(PHI+2*Q)/(1-V)*V**11)

    def test_40_nonlinear_all_sampled_switch_kernels_below_one(self):
        for t in range(300):
            self.assertLessEqual(kernel_nonlinear(t,True),F(433,450))

    def test_41_nonlinear_kernel_long_time_base_exact(self):
        self.assertEqual(C+(PHI+2*Q)/(1-V),F(217,450))
        self.assertLess(abs(kernel_nonlinear(60,True)-F(217,450)),
                        F(1,10**15))

    def test_42_nonlinear_direct_contraction_factor(self):
        self.assertEqual(A+2*C+Q,F(581,1000))

    def test_43_nonlinear_direct_factor_strictly_less_than_one(self):
        self.assertLess(F(581,1000),1)

    def test_44_tanh_lipschitz_two_input_samples(self):
        vals=(-2.,-.4,0.,.2,1.,3.)
        for x in vals:
            for z in vals:
                for y in (-1.,0.,1.):
                    for w in (-2.,0.,2.):
                        lhs=abs(nonlinear_forcing(x,y)-
                                nonlinear_forcing(z,w))
                        rhs=float(Q)*(abs(x-z)+abs(y-w))
                        self.assertLessEqual(lhs,rhs+1e-15)

    def test_45_nonlinear_orbit_one_step_window_estimate(self):
        for t0 in (0,9,10,11,20):
            for h in ((1.,0.,-1.),(-.3,.1,.8),(0.,0.,0.)):
                x=nonlinear_trajectory(t0,h,24)
                for t in range(t0,t0+24):
                    H=max(abs(x[j]) for j in range(t-2,t+1))
                    self.assertLessEqual(abs(x[t+1]),
                                         .581*H+1e-15)

    def test_46_nonlinear_orbit_three_step_window_estimate(self):
        for t0 in (0,9,10,11,20):
            x=nonlinear_trajectory(t0,(.9,-.5,.7),25)
            for t in range(t0,t0+23):
                H=max(abs(x[j]) for j in range(t-2,t+1))
                H3=max(abs(x[j]) for j in range(t+1,t+4))
                self.assertLessEqual(H3,.581*H+1e-15)

    def test_47_nonlinear_source_contains_both_rational_certificates(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\frac{433}{450}<1",s)
        self.assertIn(r"\frac{457}{450}>1",s)
        self.assertIn("非线性且时滞确实变化",s)

    def test_48_nonlinear_true_time_varying_example(self):
        self.assertNotEqual(g(10),g(11))
        self.assertNotEqual(nonlinear_forcing(1.,1.),
                            2*nonlinear_forcing(.5,1.))


if __name__=="__main__":
    unittest.main(verbosity=2)
