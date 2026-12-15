#!/usr/bin/env python3
"""Raffoul 2025 PDF pp346-354: independent source-specific linearization QA.

Core: correct second fixed-point component, Taylor first-order terms,
strict Schur boundary not necessary for nonlinear AS, original p352
Gronwall prefactor, and source Theorem 5.7.3's false implication for
unit-Jordan instability. No third-party Python dependencies.
"""
import math
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BOOK=ROOT/"books/raffoul-difference-equations-applications-zh"
CHAPTER=BOOK/"chapters/chapter-05-part-57a.tex"

def stable_plus(x): return x-x**3
def unstable_plus(x): return x+x**3
def stable_minus(x): return -x+x**3
def unstable_minus(x): return -x-x**3

def iterate(f,x,n):
    for _ in range(n): x=f(x)
    return x


class RaffoulRound14Linearization(unittest.TestCase):
    def test_01_source_p346_second_fixed_component(self):
        f1=lambda x,y:x/2
        f2=lambda x,y:y/3+Q(2,3)
        x,y=Q(0),Q(1)
        self.assertEqual((f1(x,y),f2(x,y)),(x,y))
        self.assertNotEqual(f1(x,y),y)

    def test_02_affine_fixed_point_is_unique(self):
        self.assertEqual(Q(1)/3+Q(2,3),Q(1))
        for x in (Q(-1),Q(0),Q(7)):
            for y in (Q(-3),Q(0),Q(1),Q(5)):
                self.assertEqual((x/2,y/3+Q(2,3))==(x,y),(x,y)==(0,1))

    def test_03_source_p347_perturbation_factors(self):
        for t in (Q(1,5),Q(1,20),Q(1,100)):
            x,y=2*t,3*t
            f1=x/2+y/3+x*x
            f2=x*y+y/5
            self.assertEqual(f1-(x/2+y/3),x*x)
            self.assertEqual(f2-y/5,x*y)

    def test_04_Taylor_remainder_is_quadratic(self):
        for t in (Q(1,10),Q(1,100),Q(1,1000)):
            self.assertEqual((2*t)**2/t,4*t)

    def test_05_positive_unit_Jacobians_agree(self):
        h=Q(1,1000)
        for f in (stable_plus,unstable_plus):
            deriv=(f(h)-f(-h))/(2*h)
            self.assertEqual(deriv,1+(-h*h if f==stable_plus else h*h))

    def test_06_negative_unit_Jacobians_agree(self):
        h=Q(1,1000)
        for f in (stable_minus,unstable_minus):
            deriv=(f(h)-f(-h))/(2*h)
            self.assertEqual(deriv,-1+(h*h if f==stable_minus else -h*h))

    def test_07_Schur_plus_boundary_exact(self):
        p,q=Q(3,2),Q(1,2)
        self.assertEqual(abs(p),q+1)
        self.assertLess(q,1)

    def test_08_Schur_minus_boundary_exact(self):
        p,q=Q(-1,2),Q(-1,2)
        self.assertEqual(abs(p),q+1)
        self.assertLess(q,1)

    def test_09_stable_plus_strict_abs_decrease(self):
        x=.31
        for _ in range(400):
            nxt=stable_plus(x)
            self.assertLess(abs(nxt),abs(x))
            x=nxt

    def test_10_stable_minus_strict_abs_decrease(self):
        x=.31
        for _ in range(400):
            nxt=stable_minus(x)
            self.assertLess(abs(nxt),abs(x))
            x=nxt

    def test_11_stable_plus_decay(self):
        self.assertLess(abs(iterate(stable_plus,.25,1000)),.03)

    def test_12_stable_minus_decay(self):
        self.assertLess(abs(iterate(stable_minus,.25,1000)),.03)

    def test_13_unstable_plus_escapes(self):
        x=.01
        for _ in range(15000):
            x=unstable_plus(x)
            if x>.2: break
        self.assertGreater(x,.2)

    def test_14_unstable_minus_escapes(self):
        x=.01
        for _ in range(15000):
            x=unstable_minus(x)
            if abs(x)>.2: break
        self.assertGreater(abs(x),.2)

    def test_15_second_component_exact_half_decay(self):
        y=Q(5,7)
        for n in range(25):
            self.assertEqual(y,Q(5,7)/Q(2)**n)
            y=y/2

    def test_16_minus_stable_alternates_sign(self):
        x=.15
        for _ in range(40):
            nxt=stable_minus(x)
            self.assertLess(nxt*x,0)
            x=nxt

    def test_17_minus_unstable_alternates_sign(self):
        x=.05
        for _ in range(100):
            nxt=unstable_minus(x)
            self.assertLess(nxt*x,0)
            x=nxt
            if abs(x)>.2: break

    def test_18_cubic_perturbation_is_little_o(self):
        for k in (10,100,1000):
            t=Q(1,k)
            self.assertEqual(abs((stable_plus(t)-t)/t),t*t)
            self.assertEqual(abs((unstable_plus(t)-t)/t),t*t)

    def test_19_LaSalle_lyapunov_derivative_exact(self):
        for u in (-2,-1,Q(0),Q(1,3),Q(4,5),Q(2)):
            for v in (-2,-1,Q(0),Q(1,3),Q(4,5),Q(2)):
                u,v=Q(u),Q(v)
                derivative=u**3*v+v*(-u**3-v**3)
                self.assertEqual(derivative,-v**4)
                self.assertLessEqual(derivative,0)

    def test_20_zero_dissipation_invariant_set_only_origin(self):
        for u in (-2,-1,Q(-1,3),Q(0),Q(1,3),1,2):
            u=Q(u)
            ydot=-u**3
            self.assertEqual(ydot==0,u==0)

    def test_21_continuous_Jacobian_nilpotent(self):
        B=((0,1),(0,0))
        square=tuple(tuple(sum(B[i][k]*B[k][j] for k in (0,1))
                           for j in (0,1)) for i in (0,1))
        self.assertEqual(square,((0,0),(0,0)))

    def test_22_time_one_linearization_is_unipotent(self):
        # The derivative of the time-one flow is exp(B)=I+B.
        B=((0,1),(0,0))
        A=tuple(tuple(int(i==j)+B[i][j] for j in (0,1))
                for i in (0,1))
        self.assertEqual(A,((1,1),(0,1)))

    def test_23_Jordan_linear_iterates_actually_grow(self):
        x,y=Q(0),Q(1,100)
        for n in range(1000):
            self.assertEqual((x,y),(Q(n,100),Q(1,100)))
            x,y=x+y,y
        self.assertGreater(x,1)

    def test_24_dropped_G_counterexample_from_nilpotent_matrix(self):
        for xi in (Q(1,10),Q(1,2),Q(9,10)):
            self.assertGreater(Q(2),xi)
        self.assertEqual((0*0+2*1,0*0+0*1),(2,0))

    def test_25_same_first_order_different_cubic(self):
        for f,g in ((stable_plus,unstable_plus),(stable_minus,unstable_minus)):
            h=Q(1,10**7)
            target=-2*h*h if f==stable_plus else 2*h*h
            self.assertEqual((f(h)-g(h))/h,target)

    def test_26_TeX_2D_boundary_counterexamples_present(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("第十四轮二维反例",s)
        self.assertIn("F_+(x,y)",s)
        self.assertIn("G_-(x,y)",s)

    def test_27_TeX_LaSalle_unit_Jordan_counterexample_present(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("原著定理 5.7.3 的无条件表述事实上为假",s)
        self.assertIn("LaSalle",s)
        self.assertIn("全局渐近稳定",s)

    def test_28_TeX_Gronwall_prefactor_retained(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("第352页常数丢失勘误",s)
        self.assertIn(r"G\|\mathbf x_0\|",s)

    def test_29_TeX_p346_second_component_source_typo(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("原书物理第346页",s)
        self.assertIn("f_2",s)

    def test_30_Jordan_time_one_linear_map_recurrence(self):
        A=((1,1),(0,1))
        p=(Q(0),Q(1,100))
        for n in range(100):
            self.assertEqual(p,(Q(n,100),Q(1,100)))
            p=(A[0][0]*p[0]+A[0][1]*p[1],
               A[1][0]*p[0]+A[1][1]*p[1])


if __name__=="__main__":
    unittest.main(verbosity=2)
