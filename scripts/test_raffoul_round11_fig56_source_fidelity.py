#!/usr/bin/env python3
"""Round 11: source-constrained Figure 5.6(d) QA.

Authority: Raffoul (2025) original PDF physical page 339.
The image shows ALL upper horizontal arrows pointing RIGHT,
ALL lower arrows LEFT, and fixed markers along the HORIZONTAL axis.
An outward diagonal model was an earlier false positive because
it checks internal numerical consistency but not the source image.
"""
import math
import re
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "books/raffoul-difference-equations-applications-zh"
PANEL = BOOK / "figures/raffoul-figure-5-6.tex"
CHAPTER = BOOK / "chapters/chapter-05-part-56.tex"
FIG57 = BOOK / "figures/raffoul-figure-5-7.tex"
QA10 = BOOK / "qa/2026-11-22-strict-qa-round10.md"
PLOT = re.compile(r"\\draw\[[^\]]+\]\s*plot coordinates \{([^}]+)\};")
XY = re.compile(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)")
ARROWS = re.compile(r"\\draw\[-\{Stealth\},[^\]]+\]\s*"
                    r"\((-?\d+\.\d+),(-?\d+\.\d+)\)--"
                    r"\((-?\d+\.\d+),(-?\d+\.\d+)\);")


def blocks():
    src=PANEL.read_text(encoding="utf-8")
    parts=re.findall(r"\\begin\{scope\}\[shift=\{\([^)]*\)\}\]"
                     r"([\s\S]*?)\\end\{scope\}",src)
    assert len(parts)==4
    return src,parts


def source_orbits():
    src,parts=blocks()
    paths=[[tuple(map(float,p)) for p in XY.findall(m)]
           for m in PLOT.findall(parts[3])]
    return src,parts[3],paths


def matrix_multiply(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


class RaffoulFigure56SourceRound11(unittest.TestCase):
    def test_01_four_panels_preserved(self):
        self.assertEqual(len(blocks()[1]),4)

    def test_02_four_nonzero_levels_two_paths_each(self):
        _,_,paths=source_orbits()
        self.assertEqual(len(paths),8)
        levels={}
        for p in paths:
            self.assertEqual(len(p),13)
            levels[p[0][1]]=levels.get(p[0][1],0)+1
        self.assertEqual(levels,{-1.05:2,-.52:2,.52:2,1.05:2})

    def test_03_discrete_Jordan_map_for_every_consecutive_pair(self):
        _,_,paths=source_orbits()
        for p in paths:
            for (x,y),(X,Y) in zip(p,p[1:]):
                self.assertAlmostEqual(X,x+.12*y,delta=2e-5)
                self.assertAlmostEqual(Y,y,delta=1e-10)

    def test_04_all_upper_arrows_right_even_if_left_of_axis(self):
        _,_,paths=source_orbits()
        for p in paths:
            if p[0][1]>0:
                for (x,y),(X,Y) in zip(p,p[1:]):
                    self.assertGreater(X,x)
        self.assertTrue(any(p[0][0]<0 and p[0][1]>0 for p in paths))

    def test_05_all_lower_arrows_left_even_if_right_of_axis(self):
        _,_,paths=source_orbits()
        for p in paths:
            if p[0][1]<0:
                for (x,y),(X,Y) in zip(p,p[1:]):
                    self.assertLess(X,x)
        self.assertTrue(any(p[0][0]>0 and p[0][1]<0 for p in paths))

    def test_06_drawn_arrowheads_match_signed_shear(self):
        _,panel,_=source_orbits()
        arrows=[tuple(map(float,m)) for m in ARROWS.findall(panel)]
        self.assertEqual(len(arrows),8)
        for x,y,X,Y in arrows:
            self.assertEqual(y,Y)
            self.assertGreater((X-x)*y,0)

    def test_07_center_horizontal_line_fixed(self):
        _,panel,_=source_orbits()
        fixed=[tuple(map(float,m)) for m in
               re.findall(r"\\fill\[black\]\s*\((-?\d+\.\d+),(-?\d+\.\d+)\)\s*circle",panel)]
        self.assertEqual(len(fixed),9)
        self.assertTrue(all(y==0 for x,y in fixed))
        for x,y in fixed:self.assertEqual((x+.12*y,y),(x,y))

    def test_08_vertical_axis_not_fixed_except_origin(self):
        x,y=0.,.5
        self.assertNotEqual((x+.12*y,y),(x,y))
        self.assertEqual((0.,0.),(0.+.12*0,0.))

    def test_09_exact_Jordan_power_fractional(self):
        A=((Q(1),Q(3,25)),(Q(0),Q(1)))
        M=((Q(1),Q(0)),(Q(0),Q(1)))
        for n in range(30):
            self.assertEqual(M,((1,Q(3*n,25)),(0,1)))
            M=matrix_multiply(M,A)

    def test_10_unit_eigenvalue_does_not_imply_stability(self):
        eps=Q(1,100000)
        x,y=Q(0),eps
        for _ in range(500000):
            x+=Q(3,25)*y
        self.assertGreater(x,Q(1,2))
        self.assertEqual(y,eps)

    def test_11_no_source_inconsistent_diagonal_active_model(self):
        src,_,_=source_orbits()
        self.assertIn(r"\begin{pmatrix}1&0.12\\0&1\end{pmatrix}",src)
        self.assertIn("Jordan",src)
        self.assertIn("横轴",src)
        # Historical failures may be discussed explicitly in explanatory prose,
        # so do not reject the mere mention of a past model.
        self.assertNotIn(r"采用$A=\operatorname{diag}(1.25,1)$",src)

    def test_12_distinguish_figure57_stable_vertical_motion(self):
        other=FIG57.read_text(encoding="utf-8")
        self.assertIn("diag(1,0.6)",other)
        self.assertIn(r"(\xx,0.95)--(\xx,0.57)",other)
        self.assertAlmostEqual(.6*.95,.57)

    def test_13_jordan_proof_in_main_chapter(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("剪切",s)
        self.assertIn("w_1(n)=w_{10}+n\\gamma w_{20}",s)
        self.assertIn("Lyapunov不稳定",s)

    def test_14_source_p339_is_distinct_from_p341(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn("物理第339页",s)
        fig=PANEL.read_text(encoding="utf-8")
        self.assertIn("原书第339页",fig)
        self.assertIn("图5.7(a)",fig)

    def test_15_figure_files_and_report_referencing(self):
        s=(BOOK/"chapters/chapter-05-part-56.tex").read_text()
        self.assertEqual(s.count(r"\input{figures/raffoul-figure-5-6.tex}"),1)
        self.assertIn(r"\label{fig:raffoul-5-6}",PANEL.read_text())
        self.assertTrue(QA10.exists())

    def test_16_strict_source_arrows_straddle_vertical_axis(self):
        _,_,paths=source_orbits()
        up=[p for p in paths if p[0][1]>0]
        down=[p for p in paths if p[0][1]<0]
        self.assertTrue(any(p[0][0]<0 and p[-1][0]>0 for p in up))
        self.assertTrue(any(p[0][0]>0 and p[-1][0]<0 for p in down))


if __name__=="__main__":
    unittest.main(verbosity=2)
