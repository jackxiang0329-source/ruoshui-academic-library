#!/usr/bin/env python3
"""Regression tests for report-only build skipping and manual selection."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from select_changed_books import choose_changed_books, choose_manual_book, discover_books


class ChangedBookSelectorTests(unittest.TestCase):
    def setUp(self):
        self.books = ["cornucopia-quadrilaterals-zh", "math-made-visual-cn"]

    def test_reports_do_not_rebuild_books(self):
        self.assertEqual(choose_changed_books([
            "books/math-made-visual-cn/progress.md",
            "books/cornucopia-quadrilaterals-zh/quality-check.md",
            "docs/translation-workflow.md",
            "AGENTS.md",
        ], self.books), [])

    def test_tex_and_image_rebuild_only_affected_book(self):
        self.assertEqual(choose_changed_books([
            "books/math-made-visual-cn/chapters/ch07.tex",
            "books/math-made-visual-cn/figures/fig-071.png",
        ], self.books), ["math-made-visual-cn"])

    def test_class_and_figure_restore_script(self):
        self.assertEqual(choose_changed_books([
            "books/cornucopia-quadrilaterals-zh/elegantbook.cls",
            "books/math-made-visual-cn/restore_figures.sh",
        ], self.books), self.books)

    def test_shared_workflow_rebuilds_all(self):
        self.assertEqual(choose_changed_books(
            ["scripts/select_changed_books.py"], self.books
        ), self.books)

    def test_dedicated_mooculus_is_not_selected(self):
        self.assertEqual(choose_changed_books(
            ["books/mooculus-calculus-zh/main.tex"], self.books
        ), [])

    def test_pending_legacy_books_never_enter_pdf_release_matrix(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("reviewed-book", "pending-book"):
                book = root / "books" / name
                book.mkdir(parents=True)
                (book / "main.tex").write_text("test", encoding="utf-8")
            (root / "books" / "pending-book" / ".migration-pending").write_text(
                "not reviewed", encoding="utf-8"
            )
            available = discover_books(root)
            self.assertEqual(available, ["reviewed-book"])
            self.assertEqual(choose_manual_book("all", available), ["reviewed-book"])
            with self.assertRaises(ValueError):
                choose_manual_book("pending-book", available)
            self.assertEqual(choose_changed_books(
                ["books/pending-book/main.tex", "books/reviewed-book/main.tex"],
                available,
            ), ["reviewed-book"])

    def test_manual_targeted_build(self):
        self.assertEqual(choose_manual_book(
            "math-made-visual-cn", self.books
        ), ["math-made-visual-cn"])
        self.assertEqual(choose_manual_book("all", self.books), self.books)
        with self.assertRaises(ValueError):
            choose_manual_book("unknown-project", self.books)


if __name__ == "__main__":
    unittest.main()
