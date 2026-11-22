#!/usr/bin/env python3
"""Raffoul original PDF pp337--341: independent phase-portrait source constraints.

Numerical self-consistency is NOT the same as fidelity to the published image.
In particular, Figure5.6(c)'s source S-curves visibly cross the w1-axis,
whereas any positive Jordan representative used here preserves sign(w2).
Therefore that subfigure is intentionally recorded as Q1/Q3 UNVERIFIED.
"""
import math
import re
import unittest
from pathlib import Path

B = Path(__file__).resolve().parents[1] / "books/raffoul-difference-equations-applications-zh"
F = B / "figures"
SCOPE = re.compile(r"\\begin\{scope\}\[shift=\{\([^)]*\)\}\]([\s\S]*?)\\end\{scope\}")
PLOT = re.compile(r"\\draw\[[^\]]+\]\s*plot coordinates \{([^}]+)\};")
XY = re.compile(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)")


def panels(n):
    return SCOPE.findall((F / f"raffoul-figure-5-{n}.tex").read_text(encoding="utf-8"))


def orbits(block):
    return [[tuple(map(float,m)) for m in XY.findall(row)] for row in PLOT.findall(block)]


def check_map(case, paths, a, b, c, d, tol=2e-5):
    for seq in paths:
        for (x,y),(X,Y) in zip(seq,seq[1:]):
            case.assertAlmostEqual(X,a*x+b*y,delta=tol)
            case.assertAlmostEqual(Y,c*x+d*y,delta=tol)


def rot(rho,angle):
    return rho*math.cos(angle), -rho*math.sin(angle), rho*math.sin(angle), rho*math.cos(angle)


class RaffoulRound12SourceAlignment(unittest.TestCase):
    def test_01_original_number_of_phase_panels(self):
        self.assertEqual(len(panels(5)),6)
        self.assertEqual(len(panels(6)),4)

    def test_02_figure56c_positive_Jordan_is_mathematically_valid(self):
        paths=orbits(panels(6)[2])
        self.assertEqual(len(paths),3)
        check_map(self,paths,.78,.30,0,.78)

    def test_03_figure56c_positive_Jordan_cannot_cross_w1_axis(self):
        paths=orbits(panels(6)[2])
        for seq in paths:
            first=seq[0][1]
            self.assertNotEqual(first,0)
            self.assertTrue(all(y*first>0 for x,y in seq))

    def test_04_figure56c_source_shape_has_not_been_certified(self):
        text=(F/"raffoul-figure-5-6.tex").read_text()
        self.assertIn("原书物理第339页图5.6(c)",text)
        self.assertIn("不能穿越",text)
        self.assertIn("本子图Q1/Q3",text)
        self.assertIn("待验",text)

    def test_05_figure56d_signed_shear_not_diagonal_expansion(self):
        paths=orbits(panels(6)[3])
        self.assertEqual(len(paths),8)
        check_map(self,paths,1,.12,0,1)
        for seq in paths:
            for (x,y),(X,Y) in zip(seq,seq[1:]):
                self.assertGreater((X-x)*y,0)

    def test_06_figure55e_source_outgoing_node(self):
        paths=orbits(panels(5)[4])
        self.assertEqual(len(paths),6)
        check_map(self,paths,1.22,0,0,1.41)

    def test_07_figure55f_source_saddle_axis_senses(self):
        paths=orbits(panels(5)[5])
        self.assertEqual(len(paths),6)
        check_map(self,paths,.68,0,0,1.28)
        self.assertLess(.68,1)
        self.assertGreater(1.28,1)

    def test_08_figure55c_spiral_contraction(self):
        paths=orbits(panels(5)[2])
        self.assertEqual(len(paths),2)
        check_map(self,paths,*rot(.84,.46))
        for seq in paths:
            self.assertLess(math.hypot(*seq[-1]),math.hypot(*seq[0]))

    def test_09_figure55d_neutral_rotation(self):
        paths=orbits(panels(5)[3])
        check_map(self,paths,*rot(1,math.pi/12))
        for seq in paths:
            vals=[x*x+y*y for x,y in seq]
            self.assertLess(max(vals)-min(vals),4e-5)

    def test_10_figure56a_spiral_expansion(self):
        paths=orbits(panels(6)[0])
        self.assertEqual(len(paths),2)
        check_map(self,paths,*rot(1.105,.52))

    def test_11_figure56b_expanding_Jordan(self):
        paths=orbits(panels(6)[1])
        self.assertEqual(len(paths),3)
        check_map(self,paths,1.19,.29,0,1.19)

    def test_12_figure54_exact_stable_sink(self):
        paths=orbits((F/"raffoul-figure-5-4.tex").read_text())
        self.assertEqual(len(paths),8)
        check_map(self,paths,.44,0,0,.72)

    def test_13_figure57_is_different_stable_fixed_line(self):
        text=(F/"raffoul-figure-5-7.tex").read_text()
        self.assertIn("diag(1,0.6)",text)
        self.assertIn("diag(1,1.5)",text)
        self.assertIn(r"(\xx,0.95)--(\xx,0.57)",text)

    def test_14_chapter5_boundaries_and_source_warning_are_linked(self):
        chapter=(B/"chapters/chapter-05-part-56.tex").read_text()
        self.assertIn(r"\det(I-A)",chapter)
        self.assertIn("平衡点直线的完整边界分类",chapter)
        self.assertIn(r"\input{figures/raffoul-figure-5-6.tex}",chapter)
        self.assertIn("本节不沿用原印",chapter)


if __name__=="__main__":
    unittest.main(verbosity=2)
