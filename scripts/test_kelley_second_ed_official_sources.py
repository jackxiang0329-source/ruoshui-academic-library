#!/usr/bin/env python3
"""Kelley-Peterson second edition, round21 AUTHORITY/METADATA provenance QA.

These are structural and official-source-registry checks ONLY. No readable
second-edition body page, exercise, proof or figure is certified here.
No requests/network needed, because public sources are tracked as URLs.
"""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
BOOK=ROOT/"books/kelley-peterson-difference-equations-zh"
SOURCE=BOOK/"qa/2026-11-22-official-second-ed-sources-round21.md"
MAIN=BOOK/"main.tex"


class KelleyRound21OfficialSourceAudit(unittest.TestCase):
    def test_01_source_registry_exists(self):
        self.assertTrue(SOURCE.is_file())

    def test_02_exact_english_title(self):
        self.assertIn("Difference Equations: An Introduction with Applications",
                      SOURCE.read_text(encoding="utf-8"))

    def test_03_source_registry_identifies_second_edition(self):
        self.assertIn("第二版",SOURCE.read_text(encoding="utf-8"))

    def test_04_publishers_authoritative_url(self):
        self.assertIn("https://shop.elsevier.com/books/difference-equations/kelley/",
                      SOURCE.read_text(encoding="utf-8"))

    def test_05_official_author_homepage(self):
        self.assertIn("https://www.math.unl.edu/~apeterson1/",
                      SOURCE.read_text(encoding="utf-8"))

    def test_06_official_sample_entrypoint_not_claimed_examined(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("sample_kp.html",s)
        self.assertIn("尚未取得可逐页查看的样章PDF",s)

    def test_07_book_matches_both_authors(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("Walter G. Kelley",s)
        self.assertIn("Allan C. Peterson",s)

    def test_08_print_isbn_10_13(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("012403330X",s)
        self.assertIn("9780124033306",s)

    def test_09_linked_author_resources_are_separate(self):
        s=SOURCE.read_text(encoding="utf-8")
        for word in ("Errata", "important Correction",
                     "Additional Exercises and Answers"):
            self.assertIn(word,s)

    def test_10_no_unknown_errata_entries_fabricated(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("具体文件内容",s)
        self.assertIn("尚未读取",s)

    def test_11_source_math_coverage_stays_zero(self):
        s=SOURCE.read_text(encoding="utf-8")
        for phrase in ("0页","0题","0图"):
            self.assertIn(phrase,s)

    def test_12_main_remains_without_unchecked_book_contents(self):
        main=MAIN.read_text(encoding="utf-8")
        self.assertIn(r"\newcommand{\BookEnglishTitle}{Difference Equations: An Introduction with Applications}",main)
        self.assertIn("尚未核验原书页面",main)
        self.assertNotIn(r"\input{chapters/",main)


if __name__=="__main__":
    unittest.main(verbosity=2)
