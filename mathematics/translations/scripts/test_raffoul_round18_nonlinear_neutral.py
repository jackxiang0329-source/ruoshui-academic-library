#!/usr/bin/env python3
"""Round18 verified nonlinear neutral recurrence, alternating bounded delays.

Independent mathematical checks use analytic tanh inequalities, rational
kernel constants, and finite numerical trajectories. Does not claim Q1
source-page matching or a successful full LaTeX compilation.
"""
from fractions import Fraction as F
from math import tanh, isfinite
from pathlib import Path
import unittest

TEX=(Path(__file__).resolve().parents[1]
     / "books/raffoul-difference-equations-applications-zh/chapters"
     / "chapter-07-part-723.tex")
A,C,V=F(1,10),F(1,20),F(1,4)
L=E=F(1,100)
PHI=C-C*V
WEIGHT=abs(A-V)+L+abs(PHI)+E+2*abs(C)
ONE_STEP=F(21,100)


def delay(t):
    return 1 if t%2==0 else 2


def nonlinear(x,y):
    return .01*tanh(x)*tanh(y)


def recurrence(initial, n0, steps=48):
    x={n0-2:float(initial[0]), n0-1:float(initial[1]), n0:float(initial[2])}
    for t in range(n0,n0+steps):
        g=delay(t)
        x[t+1]=float(A)*x[t]+float(C)*(x[t+1-g]-x[t-g])+nonlinear(x[t],x[t-g])
    return x


def hwindow(x,t):
    return max(abs(x[j]) for j in (t-2,t-1,t))


class RaffoulRound18NonlinearNeutral(unittest.TestCase):
    def test_01_exact_linear_coefficients(self):
        self.assertEqual((A,C,V),(F(1,10),F(1,20),F(1,4)))

    def test_02_exact_phi(self):
        self.assertEqual(PHI,F(3,80))

    def test_03_kernel_weight_exact(self):
        self.assertEqual(WEIGHT,F(123,400))

    def test_04_geometric_kernel_total_exact(self):
        self.assertEqual(C+WEIGHT*F(4,3),F(23,50))

    def test_05_theorem_alpha_one_half_is_valid(self):
        self.assertLess(F(23,50),F(1,2))

    def test_06_direct_one_step_contraction_exact(self):
        self.assertEqual(abs(A)+2*abs(C)+L,ONE_STEP)

    def test_07_tanh_zero_normalization(self):
        self.assertEqual(nonlinear(0,0),0)

    def test_08_tanh_is_bounded(self):
        for x in (-200,-4,-1,-.001,0,.02,1,10,100):
            self.assertLessEqual(abs(tanh(x)),1)

    def test_09_tanh_is_one_lipschitz_samples(self):
        vals=(-4,-.5,0,.04,.5,1.5,8)
        for x in vals:
            for y in vals:
                self.assertLessEqual(abs(tanh(x)-tanh(y)),abs(x-y)+1e-14)

    def test_10_nonlinearity_global_lipschitz_samples(self):
        pairs=[(-3,2),(.1,.8),(1,1),(0,-2),(2.3,-1.1)]
        for x,y in pairs:
            for z,w in pairs:
                self.assertLessEqual(abs(nonlinear(x,y)-nonlinear(z,w)),
                                     .01*(abs(x-z)+abs(y-w))+1e-14)

    def test_11_nonlinearity_absolute_bound_by_first_state(self):
        for x in (-5,-1,-.1,0,.3,1,2,6):
            for y in (-7,-.9,0,.7,1,8):
                self.assertLessEqual(abs(nonlinear(x,y)),.01*abs(x)+1e-14)

    def test_12_delay_is_genuinely_alternating(self):
        for t in range(40):
            self.assertEqual(delay(t),1 if t%2==0 else 2)
            self.assertNotEqual(delay(t),delay(t+1))

    def test_13_initial_phase_even_and_odd(self):
        for t0 in (0,1,2,7):
            x=recurrence((0,1,1),t0,6)
            self.assertTrue(all(isfinite(y) for y in x.values()))

    def test_14_zero_initial_history_exact_solution(self):
        for t0 in (0,1,4):
            x=recurrence((0,0,0),t0,25)
            self.assertTrue(all(y==0 for y in x.values()))

    def test_15_one_step_window_estimate(self):
        for t0 in (0,1,2,9):
            for init in ((0,0,1),(2,-3,4),(.7,-.8,.3),(-1,-.5,.9)):
                x=recurrence(init,t0,48)
                for t in range(t0,t0+48):
                    self.assertLessEqual(abs(x[t+1]),float(ONE_STEP)*hwindow(x,t)+1e-13)

    def test_16_three_step_window_estimate(self):
        for t0 in (0,1,2,9):
            for init in ((0,0,1),(2,-3,4),(.7,-.8,.3),(-1,-.5,.9)):
                x=recurrence(init,t0,48)
                for t in range(t0,t0+46):
                    self.assertLessEqual(hwindow(x,t+3),
                                         float(ONE_STEP)*hwindow(x,t)+1e-13)

    def test_17_global_exponential_estimate(self):
        for t0 in (0,1,2,9):
            for init in ((0,0,1),(2,-3,4),(.7,-.8,.3),(-1,-.5,.9)):
                x=recurrence(init,t0,48)
                H0=max(abs(float(y)) for y in init)
                for k in range(49):
                    self.assertLessEqual(abs(x[t0+k]),
                                         float(ONE_STEP)**(k//3)*H0+1e-13)

    def test_18_actual_nonzero_nonlinearity(self):
        x=recurrence((0,1,1),0,3)
        self.assertAlmostEqual(x[1],.1+.01*tanh(1)**2,places=12)
        self.assertNotAlmostEqual(x[1],.1,places=6)

    def test_19_formal_tex_contains_corrected_nonlinear_theorem(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\tag{7.2.48*}",s)
        self.assertIn(r"2|c(r)|",s)
        self.assertIn("独立数学补证",s)

    def test_20_formal_tex_and_example_have_correct_bound(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\frac{23}{50}",s)
        self.assertIn(r"H_{t+3}\le\frac{21}{100}H_t",s)
        self.assertEqual(s.count("{"),s.count("}"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
