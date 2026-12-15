#!/usr/bin/env python3
"""Regression tests for the all-books main.tex reference guard."""
import tempfile
import unittest
from pathlib import Path
from verify_book_entrypoints import check_book, uncomment, check_markdown_links


class MainInputGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.book = Path(self.temp.name) / "example"
        (self.book / "chapters").mkdir(parents=True)
        (self.book / "chapters" / "part.tex").write_text("body", encoding="utf-8")

    def write(self, text):
        (self.book / "main.tex").write_text(text, encoding="utf-8")

    def test_found(self):
        self.write("\\input{chapters/part}\n\\include{chapters/part.tex}")
        self.assertEqual(check_book(self.book), (2, 0, []))

    def test_comments(self):
        self.write("% \\input{missing}\n\\% literal \\input{chapters/part} % \\include{missing}")
        self.assertEqual(check_book(self.book), (1, 0, []))
        self.assertNotIn("missing", uncomment("% missing\nvisible"))

    def test_macro_argument(self):
        self.write("\\newcommand{\\loadchapter}[1]{\\input{#1}}\n\\input{chapters/part}")
        self.assertEqual(check_book(self.book), (1, 1, []))

    def test_tapas_literal_input(self):
        self.write("\\newcommand{\\TapaInput}[1]{\\input{#1}}\n"
                   "\\TapaInput{chapters/part.tex}")
        self.assertEqual(check_book(self.book), (1, 1, []))

    def test_tapas_missing_part(self):
        self.write("\\TapaInput{chapters/deleted.tex}")
        self.assertIn("missing input", check_book(self.book)[2][0])

    def test_tapas_ignored_in_comment(self):
        self.write("% \\TapaInput{chapters/deleted.tex}\n"
                   "\\TapaInput{chapters/part}")
        self.assertEqual(check_book(self.book), (1, 0, []))

    def test_missing_input(self):
        self.write("\\input{chapters/not-present}")
        self.assertIn("missing input", check_book(self.book)[2][0])

    def test_unsafe_path(self):
        self.write("\\input{../escape}")
        self.assertIn("unsafe input", check_book(self.book)[2][0])

    def test_missing_main(self):
        self.assertIn("main.tex missing", check_book(self.book)[2][0])


    def test_markdown_relative_navigation(self):
        qa = self.book / "qa"
        qa.mkdir()
        (self.book / "README.md").write_text("# Book\n", encoding="utf-8")
        (self.book / "术语.md").write_text("# Terms\n", encoding="utf-8")
        (qa / "audit.md").write_text(
            "[intro](../README.md#intro)\n"
            "[terms](../%E6%9C%AF%E8%AF%AD.md)\n"
            "[external](https://example.com/guide.md)\n",
            encoding="utf-8",
        )
        self.assertEqual(check_markdown_links(self.book), [])

    def test_markdown_broken_link_fails(self):
        (self.book / "README.md").write_text(
            "[obsolete report](qa/deleted.md)", encoding="utf-8")
        failures = check_markdown_links(self.book)
        self.assertEqual(len(failures), 1)
        self.assertIn("qa/deleted.md", failures[0])

    def test_markdown_fenced_code_not_a_link(self):
        (self.book / "README.md").write_text(
            "```markdown\n"
            "[example](qa/deleted.md)\n"
            "```\n"
            "[real](README.md)\n",
            encoding="utf-8",
        )
        self.assertEqual(check_markdown_links(self.book), [])

    def test_legacy_import_links_untouched(self):
        (self.book / ".migration-pending").write_text("review pending")
        (self.book / "README.md").write_text(
            "[historical](missing.md)", encoding="utf-8")
        self.assertEqual(check_markdown_links(self.book), [])


    def test_markdown_reference_target_exists(self):
        qa = self.book / "qa"
        qa.mkdir()
        (qa / "archive.md").write_text("# Round 1", encoding="utf-8")
        (self.book / "README.md").write_text(
            "[audit][review]\n[review]: qa/archive.md#round-1\n",
            encoding="utf-8",
        )
        self.assertEqual(check_markdown_links(self.book), [])

    def test_markdown_reference_broken_link_fails(self):
        (self.book / "README.md").write_text(
            "[old][retired]\n[retired]: <qa/removed.md#old-round> \"archive\"\n",
            encoding="utf-8",
        )
        failures = check_markdown_links(self.book)
        self.assertEqual(len(failures), 1)
        self.assertIn("qa/removed.md", failures[0])

    def test_markdown_reference_in_fenced_code_ignored(self):
        (self.book / "README.md").write_text(
            "~~~markdown\n[example]: qa/removed.md\n~~~\n",
            encoding="utf-8",
        )
        self.assertEqual(check_markdown_links(self.book), [])


    def test_markdown_link_with_title(self):
        (self.book / "README.md").write_text(
            '[old](qa/deleted.md "Old QA report")',
            encoding="utf-8",
        )
        failures = check_markdown_links(self.book)
        self.assertEqual(len(failures), 1)
        self.assertIn("qa/deleted.md", failures[0])

    def test_markdown_angle_bracket_target(self):
        (self.book / "README.md").write_text(
            '[report](<qa/deleted.md#old> "Removed QA report")',
            encoding="utf-8",
        )
        failures = check_markdown_links(self.book)
        self.assertEqual(len(failures), 1)
        self.assertIn("qa/deleted.md", failures[0])

    def test_markdown_titled_links_with_valid_targets(self):
        (self.book / "README.md").write_text(
            '[home](README.md "Home")\n'
            "[again](<README.md> 'Another title')\n"
            "[external](https://example.com/guide.md \"External\")\n",
            encoding="utf-8",
        )
        self.assertEqual(check_markdown_links(self.book), [])


if __name__ == "__main__":
    unittest.main()
