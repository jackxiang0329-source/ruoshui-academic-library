#!/usr/bin/env python3
"""Regression cases for changed-line whitespace checks."""
from __future__ import annotations

import unittest

from check_source_whitespace import added_lines, issues_for_line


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

    def test_crlf(self):
        self.assertIn("CR character; use LF", issues_for_line("x.tex", "abc\r"))


if __name__ == "__main__":
    unittest.main()
