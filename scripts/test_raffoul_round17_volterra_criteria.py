#!/usr/bin/env python3
"""Raffoul §6.6 round17 independent rational Volterra audit.

Certifies two finite-support counterexamples to the claim that the
sufficient criteria for l^2 and l^1 stability are logically nested.
Only the TEST DEFINITIONS are in GitHub until a real runner executes them.
"""
from fractions import Fraction as F
from pathlib import Path
import unittest

TEX=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-66.tex"


def a_A(n):
    return F(0) if n == 1 else F(1,2)


def b_A(n,j):
    return F(3,5) if n==1 and j==0 else F(0)


def a_B(n):
    return F(1,10)


def b_B(n,j):
    return F(2,5) if n==10 and 0<=j<10 else F(0)


def row_sum(b,n):
    return sum((abs(b(n,j)) for j in range(n)),F(0))


def column_tail(b,n,upper=25):
    return sum((abs(b(u,n)) for u in range(n+1,upper)),F(0))


def cond_l1(a,b,n,lam):
    return abs(a(n))+lam*column_tail(b,n)-1


def cond_l2(a,b,n,lam):
    B=row_sum(b,n); C=column_tail(b,n)
    return (a(n)**2+lam*C+abs(a(n))*B-1,
            abs(a(n))+B-lam)


def trajectory(a,b,N):
    x=[F(1)]
    for n in range(N):
        x.append(a(n)*x[n]+sum((b(n,j)*x[j] for j in range(n)),F(0)))
    return x


def functional_l1(x,b,n,lam):
    return abs(x[n])+lam*sum((
        column_tail(b,j,upper=max(25,len(x)+1))*abs(x[j])
        -sum((abs(b(u,j)) for u in range(j+1,n)),F(0))*abs(x[j])
        for j in range(n)),F(0))


def functional_l2(x,b,n,lam):
    return x[n]**2+lam*sum((
        sum((abs(b(u,j)) for u in range(n,max(25,len(x)+1))),F(0))*x[j]**2
        for j in range(n)),F(0))


class RaffoulRound17Volterra(unittest.TestCase):
    def test_01_caseA_single_kernel_entry(self):
        self.assertEqual(b_A(1,0),F(3,5))
        self.assertEqual(sum(b_A(n,j)!=0 for n in range(18) for j in range(n)),1)

    def test_02_caseA_exact_row_and_column(self):
        self.assertEqual(row_sum(b_A,1),F(3,5))
        self.assertEqual(column_tail(b_A,0),F(3,5))
        for n in range(2,20):
            self.assertEqual(row_sum(b_A,n),0)
            self.assertEqual(column_tail(b_A,n),0)

    def test_03_caseA_l2_n0_strict(self):
        self.assertEqual(cond_l2(a_A,b_A,0,F(3,5)),(F(-39,100),F(-1,10)))

    def test_04_caseA_l2_n1_strict(self):
        self.assertEqual(cond_l2(a_A,b_A,1,F(3,5)),(F(-1),F(0)))

    def test_05_caseA_l2_all_times(self):
        for n in range(60):
            first,second=cond_l2(a_A,b_A,n,F(3,5))
            self.assertLessEqual(first,F(-3,10))
            self.assertLessEqual(second,0)

    def test_06_caseA_l1_fails_for_every_admissible_lambda(self):
        for lam in (F(1),F(3,2),F(2),F(10)):
            self.assertGreater(cond_l1(a_A,b_A,0,lam),0)

    def test_07_caseA_l1_failure_has_exact_margin(self):
        self.assertEqual(cond_l1(a_A,b_A,0,F(1)),F(1,10))

    def test_08_caseA_initial_steps(self):
        self.assertEqual(trajectory(a_A,b_A,3),[F(1),F(1,2),F(3,5),F(3,10)])

    def test_09_caseA_l2_functional_starts_at_one(self):
        x=trajectory(a_A,b_A,30)
        self.assertEqual(functional_l2(x,b_A,0,F(3,5)),1)

    def test_10_caseA_exact_initial_l2_drift(self):
        x=trajectory(a_A,b_A,8)
        self.assertEqual(functional_l2(x,b_A,1,F(3,5))-functional_l2(x,b_A,0,F(3,5)),F(-39,100))

    def test_11_caseA_l2_drift_all_finite_times(self):
        x=trajectory(a_A,b_A,50)
        for n in range(49):
            d=functional_l2(x,b_A,n+1,F(3,5))-functional_l2(x,b_A,n,F(3,5))
            self.assertLessEqual(d,F(-3,10)*x[n]**2)

    def test_12_caseA_l2_series_bounded_by_lyapunov(self):
        x=trajectory(a_A,b_A,100)
        self.assertLessEqual(sum((v*v for v in x),F(0)),F(10,3))

    def test_13_caseB_has_ten_kernel_entries(self):
        self.assertEqual(sum(b_B(n,j)!=0 for n in range(18) for j in range(n)),10)

    def test_14_caseB_row_sum_at_ten(self):
        self.assertEqual(row_sum(b_B,10),F(4))

    def test_15_caseB_column_tails(self):
        for n in range(10):
            self.assertEqual(column_tail(b_B,n),F(2,5))
        for n in range(10,20):
            self.assertEqual(column_tail(b_B,n),0)

    def test_16_caseB_l1_all_times(self):
        for n in range(60):
            self.assertLessEqual(cond_l1(a_B,b_B,n,F(1)),F(-2,5))

    def test_17_caseB_l1_n0_exact(self):
        self.assertEqual(cond_l1(a_B,b_B,0,F(1)),F(-1,2))

    def test_18_caseB_l2_lambda_forced_large(self):
        lower=abs(a_B(10))+row_sum(b_B,10)
        self.assertEqual(lower,F(41,10))

    def test_19_caseB_l2_condition_fails_at_n0(self):
        first,second=cond_l2(a_B,b_B,0,F(41,10))
        self.assertEqual(first,F(13,20))
        self.assertLessEqual(second,0)

    def test_20_caseB_l2_fails_for_any_admissible_lambda(self):
        for lam in (F(41,10),F(5),F(20)):
            first10,second10=cond_l2(a_B,b_B,10,lam)
            self.assertLessEqual(second10,0)
            first0,_=cond_l2(a_B,b_B,0,lam)
            self.assertGreater(first0,0)

    def test_21_caseB_initial_values_prior_to_memory_pulse(self):
        x=trajectory(a_B,b_B,12)
        for n in range(11):
            self.assertEqual(x[n],F(1,10)**n)

    def test_22_caseB_memory_pulse_exact(self):
        x=trajectory(a_B,b_B,12)
        self.assertEqual(x[11],F(1,10)**11+F(2,5)*sum((F(1,10)**j for j in range(10)),F(0)))

    def test_23_caseB_l1_functional_initial_is_one(self):
        x=trajectory(a_B,b_B,30)
        self.assertEqual(functional_l1(x,b_B,0,F(1)),1)

    def test_24_caseB_l1_actual_drift(self):
        x=trajectory(a_B,b_B,50)
        for n in range(49):
            d=functional_l1(x,b_B,n+1,F(1))-functional_l1(x,b_B,n,F(1))
            self.assertLessEqual(d,F(-2,5)*abs(x[n]))

    def test_25_caseB_sum_l1_bounded_by_certificate(self):
        x=trajectory(a_B,b_B,90)
        self.assertLessEqual(sum((abs(v) for v in x),F(0)),F(5,2))

    def test_26_weighted_cauchy_schwarz_exact(self):
        vals=[F(1,3),F(-3,5),F(7,4)]
        w=[F(2,5),F(0),F(1,4)]
        lhs=sum((w[i]*abs(vals[i]) for i in range(3)),F(0))**2
        rhs=sum(w,F(0))*sum((w[i]*vals[i]**2 for i in range(3)),F(0))
        self.assertLessEqual(lhs,rhs)

    def test_27_l1_is_a_stronger_sequence_property(self):
        finite=[F(1,2)**n for n in range(40)]
        self.assertLessEqual(sum((v*v for v in finite),F(0)),
                             max(finite)*sum(finite,F(0)))

    def test_28_harmonic_vs_square_series_partial_bound(self):
        self.assertGreater(sum((F(1,n) for n in range(1,1001)),F(0)),7)
        self.assertLess(sum((F(1,n*n) for n in range(1,1001)),F(0)),2)

    def test_29_source_contains_both_non_nesting_examples(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn("例A（",s)
        self.assertIn("例B（",s)
        self.assertIn("不相互包含",s)

    def test_30_source_distinguishes_l1_subset_l2(self):
        s=TEX.read_text(encoding="utf-8")
        self.assertIn(r"l^1\subset l^2",s)
        self.assertIn(r"\tfrac{13}{20}>0",s)

if __name__=="__main__":
    unittest.main(verbosity=2)
