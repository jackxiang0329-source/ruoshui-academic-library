#!/usr/bin/env python3
"""Regression cases for changed-line whitespace checks."""
from __future__ import annotations

import unittest

from check_source_whitespace import (
    added_lines, issues_for_line, lacks_added_final_newline,
)


class SourceWhitespaceTests(unittest.TestCase):
    def test_tex_tabs_and_trailing_spaces(self):
        self.assertEqual(issues_for_line("book/main.tex", "  \\input{ch01}"), [])
        self.assertIn("tab in indentation; use spaces",
                      issues_for_line("book/main.tex", "\t\\chapter{题目}"))
        self.assertIn("trailing whitespace",
                      issues_for_line("book/main.tex", "  text "))

    def test_yaml_indent(self):
        self.assertIn("YAML indentation is not a multiple of two spaces",
                      issues_for_line(".github/workflows/build.yml", "   run: true"))
        self.assertEqual(issues_for_line("a.yml", "    run: true"), [])

    def test_markdown_hardbreak(self):
        self.assertEqual(issues_for_line("README.md", "文字  "), [])
        self.assertIn("trailing whitespace", issues_for_line("README.md", "文字   "))

    def test_added_hunk_positions(self):
        patch = (
            "diff --git a/f.tex b/f.tex\n"
            "--- a/f.tex\n+++ b/f.tex\n"
            "@@ -5,2 +5,3 @@\n-old\n+new\n+  more\n context\n"
            "@@ -21,0 +22,1 @@\n+tail\n"
        )
        self.assertEqual(list(added_lines(patch)),
                         [(5, "new"), (6, "  more"), (22, "tail")])

    def test_literal_plus_prefix_in_diff(self):
        # Once inside an @@ hunk, +++ is source text, not a patch header.
        patch = (
            "diff --git a/x.md b/x.md\n"
            "--- a/x.md\n+++ b/x.md\n"
            "@@ -0,0 +4,2 @@\n"
            "++++ markdown\n"
            "+  text\n"
        )
        self.assertEqual(
            list(added_lines(patch)), [(4, "+++ markdown"), (5, "  text")]
        )

    def test_missing_final_newline_on_added_text(self):
        patch = (
            "diff --git a/new.tex b/new.tex\n"
            "--- /dev/null\n+++ b/new.tex\n"
            "@@ -0,0 +1 @@\n+New source text\n"
            "\\ No newline at end of file\n"
        )
        self.assertTrue(lacks_added_final_newline(patch))

    def test_deleted_text_without_newline_is_not_flagged(self):
        patch = (
            "diff --git a/a.tex b/a.tex\n"
            "--- a/a.tex\n+++ b/a.tex\n"
            "@@ -1 +1 @@\n-old text\n"
            "\\ No newline at end of file\n"
            "+new text\n"
        )
        self.assertFalse(lacks_added_final_newline(patch))

    def test_changed_source_missing_final_newline_is_flagged(self):
        patch = (
            "diff --git a/a.tex b/a.tex\n"
            "--- a/a.tex\n+++ b/a.tex\n"
            "@@ -1 +1 @@\n-old text\n+new text\n"
            "\\ No newline at end of file\n"
        )
        self.assertTrue(lacks_added_final_newline(patch))

    def test_git_diff_real_newline_markers(self):
        """Use Git's actual diff markers, not only hand-written patch fixtures."""
        import subprocess
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as directory:
            old = Path(directory) / "old.tex"
            new = Path(directory) / "new.tex"
            old.write_bytes(b"previous source\n")
            new.write_bytes(b"updated source")
            command = [
                "git", "diff", "--no-index", "--no-color",
                "--unified=0", "--", str(old), str(new),
            ]

            missing = subprocess.run(
                command, capture_output=True, text=True, check=False,
            )
            self.assertEqual(missing.returncode, 1)
            self.assertTrue(lacks_added_final_newline(missing.stdout))
            self.assertEqual(
                list(added_lines(missing.stdout)), [(1, "updated source")]
            )

            old.write_bytes(b"previous source")
            new.write_bytes(b"updated source\n")
            restored = subprocess.run(
                command, capture_output=True, text=True, check=False,
            )
            self.assertEqual(restored.returncode, 1)
            self.assertFalse(lacks_added_final_newline(restored.stdout))

    def test_crlf(self):
        self.assertIn("CR character; use LF", issues_for_line("x.tex", "abc\r"))


if __name__ == "__main__":
    unittest.main()
