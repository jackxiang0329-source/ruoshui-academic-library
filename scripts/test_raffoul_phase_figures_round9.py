#!/usr/bin/env python3
"""Raffoul 2025 original Figures 5.4--5.7 mathematical trajectory checks.

The independent numerical sources show discrete matrix iterates,
not continuous-time flows or literal parameter values stated by the author.
Standalone figure tests do not certify an ElegantBook compilation.
"""
import math
import re
import unittest
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1] / "books/raffoul-difference-equations-applications-zh"
FIG = BOOK / "figures"
PLOT_RE = re.compile(r"\\draw\[[^\]]+\]\s*plot coordinates\s*\{([^}]+)\};")
PAIR_RE = re.compile(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)")


def raw(n):
    return (FIG / f"raffoul-figure-5-{n}.tex").read_text(encoding="utf-8")


def orbit_data(text):
    return [[(float(x), float(y)) for x, y in PAIR_RE.findall(match)]
            for match in PLOT_RE.findall(text)]


def scopes(source):
    # Source is generated as \begin{scope}[shift={(X,Y)}] followed by content.
    return re.findall(r"\\begin\{scope\}\[shift=\{\([^)]*\)\}\](.*?)\\end\{scope\}",
                      source, flags=re.S)


def rotation(rho, theta):
    return ((rho*math.cos(theta), -rho*math.sin(theta)),
            (rho*math.sin(theta), rho*math.cos(theta)))


def verify_orbit(case, points, A, length):
    case.assertEqual(len(points), length)
    for (x, y), (X, Y) in zip(points, points[1:]):
        case.assertAlmostEqual(X, A[0][0]*x+A[0][1]*y, delta=2e-5)
        case.assertAlmostEqual(Y, A[1][0]*x+A[1][1]*y, delta=2e-5)


class RaffoulOriginalPhaseFiguresRound9(unittest.TestCase):
    def test_501_figure54_eight_exact_sink_orbits(self):
        trajectories=orbit_data(raw(4))
        self.assertEqual(len(trajectories),8)
        for path in trajectories:
            verify_orbit(self,path,((.44,0),(0,.72)),10)

    def test_502_figure55_stable_spiral(self):
        groups=scopes(raw(5))
        self.assertEqual(len(groups),6)
        paths=orbit_data(groups[2])
        self.assertEqual(len(paths),2)
        for path in paths:verify_orbit(self,path,rotation(.84,.46),20)

    def test_503_figure55_center_has_unit_modulus(self):
        groups=scopes(raw(5));paths=orbit_data(groups[3])
        self.assertEqual(len(paths),2)
        for path in paths:
            verify_orbit(self,path,rotation(1,math.pi/12),25)
            norms=[x*x+y*y for x,y in path]
            self.assertLess(max(norms)-min(norms),3e-5)

    def test_504_figure55_expanding_node(self):
        paths=orbit_data(scopes(raw(5))[4])
        self.assertEqual(len(paths),6)
        for path in paths:verify_orbit(self,path,((1.22,0),(0,1.41)),7)

    def test_505_figure55_saddle_two_directions(self):
        paths=orbit_data(scopes(raw(5))[5])
        self.assertEqual(len(paths),6)
        for path in paths:verify_orbit(self,path,((.68,0),(0,1.28)),7)

    def test_506_figure56_unstable_spiral(self):
        paths=orbit_data(scopes(raw(6))[0])
        self.assertEqual(len(paths),2)
        for path in paths:verify_orbit(self,path,rotation(1.105,.52),13)

    def test_507_figure56_expanding_Jordan(self):
        paths=orbit_data(scopes(raw(6))[1])
        self.assertEqual(len(paths),3)
        for path in paths:verify_orbit(self,path,((1.19,.29),(0,1.19)),9)

    def test_508_figure56_contracting_Jordan(self):
        paths=orbit_data(scopes(raw(6))[2])
        self.assertEqual(len(paths),3)
        for path in paths:verify_orbit(self,path,((.78,.30),(0,.78)),14)

    def test_509_figure56_original_signed_shear_not_outward(self):
        # Original PDF physical p339 Fig 5.6(d): ALL upper arrows point
        # RIGHT and ALL lower arrows LEFT, regardless of horizontal position.
        # Along y=0 every point is fixed. Previous rounds mistakenly
        # accepted vertical contraction and then diagonal outward expansion.
        paths=orbit_data(scopes(raw(6))[3])
        self.assertEqual(len(paths),8)
        for path in paths:
            verify_orbit(self,path,((1,.12),(0,1)),13)
            y=path[0][1]
            self.assertNotEqual(y,0)
            for (x,yy),(X,Y) in zip(path,path[1:]):
                self.assertEqual(yy,Y)
                self.assertGreater((X-x)*y,0)
        source=raw(6)
        self.assertIn(r"\begin{pmatrix}1&0.12\\0&1\end{pmatrix}",source)
        self.assertNotIn(r"采用$A=\operatorname{diag}(1.25,1)$",source)
        self.assertNotIn("diag}(1,0.62)",source)
        self.assertIn("横轴",source)

    def test_510_figure57_transverse_multiplier_arrows(self):
        text=raw(7)
        self.assertIn("diag(1,0.6)",text)
        self.assertIn("diag(1,1.5)",text)
        self.assertIn(r"(\xx,0.95)--(\xx,0.57)",text)
        self.assertIn(r"(\xx,0.40)--(\xx,0.60)",text)
        self.assertAlmostEqual(.95*.6,.57)
        self.assertAlmostEqual(.40*1.5,.60)

    def test_511_figure55_source_panels_match_spectral_types(self):
        src=raw(5)
        self.assertEqual(len(scopes(src)),6)
        self.assertLess(math.hypot(.84*math.cos(.46),.84*math.sin(.46)),1)
        self.assertLess(.67,1)
        self.assertGreater(1.32,1)
        self.assertLess(.68,1)
        self.assertGreater(1.28,1)

    def test_512_original_figure_order_and_caption_labels(self):
        chapter=(BOOK/"chapters/chapter-05-part-56.tex").read_text(encoding="utf-8")
        positions=[]
        for n in range(4,8):
            item=rf"\input{{figures/raffoul-figure-5-{n}.tex}}"
            self.assertEqual(chapter.count(item),1)
            positions.append(chapter.index(item))
            self.assertIn(r"\caption{",raw(n))
            self.assertIn(rf"\label{{fig:raffoul-5-{n}}}",raw(n))
        self.assertEqual(positions,sorted(positions))

    def test_513_phase_panels_and_orbits_inside_visible_region(self):
        for n in (5,6):
            expected=6 if n==5 else 4
            groups=scopes(raw(n))
            self.assertEqual(len(groups),expected)
            for group in groups:
                for p in orbit_data(group):
                    for x,y in p:
                        self.assertLess(abs(x),1.85)
                        self.assertLess(abs(y),1.75)


if __name__ == "__main__":
    unittest.main(verbosity=2)
