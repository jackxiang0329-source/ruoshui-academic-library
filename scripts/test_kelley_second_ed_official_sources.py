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
SOURCE24=BOOK/"qa/2026-11-22-strict-qa-round24.md"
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


    def test_13_corrected_elsevier_date(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("2000-05-05",s)

    def test_14_prior_2000_06_16_claim_explicitly_retracted(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("2000-06-16",s)
        self.assertIn("故更正为",s)

    def test_15_same_author_wrong_book_errata_is_disqualified(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("ErrataKPDEbook/LatestBookCorrectionsKP.pdf",s)
        self.assertIn("The Theory of Differential Equations",s)
        self.assertIn("绝不是",s)

    def test_16_wrong_book_is_not_our_book(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("Difference Equations: An Introduction with Applications",s)
        self.assertIn("The Theory of Differential Equations",s)
        self.assertNotEqual("Difference Equations: An Introduction with Applications",
                            "The Theory of Differential Equations")

    def test_17_source_sample_search_index_not_pdf_page(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("sample_kp.html",s)
        self.assertIn("不是已打开并逐页核对",s)

    def test_18_author_attachments_still_unread(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("尚未成功取得三份链接所指文件的实际内容",s)

    def test_19_math_q1_q2_q3_not_increased(self):
        s=SOURCE.read_text(encoding="utf-8")
        for marker in ("Q1 **0页**","Q2 **0题**","Q3 **0图**"):
            self.assertIn(marker,s)

    def test_20_fidelity_requires_real_attached_edition(self):
        s=SOURCE.read_text(encoding="utf-8")
        self.assertIn("同版原件版权页",s)
        self.assertIn("原始目标URL",s)


    def test_21_visual_pdf_rejection_report_exists(self):
        self.assertTrue(SOURCE24.is_file())

    def test_22_rejected_author_sample_pdf_is_explicit(self):
        s=SOURCE24.read_text(encoding="utf-8")
        self.assertIn("https://www.math.unl.edu/~apeterson1/sample_book.pdf",s)

    def test_23_rejected_sample_is_wrong_title(self):
        s=SOURCE24.read_text(encoding="utf-8")
        self.assertIn("Dynamic Equations on Time Scales",s)
        self.assertIn("Difference Equations: An Introduction with Applications",s)

    def test_24_rejected_sample_is_wrong_author_pair(self):
        s=SOURCE24.read_text(encoding="utf-8")
        self.assertIn("Martin Bohner",s)
        self.assertIn("Allan Peterson",s)
        self.assertIn("Walter G. Kelley",s)

    def test_25_rejection_has_visual_title_page_evidence(self):
        s=SOURCE24.read_text(encoding="utf-8")
        self.assertIn("首页",s)
        self.assertIn("截图检查",s)
        self.assertIn("物理第1页",s)

    def test_26_caution_against_false_second_edition_page_claims(self):
        s=SOURCE24.read_text(encoding="utf-8")
        for mark in ("0页","0道","0张"):
            self.assertIn(mark,s)
        self.assertIn("不能将同目录的sample_book.pdf误当其后续链接",s)


if __name__=="__main__":
    unittest.main(verbosity=2)
