#!/usr/bin/env python3
"""Round10: independent source-orientation checks and Ex5.39 Schur-boundary math.

Ref: Raffoul (2025) original physical PDF p339 (Figure 5.6(d)) and
Chapter5 Exercise 5.39.  This is focused mathematical/source regression,
not whole-book XeLaTeX or final nonlinear stability certification.
"""
import math
import re
import unittest
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1] / "books/raffoul-difference-equations-applications-zh"
ROOT = BOOK.parents[1]
FIG56 = BOOK / "figures/raffoul-figure-5-6.tex"
FIG57 = BOOK / "figures/raffoul-figure-5-7.tex"
QA539 = BOOK / "chapters/chapter-05-qa-solutions-30-39.tex"

PLOT = re.compile(r"\\draw\[[^\]]+\] plot coordinates \{([^}]+)\};")
XY = re.compile(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)")


def phase_d():
    s = FIG56.read_text(encoding="utf-8")
    blocks = re.findall(r"\\begin\{scope\}\[shift=\{\([^)]*\)\}\]"
                        r"([\s\S]*?)\\end\{scope\}", s)
    assert len(blocks) == 4, "Original Fig5.6 has four distinct panels"
    paths = [[tuple(map(float, v)) for v in XY.findall(m)]
             for m in PLOT.findall(blocks[3])]
    return s, paths


def critical(t):
    if not t > 1:
        raise ValueError("t must be greater than one")
    L = math.log(t)
    b = 1/L - 1/(t-1)
    a, r = 1-b, b*t
    s = r+a-1
    K = (1-a)*L/s
    p, q = 1+K, (1+s)*K
    return a, r, s, K, p, q


class Round10SourceAndBoundary(unittest.TestCase):
    def test_01_original_figure56d_upper_right_lower_left(self):
        # Original Raffoul source PDF p339: all upper arrows point right,
        # all lower arrows point left. The entire horizontal axis is fixed.
        _, paths = phase_d()
        self.assertEqual(len(paths), 8)
        for seq in paths:
            self.assertEqual(len(seq), 13)
            self.assertNotEqual(seq[0][1],0)
            self.assertEqual(seq[0][1],seq[-1][1])
            for (x,y),(X,Y) in zip(seq,seq[1:]):
                self.assertGreater((X-x)*y,0)

    def test_02_every_figure56d_step_is_exact_Jordan_shear(self):
        _, paths = phase_d()
        for seq in paths:
            for (x,y),(X,Y) in zip(seq,seq[1:]):
                self.assertAlmostEqual(X,x+.12*y,delta=2e-5)
                self.assertAlmostEqual(Y,y,delta=1e-8)

    def test_03_figure56d_has_four_moving_levels_and_fixed_axis(self):
        source, paths = phase_d()
        levels=sorted(set(seq[0][1] for seq in paths))
        self.assertEqual(levels,[-1.05,-.52,.52,1.05])
        for level in levels:
            same=[seq for seq in paths if seq[0][1]==level]
            self.assertEqual(len(same),2)
        self.assertIn("diag}(1,0.6)", FIG57.read_text())
        self.assertIn("0.12",source)
        self.assertNotIn(r"采用$A=\operatorname{diag}(1.25,1)$",source)

    def test_04_figure56d_equilibrium_line_is_horizontal(self):
        for x in (-1.1,0,1.1):
            self.assertEqual((x+.12*0,0),(x,0))
        self.assertNotEqual((0+.12*.5,.5),(0,.5))
        source=FIG56.read_text(encoding="utf-8")
        self.assertIn("横轴",source)
        self.assertIn("Jordan",source)
        self.assertNotIn("竖直轴",source)

    def test_05_figure57_stable_and_unstable_lines_are_distinct(self):
        # Source p341: axes are vertical movements toward/away from w1 axis.
        src=FIG57.read_text(encoding="utf-8")
        self.assertIn("diag(1,0.6)",src)
        self.assertIn("diag(1,1.5)",src)
        self.assertIn(r"(\xx,0.95)--(\xx,0.57)",src)
        self.assertIn(r"(\xx,0.40)--(\xx,0.60)",src)

    def test_06_border_family_has_admissible_positive_parameters(self):
        for t in (1.01,1.1,1.5,2,3,10,100):
            a,r,s,K,p,q=critical(t)
            self.assertGreater(a,.5)
            self.assertLess(a,1)
            self.assertGreater(r,0)
            self.assertGreater(s,0)
            self.assertGreater(K,0)

    def test_07_border_q_equals_one(self):
        for t in (1.01,1.1,1.5,2,3,10,100):
            a,r,s,K,p,q=critical(t)
            self.assertAlmostEqual(q,1,delta=5e-12)
            self.assertAlmostEqual(K,math.log(t)/(t-1),delta=5e-12)
            self.assertAlmostEqual(1+s,(t-1)/math.log(t),delta=5e-12)

    def test_08_border_complex_unit_eigenvalues(self):
        for t in (1.01,1.1,1.5,2,3,10,100):
            _,_,_,_,p,q=critical(t)
            self.assertTrue(1<p<2)
            self.assertLess(p*p-4*q,0)
            self.assertAlmostEqual(abs(complex(p/2,math.sqrt(4*q-p*p)/2)),1,delta=1e-12)

    def test_09_exact_t2_boundary_parameters(self):
        t=2
        a,r,s,K,p,q=critical(t)
        self.assertAlmostEqual(a,2-1/math.log(2),delta=1e-12)
        self.assertAlmostEqual(r,2*(1/math.log(2)-1),delta=1e-12)
        self.assertAlmostEqual(p,1+math.log(2),delta=1e-12)
        self.assertAlmostEqual(q,1,delta=1e-12)

    def test_10_schur_both_other_inequalities_strict(self):
        for t in (1.1,2,5,20):
            _,_,s,K,p,q=critical(t)
            self.assertGreater(1-p+q,0)
            self.assertGreater(1+p+q,0)
            self.assertAlmostEqual(1-p+q,s*K,delta=2e-12)

    def test_11_independent_finite_difference_jacobian(self):
        for t in (1.5,2,5):
            a,r,s,K,p,q=critical(t)
            d=1.3; L=math.log(t)
            u,v=L/(d*s),L/d
            def F(x,y):
                e=math.exp(-d*y)
                return (x*(a+r*e),r*x*(1-e))
            e=1e-6
            Fu=[(F(u+e,v)[i]-F(u-e,v)[i])/(2*e) for i in (0,1)]
            Fv=[(F(u,v+e)[i]-F(u,v-e)[i])/(2*e) for i in (0,1)]
            self.assertAlmostEqual(Fu[0],1,delta=2e-8)
            self.assertAlmostEqual(Fu[1],s,delta=2e-8)
            self.assertAlmostEqual(Fv[0],-K,delta=2e-8)
            self.assertAlmostEqual(Fv[1],K,delta=2e-8)

    def test_12_positive_coexistence_point_is_actual_fixed_point(self):
        for t in (1.5,2,5):
            a,r,s,K,p,q=critical(t)
            d=.8;L=math.log(t);u=L/(d*s);v=L/d
            ue=u*(a+r*math.exp(-d*v))
            ve=r*u*(1-math.exp(-d*v))
            self.assertAlmostEqual(ue,u,delta=2e-12)
            self.assertAlmostEqual(ve,v,delta=2e-12)

    def test_13_border_existence_does_not_claim_AS(self):
        source=QA539.read_text(encoding="utf-8")
        self.assertIn("G'(h)",source)
        self.assertIn("Neimark--Sacker",source)
        self.assertIn("不冒称",source)

    def test_14_workflow_uses_module_unittest_not_direct_execution(self):
        yaml=(ROOT/".github/workflows/raffoul-strict-qa.yml").read_text(encoding="utf-8")
        self.assertIn("python3 -m unittest -v",yaml)
        # The prior import issue only affected optional direct invocation,
        # so it must NOT be misreported as the reason zero-runner Actions fails.
        self.assertIn("scripts/test_raffoul_figures_round9.py",yaml)


if __name__=="__main__":
    unittest.main(verbosity=2)
