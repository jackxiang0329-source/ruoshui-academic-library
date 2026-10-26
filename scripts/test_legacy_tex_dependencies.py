#!/usr/bin/env python3
"""Unit tests for the non-publishing legacy TeX dependency auditor."""
import tempfile
import unittest
from pathlib import Path

from audit_legacy_tex_dependencies import audit, audit_book, uncomment


class LegacyTexDependencyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / "books" / "fixture-book"
        (self.project / "chapters").mkdir(parents=True)
        (self.project / "figures").mkdir()
        (self.project / ".migration-pending").write_text("pending", encoding="utf-8")

    def write(self, name: str, content: str):
        target = self.project / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def test_recursive_inputs_and_images(self):
        self.write("main.tex", r"""
\documentclass{elegantbook}
\usepackage{graphicx,amsmath}
\graphicspath{{figures/}}
\input{chapters/one}
""")
        self.write("chapters/one.tex", r"\includegraphics[width=.9\textwidth]{diagram}")
        (self.project / "figures/diagram.png").write_bytes(b"example")
        result = audit_book(self.project)
        self.assertEqual(result["scanned_tex_files"], 2)
        self.assertEqual(result["resolved_refs"], 2)
        self.assertEqual(result["blocking_count"], 0)
        self.assertEqual(result["classes"], ["elegantbook"])
        self.assertEqual(result["packages"], ["graphicx", "amsmath"])

    def test_comment_and_escaped_percent(self):
        self.assertEqual(uncomment(r"\input{present} % \input{missing}"),
                         r"\input{present} ")
        self.assertEqual(uncomment(r"\% literal"), r"\% literal")
        self.write("main.tex", r"\input{present} % \input{missing}" + "\n")
        self.write("present.tex", "body")
        self.assertEqual(audit_book(self.project)["blocking_count"], 0)

    def test_missing_literal_path_is_reported(self):
        self.write("main.tex", r"\input{chapters/absent}")
        item = audit_book(self.project)
        self.assertEqual(item["blocking_count"], 1)
        self.assertEqual(item["missing"][0]["target"], "chapters/absent")
        self.assertEqual(item["missing"][0]["line"], 1)

    def test_dynamic_reference_not_falsely_marked_missing(self):
        self.write("main.tex", r"\input{\chapname}")
        result = audit_book(self.project)
        self.assertEqual(result["blocking_count"], 0)
        self.assertEqual(len(result["dynamic"]), 1)

    def test_missing_cover_is_advisory_not_compilation_proof(self):
        self.write("main.tex", r"\cover{missing.jpg}")
        result = audit_book(self.project)
        self.assertEqual(result["blocking_count"], 0)
        self.assertEqual(result["missing_count"], 1)
        self.assertTrue(result["missing"][0]["advisory"])

    def test_released_book_is_blocked(self):
        self.write("main.tex", "plain text")
        (self.project / ".migration-pending").unlink()
        result = audit_book(self.project)
        self.assertFalse(result["publication_gate_present"])
        self.assertEqual(result["blocking_count"], 1)

    def test_relative_directory_hint(self):
        self.write("main.tex", r"\def\input@path{{chapters/}}\input{one}")
        self.write("chapters/one.tex", "No other resources.")
        result = audit_book(self.project)
        self.assertEqual(result["blocking_count"], 0)
        self.assertEqual(result["scanned_tex_files"], 2)

    def test_newfontfamily_captures_font_not_command(self):
        self.write("main.tex", r"""
\documentclass{elegantbook}
\newfontfamily{\cyrillicfont}{Times New Roman}
\newfontfamily\secondaryfont{Liberation Serif}
""")
        result = audit_book(self.project)
        self.assertIn("Times New Roman", result["fonts"])
        self.assertIn("Liberation Serif", result["fonts"])
        self.assertNotIn(r"\cyrillicfont", result["fonts"])
        self.assertEqual(len(result["portability_warnings"]), 1)
        self.assertEqual(result["portability_warnings"][0]["value"], "Times New Roman")

    def test_windows_font_warning_is_not_a_blocking_failure(self):
        self.write("main.tex", r"""
\documentclass{ctexbook}
\setmainfont{Times New Roman}
\input{chapters/one}
""")
        self.write("chapters/one.tex", "Plain chapter text.")
        result = audit_book(self.project)
        self.assertEqual(result["blocking_count"], 0)
        self.assertEqual(len(result["portability_warnings"]), 1)

    def test_custom_page_format_is_reported_not_forced_to_a4(self):
        self.write("main.tex", r"""
\documentclass{ctexbook}
\usepackage[paperwidth=170mm,paperheight=240mm]{geometry}
""")
        result = audit_book(self.project)
        self.assertIn("custom-paper", result["page_format_hints"])
        self.assertNotIn("a4paper", result["page_format_hints"])
        report = audit(self.root, {"books": [{"target": "books/fixture-book"}]})
        self.assertEqual(report["summary"]["books_with_custom_page_size"], 1)

    def test_a4_detection(self):
        self.write("main.tex", r"\documentclass[a4paper]{article}")
        result = audit_book(self.project)
        self.assertIn("a4paper", result["page_format_hints"])

    def test_tex_reference_with_numeric_suffix_still_adds_tex_extension(self):
        self.write("main.tex", r"\input{chapters/section.1}")
        self.write("chapters/section.1.tex", "text")
        item = audit_book(self.project)
        self.assertEqual(item["blocking_count"], 0)
        self.assertEqual(item["scanned_tex_files"], 2)

    def test_summary_counts_and_separation(self):
        self.write("main.tex", r"\input{chapters/one}" + "\n")
        self.write("chapters/one.tex", "No further includes")
        inventory = {"books": [{"target": "books/fixture-book"}]}
        report = audit(self.root, inventory)
        self.assertEqual(report["summary"]["books"], 1)
        self.assertEqual(report["summary"]["tex_files_scanned"], 2)
        self.assertEqual(report["summary"]["books_with_release_gate"], 1)

    def test_outside_directory_not_accepted_as_dependency(self):
        (self.root / "outside.tex").write_text("outside", encoding="utf-8")
        self.write("main.tex", r"\input{../../outside}")
        result = audit_book(self.project)
        self.assertEqual(result["blocking_count"], 1)


if __name__ == "__main__":
    unittest.main()
