#!/usr/bin/env python3
"""Raffoul 2025 source Figures 2.4, 5.1--5.3: deterministic math and TeX QA.

This checks repository data versus generator, published TikZ cobweb
coordinates versus the recurrence, and the exact r=4 exceptional orbit.
It does not replace visual comparison of a rendered full-book PDF.
"""
import math
import re
import unittest
from pathlib import Path
import sys

# GitHub workflow invokes this script directly: python3 scripts/test_....py.
# In that mode sys.path[0] is scripts/, not the repository root.
# Ensure the same imports work under direct execution and unittest discovery.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.generate_raffoul_bifurcation import build, EXPECTED_ROWS
BOOK = ROOT / "books/raffoul-difference-equations-applications-zh"
FIG = BOOK / "figures"


def read(name):
    return (FIG / name).read_text(encoding="utf-8")


def steps(source, selector):
    lines=[line for line in source.splitlines() if line.startswith(selector)]
    parsed=[]
    for line in lines:
        triples=re.findall(r"\((\d+\.\d+),(\d+\.\d+)\)", line)
        assert len(triples)==3, line
        parsed.append([(float(x),float(y)) for x,y in triples])
    return parsed


def check_cobweb(testcase, triples, rate=None, cosine=False, start=.2):
    x=start
    for n,((a,b),(c,d),(e,f)) in enumerate(triples):
        y=math.cos(x) if cosine else rate*x*(1-x)
        testcase.assertAlmostEqual(a,x,delta=1e-6)
        testcase.assertAlmostEqual(b,0 if n==0 else x,delta=1e-6)
        testcase.assertAlmostEqual(c,x,delta=1e-6)
        testcase.assertAlmostEqual(d,y,delta=1e-6)
        testcase.assertAlmostEqual(e,y,delta=1e-6)
        testcase.assertAlmostEqual(f,y,delta=1e-6)
        x=y


class RaffoulSourceFiguresRound9(unittest.TestCase):
    def test_201_figure24_data_exact_reproducibility(self):
        self.assertEqual(read("raffoul-figure-2-4.dat"),build())

    def test_202_figure24_valid_counts_and_bounded_domain(self):
        lines=read("raffoul-figure-2-4.dat").splitlines()
        self.assertEqual(lines[0],"r x")
        self.assertEqual(len(lines)-1,EXPECTED_ROWS)
        self.assertLessEqual(EXPECTED_ROWS,3000) # XeLaTeX softpath capacity
        for line in lines[1:]:
            r,x=map(float,line.split())
            self.assertGreaterEqual(r,1)
            self.assertLess(r,4)
            self.assertTrue(0<=x<=1)

    def test_203_r4_original_caption_exception_exact(self):
        x=.5
        x=4*x*(1-x);self.assertEqual(x,1)
        x=4*x*(1-x);self.assertEqual(x,0)
        for _ in range(10):x=4*x*(1-x);self.assertEqual(x,0)

    def test_204_period_doubling_regime_3point2(self):
        x=.5;r=3.2
        for _ in range(1300):x=r*x*(1-x)
        y=r*x*(1-x);z=r*y*(1-y)
        self.assertAlmostEqual(x,z,delta=1e-10)
        self.assertGreater(abs(x-y),.1)

    def test_205_period_one_regime_2point5(self):
        x=.5
        for _ in range(1300):x=2.5*x*(1-x)
        self.assertAlmostEqual(x,1-1/2.5,delta=1e-12)

    def test_206_plot24_is_active_tex_and_annotated(self):
        body=(BOOK/"chapters/chapter-02-part-21-logistic-cont.tex").read_text()
        self.assertIn("\\input{figures/raffoul-figure-2-4.tex}",body)
        self.assertIn("figures/raffoul-figure-2-4.dat",read("raffoul-figure-2-4.tex"))
        self.assertIn("r=4",read("raffoul-figure-2-4.tex"))
        self.assertIn("\\usepackage{pgfplots}",(BOOK/"main.tex").read_text())

    def test_207_figure51_exact_logistic_cobweb(self):
        source=read("raffoul-figure-5-1.tex")
        cobweb=steps(source,r"\draw[red!80!black,line width=0.45pt]")
        self.assertEqual(len(cobweb),11)
        check_cobweb(self,cobweb,rate=2,start=.065)

    def test_208_figure52_3point2(self):
        source=read("raffoul-figure-5-2.tex")
        entries=steps(source,r"\draw[red!80!black,line width=0.25pt,opacity=0.65]")
        self.assertEqual(len(entries),126)
        check_cobweb(self,entries[:42],rate=3.2,start=.2)

    def test_209_figure52_3point8(self):
        entries=steps(read("raffoul-figure-5-2.tex"),r"\draw[red!80!black,line width=0.25pt,opacity=0.65]")
        check_cobweb(self,entries[42:84],rate=3.8,start=.2)

    def test_210_figure52_3point9(self):
        entries=steps(read("raffoul-figure-5-2.tex"),r"\draw[red!80!black,line width=0.25pt,opacity=0.65]")
        check_cobweb(self,entries[84:],rate=3.9,start=.2)

    def test_211_figure53_cosine_uses_radians(self):
        source=read("raffoul-figure-5-3.tex")
        entries=steps(source,r"\draw[blue!75!black,line width=0.45pt]")
        self.assertEqual(len(entries),12)
        check_cobweb(self,entries,cosine=True,start=.2)
        self.assertIn("cos(deg(\\x))",source)

    def test_212_cobweb_files_are_linked_outside_example_float(self):
        chapter=(BOOK/"chapters/chapter-05.tex").read_text()
        for n in ("5-1","5-2","5-3"):
            self.assertEqual(chapter.count(r"\input{figures/raffoul-figure-"+n+".tex}"),1)

    def test_213_global_data_header_no_uncontrolled_randomness(self):
        data=read("raffoul-figure-2-4.dat")
        self.assertTrue(data.startswith("r x\n"))
        self.assertEqual(data.count("\n"),EXPECTED_ROWS+1)
        source=(ROOT/"scripts/generate_raffoul_bifurcation.py").read_text()
        self.assertIn("BURN_IN = 1300",source)
        self.assertNotIn("random.",source)


    def test_214_original_figure2_caption_counters_and_labels(self):
        chapter2=(BOOK/"chapters/chapter-02.tex").read_text()
        chapter21=(BOOK/"chapters/chapter-02-part-21-logistic.tex").read_text()
        bodies=[chapter2,chapter21]+[read("raffoul-figure-2-"+str(n)+".tex") for n in range(3,7)]
        for n,source in enumerate(bodies,1):
            self.assertIn(r"\caption{",source)
            self.assertIn("fig:raffoul-2-"+str(n),source)
        self.assertNotIn(r"\caption{图 2.1：",chapter2)
        self.assertNotIn(r"\caption{图2.2：",chapter21)

    def test_215_figure2_6_rational_and_figure5_source_order(self):
        source=read("raffoul-figure-2-6.tex")
        self.assertIn("3.7/(1+0.9*",source)
        self.assertNotIn("exp(",source)
        chapter=(BOOK/"chapters/chapter-05.tex").read_text()
        offsets=[chapter.index(r"\input{figures/raffoul-figure-5-"+str(n)+".tex}")
                 for n in (1,2,3)]
        self.assertEqual(offsets,sorted(offsets))


    def test_216_exact_second_period_doubling_threshold(self):
        r=1+math.sqrt(6)
        xplus=(r+1+math.sqrt((r-3)*(r+1)))/(2*r)
        xminus=(r+1-math.sqrt((r-3)*(r+1)))/(2*r)
        self.assertAlmostEqual(r*xplus*(1-xplus),xminus,delta=1e-12)
        self.assertAlmostEqual(r*xminus*(1-xminus),xplus,delta=1e-12)
        multiplier=r*(1-2*xplus)*r*(1-2*xminus)
        self.assertAlmostEqual(multiplier,-r*r+2*r+4,delta=1e-12)
        self.assertAlmostEqual(multiplier,-1,delta=1e-12)


if __name__=="__main__":
    unittest.main(verbosity=2)
