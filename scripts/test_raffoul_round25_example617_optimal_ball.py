#!/usr/bin/env python3
"""Raffoul §6.5 Example 6.17: maximal forward-invariant Euclidean ball.

Symbolic identities and short-horizon proofs use exact Fraction arithmetic;
long-horizon trajectory smoke tests use float with explicit tolerance
because quadratic recurrences make exact fractions exponentially expensive.
Source TeX claims are independent Q2 mathematical strengthenings;
no English PDF pagination/Q1 fidelity is asserted by this test.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT/"books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-65a.tex"
A = F(3, 4)
TWO_STEP = F(3, 4)

def energy(x, y):
    return x*x+y*y

def step(x, y):
    return (-x/F(2)+y*y, -y/F(2)-x*y)

def orbit(x, y, steps):
    coords=[(x,y)]
    for i in range(steps):
        coords.append(step(*coords[-1]))
    return coords

def sos(x):
    return ((2*x-1)**2)*(4*(x+1)**2+1)/16

def envelope_gap(x):
    return F(1,2)-(F(3,4)-x*x)*(x+F(1,2))**2

def grid():
    xs=[F(i,8) for i in range(-8,9)]
    return [(x,y) for x in xs for y in xs if energy(x,y)<=A]

class RaffoulRound25OptimalBall(unittest.TestCase):
    def test_01_exact_zero_is_equilibrium(self):
        self.assertEqual(step(F(0),F(0)),(0,0))

    def test_02_first_component_is_quadratic_in_y(self):
        self.assertEqual(step(F(1,2),F(1,4))[0],-F(3,16))

    def test_03_second_component_factorization(self):
        for x,y in grid():
            self.assertEqual(step(x,y)[1],-y*(F(1,2)+x))

    def test_04_energy_identity_exact_on_grid(self):
        for x,y in grid():
            xp,yp=step(x,y)
            self.assertEqual(energy(xp,yp),(F(1,4)+y*y)*energy(x,y))

    def test_05_energy_identity_outside_ball_too(self):
        for x in (F(-2),F(-1),F(1,10),F(3)):
            for y in (F(-2),F(-1,5),F(0),F(4)):
                xp,yp=step(x,y)
                self.assertEqual(energy(xp,yp),(F(1,4)+y*y)*energy(x,y))

    def test_06_squared_radius_three_quarters(self):
        self.assertEqual(A,F(3,4))

    def test_07_all_grid_points_in_closed_ball(self):
        self.assertTrue(all(energy(x,y)<=A for x,y in grid()))

    def test_08_grid_includes_interior_points(self):
        self.assertIn((F(1,2),F(1,2)),grid())

    def test_09_invariance_energy_one_step(self):
        for x,y in grid():
            xp,yp=step(x,y)
            self.assertLessEqual(energy(xp,yp),energy(x,y))

    def test_10_invariance_radius_one_step(self):
        for x,y in grid():
            xp,yp=step(x,y)
            self.assertLessEqual(energy(xp,yp),A)

    def test_11_invariance_sixty_steps_float_smoke(self):
        # Do not iterate exact Fraction 60 times: quadratic recurrence
        # squares denominator sizes and would make CI prohibitively slow.
        for x,y in grid()[::7]:
            for u,v in orbit(float(x),float(y),60):
                self.assertLessEqual(energy(u,v),float(A)+1e-12)

    def test_12_sos_identity_exact_on_grid(self):
        for x,_ in grid():
            self.assertEqual(envelope_gap(x),sos(x))

    def test_13_sos_identity_exact_on_broader_range(self):
        for x in (F(-3),F(-1),F(-1,2),F(0),F(1,2),F(3,4),F(2)):
            self.assertEqual(envelope_gap(x),sos(x))

    def test_14_sos_nonnegative_all_rational_x(self):
        for x in (F(-4),F(-1),F(-3,5),F(0),F(1,2),F(5,8),F(7)):
            self.assertGreaterEqual(sos(x),0)

    def test_15_sos_second_factor_strictly_positive(self):
        for x in (F(-5),F(-1),F(-1,2),F(0),F(1,2),F(7)):
            self.assertGreater(4*(x+1)**2+1,0)

    def test_16_sos_zero_attained_at_x_one_half(self):
        self.assertEqual(sos(F(1,2)),0)

    def test_17_y_next_square_le_one_half_on_grid(self):
        for x,y in grid():
            self.assertLessEqual(step(x,y)[1]**2,F(1,2))

    def test_18_y_next_square_le_envelope(self):
        for x,y in grid():
            upper=(A-x*x)*(x+F(1,2))**2
            self.assertLessEqual(step(x,y)[1]**2,upper)

    def test_19_exact_envelope_at_x_one_half(self):
        self.assertEqual((A-F(1,4))*(F(1))**2,F(1,2))

    def test_20_next_energy_ratio_max_three_quarters(self):
        for x,y in grid():
            x1,y1=step(x,y)
            self.assertLessEqual(energy(*step(x1,y1)),
                                 F(3,4)*energy(x1,y1))

    def test_21_two_step_energy_bound_all_grid(self):
        for x,y in grid():
            x2,y2=orbit(x,y,2)[-1]
            self.assertLessEqual(energy(x2,y2),TWO_STEP*energy(x,y))

    def test_22_three_step_energy_bound_all_grid(self):
        for x,y in grid():
            x3,y3=orbit(x,y,3)[-1]
            self.assertLessEqual(energy(x3,y3),TWO_STEP*energy(x,y))

    def test_23_four_step_energy_bound_all_grid(self):
        for x,y in grid():
            x4,y4=orbit(x,y,4)[-1]
            self.assertLessEqual(energy(x4,y4),TWO_STEP**2*energy(x,y))

    def test_24_long_time_float_energy_floor_h_over_two(self):
        # Exact algebraic result proved in TeX; numerical regression only.
        for x,y in grid()[::11]:
            e0=float(energy(x,y))
            for h,(u,v) in enumerate(orbit(float(x),float(y),60)):
                self.assertLessEqual(energy(u,v),
                                     float(TWO_STEP)**(h//2)*e0+1e-12)

    def test_25_normalized_two_step_ratio_sample(self):
        for x,y in grid()[::13]:
            if energy(x,y)==0:
                continue
            x2,y2=orbit(x,y,2)[-1]
            self.assertLessEqual(energy(x2,y2)/energy(x,y),TWO_STEP)

    def test_26_boundary_x_zero_y_squared_three_quarters_preserves_energy_once(self):
        # Symbolic boundary values; no irrational floating coordinates needed.
        y0_sq=F(3,4)
        self.assertEqual((F(1,4)+y0_sq)*y0_sq,y0_sq)

    def test_27_same_boundary_gives_exact_y_one_squared(self):
        y0_sq=F(3,4)
        self.assertEqual(y0_sq*F(1,2)**2,F(3,16))

    def test_28_same_boundary_two_step_energy_exact(self):
        V0=F(3,4)
        V1=V0
        V2=(F(1,4)+F(3,16))*V1
        self.assertEqual(V2,F(21,64))
        self.assertLess(V2,TWO_STEP*V0)

    def test_29_any_sample_radius_beyond_sqrt3_over_two_is_not_invariant(self):
        for R in (F(7,8),F(1),F(5,4),F(2)):
            self.assertGreater(R*R,A)
            x1,y1=step(F(0),R)
            self.assertGreater(energy(x1,y1),R*R)

    def test_30_exact_exit_amplitude_on_larger_ball(self):
        for R in (F(7,8),F(1),F(5,4),F(2)):
            self.assertEqual(energy(*step(F(0),R)),
                             R*R*(F(1,4)+R*R))

    def test_31_old_half_energy_threshold_inside_new_ball(self):
        self.assertLess(F(1,2),A)

    def test_32_old_factor_three_quarters_on_old_smaller_ball(self):
        for x,y in grid():
            if energy(x,y)<F(1,2):
                self.assertLessEqual(F(1,4)+y*y,F(3,4))

    def test_33_new_closed_boundary_no_one_step_strict_factor(self):
        self.assertEqual(F(1,4)+F(3,4),1)
        self.assertLess(TWO_STEP,1)

    def test_34_explicit_uniform_exponential_constants_are_valid(self):
        # V_h <= (3/4)^floor(h/2)*V_0; one may take
        # K=(4/3)^(1/4), rho=(3/4)^(1/4) in the norm estimate.
        for h in range(0,60):
            lhs=float(TWO_STEP)**(h//2/2)
            rhs=float(F(4,3))**.25*float(TWO_STEP)**(h/4)
            self.assertLessEqual(lhs,rhs+1e-15)

    def test_35_source_has_maximal_closed_ball_theorem(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("最大的原点中心前向不变欧氏球",s)
        self.assertIn(r"R_*=\sqrt3/2",s)
        self.assertIn(r"B_*=\{(x,y):x^2+y^2\le\tfrac34\}",s)

    def test_36_source_has_sos_two_step_certificate(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\bigl(4(x_n+1)^2+1\bigr)",s)
        self.assertIn(r"V_{n+2}",s)
        self.assertIn("精确极大性",s)

    def test_37_source_has_true_strong_ues_bound(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"\left(\frac43\right)^{1/4}",s)
        self.assertIn("统一线性增益",s)

    def test_38_source_marks_independent_math_and_non_source_erratum(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("译校独立强化",s)
        self.assertIn("不归为原书印误",s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
