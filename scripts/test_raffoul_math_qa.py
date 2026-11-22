#!/usr/bin/env python3
"""Exact arithmetic spot checks for Raffoul 2025 Chinese translation.

Source pages: PDF physical pp409, 419-422, 444-445, 480-486, 491-493,
495-497. Necessary QA regressions, NOT proof of whole-book correctness.
No third-party packages required. Tested: 16/16 passed on 2026-11-22.
"""
from fractions import Fraction as Q
from math import isclose, sqrt
import unittest


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def mat_sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


I = [[Q(1), Q(0)], [Q(0), Q(1)]]
NEG_I = [[Q(-1), Q(0)], [Q(0), Q(-1)]]


class SourceGroundedMathQA(unittest.TestCase):
    def test_6_30_exact_lyapunov_matrix(self):
        a = [[Q(1), Q(-5)], [Q(1, 4), Q(-1)]]
        b = [[Q(11, 5), Q(-28, 5)],
             [Q(-28, 5), Q(144, 5)]]
        self.assertEqual(mat_sub(matmul(matmul(transpose(a), b), a), b), NEG_I)
        self.assertGreater(b[0][0], 0)
        self.assertEqual(det2(b), Q(32))

    def test_6_31_exact_lyapunov_matrix(self):
        a = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 3)]]
        b = [[Q(92, 21), Q(60, 21)],
             [Q(60, 21), Q(72, 21)]]
        self.assertEqual(mat_sub(matmul(matmul(transpose(a), b), a), b), NEG_I)
        self.assertGreater(b[0][0], 0)
        self.assertEqual(det2(b), Q(48, 7))

    def test_6_32_positive_growth_quadratic_form(self):
        a = [[Q(2), Q(1)], [Q(0), Q(-2)]]
        growth = mat_sub(matmul(transpose(a), a), I)
        self.assertEqual(growth, [[Q(3), Q(2)], [Q(2), Q(4)]])
        self.assertEqual(det2(growth), Q(8))

    def test_6_1_wrong_fixed_point_removed_and_correct_ones(self):
        def f(x, y):
            return y * (1 - y * y), x * (1 - y * y)
        self.assertEqual(f(Q(0), Q(1)), (Q(0), Q(0)))
        for s in (sqrt(2), -sqrt(2)):
            u, v = f(s, -s)
            self.assertTrue(isclose(u, s, abs_tol=1e-12))
            self.assertTrue(isclose(v, -s, abs_tol=1e-12))
        self.assertEqual(f(Q(1, 2), Q(0)), (Q(0), Q(1, 2)))
        self.assertEqual(f(Q(0), Q(1, 2)), (Q(3, 8), Q(0)))
        self.assertLess(Q(3, 8) ** 2, Q(1, 2) ** 2)

    def test_6_11_original_example_abs_value_not_lyapunov(self):
        x, y = Q(0), Q(1)
        x1, y1 = y, -Q(1, 2) * x - y
        self.assertEqual(abs(x1) + abs(y1) - abs(x) - abs(y), Q(1))

    def test_6_14_unit_circle_period_three_no_as(self):
        a = [[Q(0), Q(1)], [Q(-1), Q(-1)]]
        self.assertEqual(matmul(matmul(a, a), a), I)

    def test_6_11_exercise_instability_determinant_two(self):
        jac = [[Q(-1), Q(1)], [Q(-1), Q(-1)]]
        self.assertEqual(det2(jac), Q(2))

    def test_7_2_19_original_extra_linear_term(self):
        a, v, x = Q(1, 4), Q(1, 2), Q(1)
        actual = -a * x ** 3
        originally_printed = v * x + (v * x - a * x ** 3)
        corrected = v * x + (-v * x - a * x ** 3)
        self.assertNotEqual(originally_printed, actual)
        self.assertEqual(corrected, actual)

    def test_7_2_26_original_operator_solves_wrong_equation(self):
        a, x = Q(1, 4), Q(1, 3)
        h = x - x ** 3
        original_step = a * x + a * h
        corrected_step = -a * x + a * h
        self.assertNotEqual(original_step, -a * x ** 3)
        self.assertEqual(corrected_step, -a * x ** 3)

    def test_7_2_4_missing_self_map_condition(self):
        alpha, u = Q(1, 2), Q(0)
        h = lambda t: t + 2 * alpha  # H.1-H.3, h'=1
        image = u - h(u)
        self.assertGreater(abs(image), alpha)

    def test_7_2_lemma_fixed_initial_not_preserved(self):
        phi0 = Q(1, 3)
        self.assertNotEqual(phi0 - phi0 ** 3, phi0)

    def test_7_2_38_printed_contraction_bound_exceeds_one(self):
        a0, a1 = Q(0), Q(2)
        v0, v1 = Q(1, 2), Q(-1, 2)
        bound = ((abs(a0) + abs(v0)) * abs(v1) +
                 abs(a1) + abs(v1)) / abs(1 - v0 * v1)
        self.assertEqual(bound, Q(11, 5))
        self.assertGreater(bound, 1)

    def test_7_2_40_variable_delay_missing_jump(self):
        # a=b=0, c=1, v=1/2; g(0)=1, g(1)=2,
        # x(-2)=x(-1)=0, x(0)=1, original recurrence x(1)=1.
        x_m1, x0, v = Q(0), Q(1), Q(1, 2)
        actual = x0 - x_m1
        source = ((x0 - x_m1) * v + x_m1
                  + (-v) * x0 + (-1 + v) * x_m1)
        jump = x0 - x_m1
        self.assertEqual(source, Q(0))
        self.assertEqual(actual, Q(1))
        self.assertEqual(source + jump, actual)

    def test_5_42_floquet_monodromy(self):
        a0 = [[Q(0), Q(3, 2)], [Q(1, 2), Q(0)]]
        a1 = [[Q(0), Q(1, 2)], [Q(3, 2), Q(0)]]
        self.assertEqual(matmul(a1, a0),
                         [[Q(1, 4), Q(0)], [Q(0), Q(9, 4)]])

    def test_5_46_floquet_critical_system(self):
        a0 = [[Q(1), Q(2)], [Q(0), Q(-1)]]
        a1 = [[Q(1), Q(0)], [Q(0), Q(-1)]]
        self.assertEqual(matmul(a1, a0),
                         [[Q(1), Q(2)], [Q(0), Q(1)]])

    def test_6_24_nonuniform_shrink_factors_have_nonzero_product(self):
        prod = Q(1)
        for n in range(60):
            prod *= 1 - Q(1, (n + 2) ** 2)
        self.assertEqual(prod, Q(62, 122))
        self.assertGreater(prod, Q(1, 2))


if __name__ == '__main__':
    unittest.main(verbosity=2)
