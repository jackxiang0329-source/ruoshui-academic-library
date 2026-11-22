#!/usr/bin/env python3
"""Independent round18 Volterra stability audit for arbitrary initial n0.

Exact Fraction tests of complete initial-history estimates, not a claim
that the original English source pages or compiled PDF were inspected.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

TEX = (Path(__file__).resolve().parents[1]
       / "books/raffoul-difference-equations-applications-zh/chapters"
       / "chapter-06-part-66.tex")


def a_A(n):
    return F(0) if n == 1 else F(1, 2)


def b_A(n, j):
    return F(3, 5) if (n, j) == (1, 0) else F(0)


def a_B(n):
    return F(1, 10)


def b_B(n, j):
    return F(2, 5) if n == 10 and 0 <= j < 10 else F(0)


def col_tail(b, j):
    # Exact for the two finitely supported kernels.
    return sum((abs(b(s, j)) for s in range(j+1, 16)), F(0))


def history_constant(b, n0, lam):
    return F(1) + lam*sum((col_tail(b, j) for j in range(n0)), F(0))


def forward(a, b, n0, history, steps=35):
    assert len(history) == n0+1
    x = list(history)
    for n in range(n0, n0+steps):
        x.append(a(n)*x[n] + sum((b(n,j)*x[j] for j in range(n)), F(0)))
    return x


def lyapunov(x, b, n, lam, p):
    historic = sum((
        abs(b(s,j))*abs(x[j])**p
        for j in range(n)
        for s in range(n, 16)
    ), F(0))
    return abs(x[n])**p + lam*historic


def signed_history(n0):
    return [F((-1)**j*(j+2), 7) for j in range(n0+1)]


class RaffoulRound18VolterraHistory(unittest.TestCase):
    def test_01_A_col_tail(self):
        self.assertEqual(col_tail(b_A, 0), F(3,5))
        for n in range(1,14):
            self.assertEqual(col_tail(b_A,n),0)

    def test_02_B_col_tail(self):
        for n in range(10):
            self.assertEqual(col_tail(b_B,n),F(2,5))
        for n in range(10,14):
            self.assertEqual(col_tail(b_B,n),0)

    def test_03_A_history_constant_at_zero(self):
        self.assertEqual(history_constant(b_A,0,F(3,5)),1)

    def test_04_A_history_constant_after_zero(self):
        for n0 in (1,3,10,12):
            self.assertEqual(history_constant(b_A,n0,F(3,5)),F(34,25))

    def test_05_B_history_constant_at_zero(self):
        self.assertEqual(history_constant(b_B,0,F(1)),1)

    def test_06_B_history_constant_grows_with_history(self):
        for n0 in range(11):
            self.assertEqual(history_constant(b_B,n0,F(1)),1+F(2*n0,5))

    def test_07_B_history_constant_saturates(self):
        for n0 in (10,11,12,13,20):
            self.assertEqual(history_constant(b_B,n0,F(1)),5)

    def test_08_A_history_V_at_n0(self):
        for n0 in (0,1,3,8,12):
            hist=signed_history(n0)
            x=forward(a_A,b_A,n0,hist)
            self.assertLessEqual(lyapunov(x,b_A,n0,F(3,5),2),
                                 history_constant(b_A,n0,F(3,5))*max(map(abs,hist))**2)

    def test_09_B_history_V_at_n0(self):
        for n0 in (0,1,3,8,10,12):
            hist=signed_history(n0)
            x=forward(a_B,b_B,n0,hist)
            self.assertLessEqual(lyapunov(x,b_B,n0,F(1),1),
                                 history_constant(b_B,n0,F(1))*max(map(abs,hist)))

    def test_10_A_drift_from_arbitrary_n0(self):
        for n0 in (0,1,3,10,12):
            x=forward(a_A,b_A,n0,signed_history(n0))
            for n in range(n0,len(x)-1):
                delta=lyapunov(x,b_A,n+1,F(3,5),2)-lyapunov(x,b_A,n,F(3,5),2)
                self.assertLessEqual(delta,-F(3,10)*x[n]**2)

    def test_11_B_drift_from_arbitrary_n0(self):
        for n0 in (0,1,3,10,12):
            x=forward(a_B,b_B,n0,signed_history(n0))
            for n in range(n0,len(x)-1):
                delta=lyapunov(x,b_B,n+1,F(1),1)-lyapunov(x,b_B,n,F(1),1)
                self.assertLessEqual(delta,-F(2,5)*abs(x[n]))

    def test_12_A_pointwise_sup_estimate(self):
        for n0 in (0,1,3,10,12):
            hist=signed_history(n0)
            x=forward(a_A,b_A,n0,hist)
            K=history_constant(b_A,n0,F(3,5))
            self.assertLessEqual(max(abs(v) for v in x[n0:])**2,
                                 K*max(map(abs,hist))**2)

    def test_13_B_pointwise_sup_estimate(self):
        for n0 in (0,1,3,10,12):
            hist=signed_history(n0)
            x=forward(a_B,b_B,n0,hist)
            K=history_constant(b_B,n0,F(1))
            self.assertLessEqual(max(abs(v) for v in x[n0:]),
                                 K*max(map(abs,hist)))

    def test_14_A_finite_lp_bound(self):
        for n0 in (0,1,3,10):
            hist=signed_history(n0)
            x=forward(a_A,b_A,n0,hist)
            K=history_constant(b_A,n0,F(3,5))
            self.assertLessEqual(sum((v*v for v in x[n0:]),F(0)),
                                 K*max(map(abs,hist))**2/F(3,10))

    def test_15_B_finite_lp_bound(self):
        for n0 in (0,1,3,10):
            hist=signed_history(n0)
            x=forward(a_B,b_B,n0,hist)
            K=history_constant(b_B,n0,F(1))
            self.assertLessEqual(sum((abs(v) for v in x[n0:]),F(0)),
                                 K*max(map(abs,hist))/F(2,5))

    def test_16_A_no_lost_history_when_start_at_one(self):
        x=forward(a_A,b_A,1,[F(4),F(-2)])
        self.assertEqual(x[2],F(12,5))

    def test_17_B_memory_pulse_works_from_nine(self):
        hist=[F(j+1,10) for j in range(10)]
        x=forward(a_B,b_B,9,hist,steps=3)
        self.assertEqual(x[11],F(1,10)*x[10]+F(2,5)*sum(x[:10],F(0)))

    def test_18_v0_is_norm_of_current_state_only(self):
        x=forward(a_A,b_A,0,[F(-7,4)])
        self.assertEqual(lyapunov(x,b_A,0,F(3,5),2),F(49,16))

    def test_19_original_a_conditions_hold_for_all_sample_times(self):
        for n in range(22):
            C=col_tail(b_A,n)
            B=sum((abs(b_A(n,j)) for j in range(n)),F(0))
            self.assertLessEqual(a_A(n)**2+F(3,5)*C+abs(a_A(n))*B-1,-F(3,10))
            self.assertLessEqual(abs(a_A(n))+B-F(3,5),0)

    def test_20_original_b_conditions_hold_for_all_sample_times(self):
        for n in range(22):
            self.assertLessEqual(abs(a_B(n))+col_tail(b_B,n)-1,-F(2,5))

    def test_21_tex_gives_complete_initial_history_constant(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"K_\lambda(n_0)",s)
        self.assertIn(r"\sup_{n\ge n_0}|x(n)|",s)

    def test_22_tex_does_not_claim_uniform_stability(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("不能无依据升级为",s)
        self.assertIn("不能仅凭$K_\\lambda(n_0)<\\infty$",s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
