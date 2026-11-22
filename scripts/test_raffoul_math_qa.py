#!/usr/bin/env python3
"""Exact arithmetic spot checks for Raffoul 2025 Chinese translation.

Source pages: PDF physical pp409, 419-422, 444-445, 480-486, 491-493,
495-497. Necessary QA regressions, NOT proof of whole-book correctness.
No third-party packages required. Historical: 16/16 tested on 2026-11-22. Newer Chapter 1-2 tests require execution in a checked-out runtime.
"""
from fractions import Fraction as Q
from math import acos, comb, cos, factorial, isclose, sqrt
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



class ChapterOneTwoRegressionQA(unittest.TestCase):
    """Source-grounded Ch1 1.16-1.35 and Ch2 2.9-2.20 identities."""

    @staticmethod
    def falling(n, r):
        result = 1
        for j in range(r):
            result *= n - j
        return result

    def test_1_16_forward_rational_difference(self):
        for n in range(-8, 13):
            if n in (1, 2, 3):
                continue
            f = lambda t: Q(t + 1, t * t - 5 * t + 6)
            self.assertEqual(f(n + 1) - f(n),
                             -Q(n + 5, (n - 1) * (n - 2) * (n - 3)))

    def test_1_17_1_25_1_34_second_falling_differences(self):
        for n in range(-4, 18):
            for r in (4, 5):
                d2 = (self.falling(n + 2, r)
                      - 2 * self.falling(n + 1, r)
                      + self.falling(n, r))
                self.assertEqual(d2, r * (r - 1) * self.falling(n, r - 2))

    def test_1_21_binomial_hockey_stick(self):
        for m in range(10):
            for n in range(11):
                self.assertEqual(sum(comb(m + k, k) for k in range(n + 1)),
                                 comb(m + n + 1, n))

    def test_1_27_falling_factorial_sum(self):
        for n in range(22):
            self.assertEqual(sum(self.falling(k, 3) for k in range(1, n + 1)),
                             self.falling(n + 1, 4) // 4)

    def test_1_28_abel_summation(self):
        x = lambda k: k * k + 1
        y = lambda k: (-1) ** k * (k + 2)
        for n in range(1, 15):
            lhs = sum(x(k) * y(k) for k in range(1, n + 1))
            rhs = (x(n + 1) * sum(y(k) for k in range(1, n + 1))
                   - sum((x(k + 1) - x(k)) *
                         sum(y(i) for i in range(1, k + 1))
                         for k in range(1, n + 1)))
            self.assertEqual(lhs, rhs)

    def test_1_29_weighted_geometric_sum(self):
        for a in (Q(0), Q(1, 2), Q(-2), Q(3)):
            for n in range(1, 14):
                lhs = sum((2 * k + 1) * a ** k for k in range(n))
                rhs = ((1 + a - (2 * n + 1) * a ** n
                        + (2 * n - 1) * a ** (n + 1)) / (1 - a) ** 2)
                self.assertEqual(lhs, rhs)

    def test_1_30_weighted_falling_antidifference(self):
        def p(k):
            return Q(32 * k ** 4 - 352 * k ** 3 + 1432 * k ** 2
                     - 2612 * k + 1875, 128)
        for k in range(-7, 27):
            self.assertEqual(5 * p(k + 1) - p(k), self.falling(k, 4))

    def test_1_31_five_consecutive_reciprocals(self):
        self.assertEqual(sum(Q(1, self.falling(k + 5, 5))
                             for k in range(1, 7)), Q(13, 6336))

    def test_1_32_binomial_product_decomposition(self):
        for k in range(5, 31):
            self.assertEqual(comb(k, 6) * comb(k, 2),
                             28 * comb(k, 8) + 42 * comb(k, 7)
                             + 15 * comb(k, 6))

    def test_1_33_second_binomial_product(self):
        for k in range(5, 31):
            self.assertEqual(comb(k, 5) * comb(k, 3),
                             56 * comb(k, 8) + 105 * comb(k, 7)
                             + 60 * comb(k, 6) + 10 * comb(k, 5))

    def test_1_35_exponential_second_difference(self):
        p = lambda n: (4 * n + 8) * Q(1, 2) ** n
        for n in range(-5, 18):
            self.assertEqual(p(n + 2) - 2 * p(n + 1) + p(n),
                             n * Q(1, 2) ** n)

    def test_2_9_logistic_r3_two_step_contraction_near_fixed_point(self):
        g = lambda x: 3 * x * (1 - x)
        for y in (Q(-1, 100), Q(1, 100)):
            x = Q(2, 3) + y
            self.assertLess(abs(g(g(x)) - Q(2, 3)), abs(y))

    def test_2_12_reformed_logistic_parameters(self):
        cases = ((100, Q(11, 10), 500, Q(1, 4400), Q(39, 44)),
                 (1000, Q(31, 10), 6000, Q(21, 155000), Q(29, 155)),
                 (1000, Q(17, 5), 6000, Q(3, 21250), Q(13, 85)))
        for n1, r1, n2, c, d in cases:
            self.assertEqual(c * n1 + d, 1 / r1)
            self.assertEqual(c * n2 + d, 1)

    def test_2_13_reciprocal_linearization(self):
        c, d, x = Q(1, 10), Q(3, 5), Q(3)
        for n in range(11):
            expected = 1 / (d ** n / Q(3) + c * (1 - d ** n) / (1 - d))
            self.assertEqual(x, expected)
            x = x / (c * x + d)

    def test_2_14_two_cycle_polynomial_factorization(self):
        for r in (Q(2), Q(3), Q(7, 2), Q(4)):
            g = lambda x: r * x * (1 - x)
            for x in (Q(0), Q(1, 5), Q(1, 2), Q(3, 4)):
                self.assertEqual(g(g(x)) - x,
                                 (g(x) - x) *
                                 (r ** 2 * x ** 2 - r * (r + 1) * x + r + 1))

    def test_2_16_b_r2_exact_conjugacy(self):
        for x0 in (Q(0), Q(1, 5), Q(1, 2), Q(3, 4)):
            x = x0
            for n in range(8):
                self.assertEqual(x, Q(1, 2) * (1 - (1 - 2 * x0) ** (2 ** n)))
                x = 2 * x * (1 - x)

    def test_2_16_c_printed_cos_4n_is_false(self):
        x0 = Q(1, 2)
        source_at_n1 = (1 - cos(4 * acos(1 - 2 * float(x0)))) / 2
        actual_at_n1 = 4 * x0 * (1 - x0)
        self.assertTrue(isclose(source_at_n1, 0.0, abs_tol=1e-12))
        self.assertEqual(actual_at_n1, 1)
        self.assertFalse(isclose(source_at_n1, float(actual_at_n1), abs_tol=1e-12))

    def test_2_16_c_correct_cos_2n_closed_form(self):
        for x0 in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
            x = x0
            theta = acos(1 - 2 * float(x0))
            for n in range(7):
                ans = (1 - cos(2 ** n * theta)) / 2
                self.assertTrue(isclose(float(x), ans, abs_tol=1e-11),
                                msg=f"x0={x0}, n={n}, x={x}, closed={ans}")
                x = 4 * x * (1 - x)

    def test_2_16_c_corrected_f_cos_sqrt(self):
        for x0 in (0.0, 0.25, 0.5, 0.75, 1.0):
            u = acos(1 - 2 * x0) ** 2
            for n in range(7):
                actual = (1 - cos(sqrt(4 ** n * u))) / 2
                expected = (1 - cos(2 ** n * acos(1 - 2 * x0))) / 2
                self.assertTrue(isclose(actual, expected, abs_tol=1e-12))

    def test_2_16_a_rminus2_chebyshev_solution(self):
        for x0 in (Q(-1, 2), Q(-1, 4), Q(0), Q(1, 2),
                   Q(1), Q(5, 4), Q(3, 2)):
            x = x0
            theta = acos(float(x0) - 0.5)
            for n in range(7):
                closed = 0.5 + cos(2 ** n * theta)
                self.assertTrue(isclose(float(x), closed, abs_tol=1e-11),
                                msg=f"x0={x0} n={n}")
                x = -2 * x * (1 - x)

    def test_2_17_linear_affine_recurrence_special_cases(self):
        for a in (Q(0), Q(1), Q(3, 2)):
            b, initial = Q(5, 3), Q(2)
            x = initial
            for n in range(10):
                expected = a ** n * initial + b * sum(a ** j for j in range(n))
                self.assertEqual(x, expected)
                x = a * x + b

    def test_2_19_selected_initial_value_problems(self):
        x = Q(5)
        for n in range(7):
            self.assertEqual(x, 6 * 2 ** n - n - 1)
            x = 2 * x + n
        x = Q(1)
        for n in range(7):
            self.assertEqual(x, Q(1, factorial(n)))
            x /= n + 1

    def test_2_20_riccati_denominator_and_singular_time(self):
        for y0 in (Q(1, 2), Q(3), Q(-1, 2)):
            y = y0
            for n in range(8):
                if 1 + n * y0 == 0:
                    break
                self.assertEqual(y, y0 / (1 + n * y0))
                if 1 + y == 0:
                    self.assertEqual(1 + (n + 1) * y0, 0)
                    break
                y = y / (1 + y)


    def test_2_59_riccati_sign_and_initial_data(self):
        # PDF physical pp145-146; exact counterexample to source q sign.
        a, b, c, d = Q(1), Q(2), Q(3), Q(4)
        x0, y0 = Q(0), Q(1)
        y1 = (c + d * x0) * y0
        x1 = (a + b * x0) / (c + d * x0)
        y2 = (c + d * x1) * y1
        p = -(d * c + b * d) / d
        q_correct = d / d * (b * c - a * d)
        q_printed = -q_correct
        self.assertEqual((x1, y0, y1, y2), (Q(1, 3), Q(1), Q(3), Q(13)))
        self.assertEqual((p, q_correct, q_printed), (Q(-5), Q(2), Q(-2)))
        self.assertEqual(y2 + p * y1 + q_correct * y0, 0)
        self.assertEqual(y2 + p * y1 + q_printed * y0, Q(-4))
        # The printed y(0)=0 makes the substitution y(1)/y(0) undefined.
        self.assertEqual(y0, 1)



    def test_2_59_variable_coefficients_correct_q(self):
        # Time-varying coefficient check; constant cases alone are insufficient.
        a0, b0, c0, d0 = Q(1), Q(2), Q(3), Q(4)
        c1, d1 = Q(5), Q(2)
        x0, y0 = Q(0), Q(1)
        y1 = (c0 + d0 * x0) * y0
        x1 = (a0 + b0 * x0) / (c0 + d0 * x0)
        y2 = (c1 + d1 * x1) * y1
        p = -(d0 * c1 + b0 * d1) / d0
        q = d1 / d0 * (b0 * c0 - a0 * d0)
        self.assertEqual((y0, y1, y2, p, q),
                         (Q(1), Q(3), Q(17), Q(-6), Q(1)))
        self.assertEqual(y2 + p * y1 + q * y0, Q(0))

    def test_2_60_global_real_orbits(self):
        # Check the algebra exactly. Floating iterations of the repelling
        # fixed point are ill-conditioned and not a valid strict regression.
        p_squared = Q(4, 5)
        self.assertEqual(4 * (1 - p_squared), p_squared)
        p = 2 / sqrt(5)
        f = lambda x: 2 * sqrt(1 - x * x)
        self.assertTrue(isclose(f(p), p, rel_tol=0, abs_tol=1e-14))
        self.assertTrue(isclose(f(-p), p, rel_tol=0, abs_tol=1e-14))
        # The rigorous uniqueness step is the mean-value expansion argument
        # in chapter-02-part-28-exercises.tex, not these sample assertions.
        self.assertGreater(2 * sqrt(3), 1)



    def test_2_49_rational_linearized_solution(self):
        for x0 in (Q(-2), Q(2, 7), Q(1, 2)):
            x = x0
            for n in range(10):
                if 1 - n * x0 == 0:
                    break
                self.assertEqual(x, x0 / (1 - n * x0))
                if x == 1:
                    self.assertEqual(1 - (n + 1) * x0, 0)
                    break
                x = x / (1 - x)

    def test_2_50_mobius_cross_ratio(self):
        for x in (Q(-3), Q(-1), Q(0), Q(1), Q(2), Q(5)):
            if x == -2:
                continue
            fx = (1 + 2 * x) / (2 + x)
            if x == -1:
                self.assertEqual(fx, -1)
            else:
                self.assertEqual((fx - 1) / (fx + 1), Q(1, 3) * (x - 1) / (x + 1))

    def test_2_52_two_branches_can_alternate(self):
        x = Q(4)
        for r in (Q(2), Q(3), Q(2), Q(2), Q(3), Q(3)):
            nxt = r * x
            self.assertEqual((nxt - 2 * x) * (nxt - 3 * x), 0)
            x = nxt

    def test_2_53_even_odd_branches_are_independent(self):
        xs = [None, Q(4), Q(7)]
        for k in range(1, 13):
            r = Q(2 if k % 3 else 3)
            xs.append(r * xs[k])
        for n in range(1, len(xs) - 2):
            self.assertEqual((xs[n + 2] - 2 * xs[n]) *
                             (xs[n + 2] - 3 * xs[n]), 0)

    def test_2_54_required_initial_compatibility(self):
        for x1 in (Q(-3), Q(1), Q(5, 2)):
            for ratio in (Q(2), Q(1, 2)):
                x2 = ratio * x1
                self.assertEqual(x2 * x2 - Q(5, 2) * x1 * x2 + x1 * x1, 0)
            bad_x2 = 3 * x1
            self.assertNotEqual(bad_x2 ** 2 - Q(5, 2) * x1 * bad_x2 + x1 ** 2, 0)

    def test_2_55_cubic_recurrence_shifts_by_two(self):
        xs = [Q(13), Q(17), Q(2), Q(3)]
        for n in range(10):
            xs.append(2 * xs[n + 2])
        for n in range(10):
            self.assertEqual(xs[n + 4] ** 3, 8 * xs[n + 2] ** 3)

    def test_2_56_fourth_index_is_free(self):
        for x3 in (Q(2), Q(11)):
            xs = [Q(13), Q(17), Q(19), x3]
            for n in range(10):
                xs.append(2 * xs[n + 1])
            for n in range(10):
                self.assertEqual(xs[n + 4] ** 3, 8 * xs[n + 1] ** 3)
        self.assertNotEqual(Q(2), Q(11))

    def test_2_57_source_solution_exact(self):
        for x0, x1 in ((Q(0), Q(1)), (Q(2), Q(7)), (Q(-3), Q(5))):
            def x(n):
                return (2 ** (n * (n - 1) // 2) *
                        (x0 + 2 * (x1 - x0) * (1 - Q(1, 2) ** n)))
            self.assertEqual(x(0), x0)
            self.assertEqual(x(1), x1)
            for n in range(9):
                lhs = (x(n + 2) - 2 ** (n + 1) * x(n + 1)
                       - 2 ** n * (x(n + 1) - 2 ** n * x(n)))
                self.assertEqual(lhs, 0)

    def test_2_58_false_printed_answer_and_correct_product(self):
        # A=B=1 in the source harmonic-number formula gives 1,2,5.
        self.assertEqual(Q(5, 2) - 2 - (Q(2) - 1), -Q(1, 2))
        c, x1 = Q(1, 3), Q(5)
        xs = [None, x1]
        for k in range(1, 10):
            xs.append(xs[-1] * (k + c * factorial(k - 1)))
        for n in range(1, 9):
            residual = ((xs[n + 2] / xs[n + 1] - (n + 1))
                        - n * (xs[n + 1] / xs[n] - n))
            self.assertEqual(residual, 0)

    def test_2_61_six_periodic_quotient_recurrence(self):
        for a, b in ((Q(2), Q(3)), (Q(-5), Q(2)),
                     (Q(-1), Q(-7))):
            xs = [a, b]
            for n in range(12):
                xs.append(xs[n + 1] / xs[n])
            for n in range(8):
                self.assertEqual(xs[n + 6], xs[n])

    def test_2_64_newton_sqrt_cross_ratio(self):
        s = Q(2)
        for x0 in (Q(3), Q(-3), Q(5, 2), Q(2)):
            x = x0
            t = (x0 - s) / (x0 + s)
            for n in range(7):
                self.assertEqual((x - s) / (x + s), t)
                self.assertNotEqual(t, 1)
                self.assertEqual(x, s * (1 + t) / (1 - t))
                x = (x + s * s / x) / 2
                t = t * t
        self.assertEqual((Q(-2) + 4 / Q(-2)) / 2, Q(-2))

    def test_2_66_factorial_integrating_factor(self):
        for x1 in (Q(-2), Q(0), Q(3, 2)):
            def x(n):
                return factorial(n - 1) * (x1 + sum(Q(1, factorial(k))
                                                     for k in range(1, n)))
            for n in range(1, 13):
                self.assertEqual(x(n + 1) - n * x(n), Q(1))

    def test_2_67_mobius_cross_ratio_negative_fifth(self):
        for x in (Q(-3), Q(-1), Q(0), Q(1), Q(2), Q(5)):
            if x == -Q(2, 3):
                continue
            fx = (3 + 2 * x) / (2 + 3 * x)
            if x == -1:
                self.assertEqual(fx, -1)
            else:
                self.assertEqual((fx - 1) / (fx + 1),
                                 -Q(1, 5) * (x - 1) / (x + 1))



if __name__ == '__main__':
    unittest.main(verbosity=2)
