#!/usr/bin/env python3
"""Kelley-Peterson 2nd edition scaffold QA: DOES NOT verify translated pages.

Source-absent project: validate only accessible GitHub TeX/file structure.
No theorem, exercise, original figure, translation fidelity or PDF success
may be inferred from these tests. Python standard library only.
"""
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
B=ROOT/"books/kelley-peterson-difference-equations-zh"
MAIN=B/"main.tex"
COVER=B/"cover-design.tex"
CLASS=B/"elegantbook.cls"


def read(file):return file.read_text(encoding="utf-8")


class KelleySecondEditionScaffoldQA(unittest.TestCase):
    def test_01_book_files_exist(self):
        for name in ("main.tex","cover-design.tex","elegantbook.cls",
                     "README.md","progress.md","quality-check.md"):
            self.assertTrue((B/name).is_file())

    def test_02_local_elegantbook_class(self):
        self.assertRegex(read(MAIN),r"\\documentclass\[.*\]\{elegantbook\}")
        self.assertIn("4.7",read(CLASS))

    def test_03_xelatex_source_and_cross_platform_fallback(self):
        source=read(MAIN)
        self.assertIn("% !TeX program = xelatex",source)
        self.assertIn(r"\IfFontExistsTF{Noto Serif CJK SC}",source)
        self.assertIn("FandolSong-Regular",source)
        self.assertIn("FandolHei-Regular",source)

    def test_04_cover_is_tikz_not_bitmap(self):
        source=read(COVER)
        self.assertIn(r"\begin{tikzpicture}",source)
        self.assertNotIn(r"\includegraphics",source)
        self.assertIn(r"\usetikzlibrary",read(MAIN))

    def test_05_cover_seed_is_explicit(self):
        self.assertIn(r"\newcommand{\CoverSeed}",read(MAIN))
        self.assertIn(r"\pgfmathsetseed{\CoverSeed}",read(COVER))

    def test_06_cover_style_choice_dependencies_are_available(self):
        cover=read(COVER)
        self.assertIn(r"\ifdefstring{\CoverStyle}{auto}",cover)
        self.assertRegex(read(CLASS),r"\\RequirePackage\{etoolbox\}")

    def test_07_cover_has_four_visual_modes(self):
        cover=read(COVER)
        self.assertIn(r"\ifcase\CoverChoice",cover)
        self.assertGreaterEqual(cover.count(r"\or"),3)
        self.assertIn(r"\fi",cover)

    def test_08_document_body_environment_balanced(self):
        main=read(MAIN)
        self.assertEqual(main.count(r"\begin{document}"),1)
        self.assertEqual(main.count(r"\end{document}"),1)
        self.assertLess(main.index(r"\begin{document}"),
                        main.index(r"\end{document}"))

    def test_09_frontmatter_TOC_mainmatter_order(self):
        s=read(MAIN)
        markers=[r"\frontmatter",r"\tableofcontents",r"\mainmatter"]
        self.assertEqual(sorted(s.index(m) for m in markers),
                         [s.index(m) for m in markers])

    def test_10_only_confirmed_cover_input(self):
        s=read(MAIN)
        actual=[m.group(1) for m in re.finditer(r"\\input\{([^}]+)\}",s)]
        self.assertEqual(actual,["cover-design.tex"])
        for item in actual:self.assertTrue((B/item).is_file())

    def test_11_no_unverified_book_chapters(self):
        self.assertEqual(list(B.rglob("chapters/*.tex")),[])
        self.assertFalse((B/"chapters").exists())

    def test_12_no_second_edition_original_in_book_folder(self):
        forbidden={".djvu",".djv",".pdf",".epub"}
        for f in B.rglob("*"):
            if f.is_file():self.assertNotIn(f.suffix.lower(),forbidden)

    def test_13_no_claim_Q1_Q2_source_verified(self):
        q=read(B/"quality-check.md")
        self.assertIn("0页",q)
        self.assertIn("Q1",q)
        self.assertIn("Q2",q)
        self.assertIn("未通过",q)

    def test_14_current_README_does_not_claim_readable_source(self):
        s=read(B/"README.md")
        self.assertIn("当前真实状态",s)
        self.assertIn("不能逐页校核",s)
        self.assertNotIn("DjVu源文件虽然在容器内存在",s)

    def test_15_book_identity_stays_distinct(self):
        s=read(MAIN)
        self.assertIn("Kelley, Allan C. Peterson",s)
        self.assertIn("第二版",s)
        self.assertNotIn("Raffoul",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
