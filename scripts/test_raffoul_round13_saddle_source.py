#!/usr/bin/env python3
"""Raffoul 2025 source pp338-340, sec 5.6: exact saddle/reflection audit.

The original claims ||W(n)|| -> infinity on w1 axis for |lambda1|<1,
and imposes parity quadrants independent of initial signs. Both are false.
All recurrence checks use exact rational arithmetic; no SymPy dependency.
"""
import unittest
from fractions import Fraction as Q
from pathlib import Path

BOOK=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh"
SOURCE=BOOK/"chapters/chapter-05-part-56.tex"


def w(l1,l2,u,v,n):
    return (Q(l1)**n*Q(u),Q(l2)**n*Q(v))


class RaffoulOriginalSaddlesRound13(unittest.TestCase):
    def test_01_positive_saddle_axis_converges_not_diverges(self):
        for u in (Q(-5),Q(0),Q(11,7)):
            for n in range(48):
                x,y=w(Q(2,5),Q(8,5),u,0,n)
                self.assertEqual(y,0)
                self.assertEqual(x,u*Q(2,5)**n)

    def test_02_positive_saddle_stable_axis_exponential(self):
        u=Q(13,9)
        self.assertLess(abs(w(Q(2,5),Q(8,5),u,0,40)[0]),Q(1,10**12))

    def test_03_positive_saddle_nonzero_vertical_grows(self):
        for v in (Q(1,100),Q(-3,11)):
            self.assertGreater(abs(w(Q(2,5),Q(8,5),Q(7),v,50)[1]),1000)

    def test_04_positive_saddle_unstable_eigen_axis(self):
        for n in range(20):
            self.assertEqual(w(Q(2,5),Q(8,5),0,Q(3),n),(0,Q(3)*Q(8,5)**n))

    def test_05_45_degree_ray_not_fixed(self):
        a=w(Q(2,5),Q(8,5),Q(1),Q(1),1)
        self.assertNotEqual(a[0],a[1])

    def test_06_negative_saddle_stable_axis_converges(self):
        for u in (Q(-5),Q(1,3),Q(2)):
            for n in range(60):
                x,y=w(Q(-1,2),Q(3,2),u,0,n)
                self.assertEqual(y,0)
                self.assertEqual(x,u*Q(-1,2)**n)

    def test_07_negative_saddle_stable_x_flips(self):
        for n in range(60):
            x,y=w(Q(-1,2),Q(3,2),1,1,n)
            self.assertEqual(x>0,n%2==0)
            self.assertGreater(y,0)

    def test_08_negative_saddle_y_sign_never_flips(self):
        for v in (Q(1),Q(-7)):
            for n in range(60):
                self.assertEqual(w(Q(-1,2),Q(3,2),1,v,n)[1]>0,v>0)

    def test_09_positive_initial_even_Q1_odd_Q2(self):
        for n in range(40):
            x,y=w(Q(-1,2),Q(3,2),1,1,n)
            self.assertEqual(x>0,n%2==0)
            self.assertTrue(y>0)

    def test_10_negative_initial_even_Q2_odd_Q1(self):
        for n in range(40):
            x,y=w(Q(-1,2),Q(3,2),-1,1,n)
            self.assertEqual(x>0,n%2==1)
            self.assertTrue(y>0)

    def test_11_negative_vertical_initial_even_Q4_odd_Q3(self):
        for n in range(40):
            x,y=w(Q(-1,2),Q(3,2),1,-1,n)
            self.assertEqual(x>0,n%2==0)
            self.assertTrue(y<0)

    def test_12_both_initial_signs_change_parity_quadrant(self):
        self.assertNotEqual(tuple(q>0 for q in w(Q(-1,2),Q(3,2),1,1,1)),
                            tuple(q>0 for q in w(Q(-1,2),Q(3,2),-1,1,1)))

    def test_13_reflection_is_vertical_axis_not_horizontal(self):
        for u in (Q(-1),Q(1)):
            for v in (Q(-1),Q(1)):
                x0,y0=w(Q(-1,2),Q(3,2),u,v,2)
                x1,y1=w(Q(-1,2),Q(3,2),u,v,3)
                self.assertEqual(x0*x1<0,True)
                self.assertEqual(y0*y1>0,True)

    def test_14_reflecting_saddle_is_not_source_on_stable_line(self):
        x0,y0=w(Q(-1,2),Q(3,2),1,0,0)
        x40,y40=w(Q(-1,2),Q(3,2),1,0,40)
        self.assertTrue(abs(x40)<abs(x0))
        self.assertEqual(y40,0)

    def test_15_negative_expanding_eigenvalue_flip(self):
        for n in range(50):
            x,y=w(Q(-3,2),Q(5,4),1,1,n)
            self.assertEqual(x>0,n%2==0)
            self.assertGreater(y,0)

    def test_16_both_expanding_negative_source(self):
        self.assertGreater(abs(w(Q(-3,2),Q(5,4),1,1,100)[0]),Q(10**15))
        self.assertGreater(abs(w(Q(-3,2),Q(5,4),1,1,100)[1]),Q(10**9))

    def test_17_source_with_negative_root_still_reflects_vertical(self):
        for n in range(20):
            x,y=w(Q(-3,2),Q(5,4),-1,-1,n)
            self.assertEqual(x>0,n%2==1)
            self.assertTrue(y<0)

    def test_18_saddle_stable_set_iff_y_zero(self):
        for v in (Q(-1),Q(0),Q(1,7)):
            norm=abs(w(Q(2,5),Q(8,5),1,v,80)[0])+abs(w(Q(2,5),Q(8,5),1,v,80)[1])
            self.assertEqual(norm<Q(1,10**8),v==0)

    def test_19_original_source_mathematical_correction_in_tex(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("第十三轮严格源页审校",s)
        self.assertIn(r"\|W(n)\|=|\lambda_1|^n|w_{10}|\longrightarrow0",s)
        self.assertIn("原书第339页把奇数步和偶数步",s)

    def test_20_source_saddles_and_reflected_source_distinct(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn(r"$W^s(0)",s)
        self.assertIn("纵轴",s)
        self.assertIn("鞍点",s)


    def test_21_fig55f_positive_saddle_not_source_negative_reflection(self):
        fig=(BOOK/"figures/raffoul-figure-5-5.tex").read_text(encoding="utf-8")
        self.assertIn(r"\operatorname{diag}(0.68,1.28)",fig)
        self.assertIn("不是",fig)
        self.assertIn("源书反射模型对应关系",fig)
        self.assertIn("Q1/Q3暂不通过",fig)
        for n in range(20):
            x,y=w(Q(17,25),Q(32,25),Q(1),Q(1),n)
            self.assertGreater(x,0)
            self.assertGreater(y,0)


    def test_22_original_p341_fixed_axis_blocks_unqualified_divergence(self):
        for u in (Q(-5),Q(0),Q(7,9)):
            for n in (0,1,10,30):
                self.assertEqual(w(Q(1),Q(2),u,Q(0),n),(u,0))
        self.assertGreater(abs(w(Q(1),Q(2),Q(5),Q(1,100),30)[1]),1000)
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("原印第341页补充纠错",s)
        self.assertIn(r"$w_{20}\ne0$",s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
