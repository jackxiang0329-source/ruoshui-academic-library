#!/usr/bin/env python3
"""Static source and independently reproducible arithmetic checks for this book.

This script never reads the copyrighted reference PDF, writes files, compiles TeX,
or creates a PDF. It checks only the tracked, user-authored source tree.
It is not a substitute for full mathematical review or XeLaTeX.
"""
from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path
import re
import unittest


BOOK = Path(__file__).resolve().parents[1]

ORIGINAL_ODD_ANSWER_NUMBERS = {
    16: [1, 3, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25],
    17: [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25, 27, 29, 33, 35],
    18: list(range(1, 104, 2)),
    19: [1, 3, 5, 7, 9, 11, 13, 17, 19, 21, 23, 27, 29, 31],
}

ANSWER_PARTS = {
    16: ["a", "b"],
    17: ["a", "b"],
    18: ["a", "b", "c", "d"],
    19: ["a", "b"],
}

SOURCE_BACKMATTER_FILES = [
    "chapters/back-references.tex",
    "chapters/back-credits.tex",
    "chapters/back-symbol-index.tex",
    "chapters/back-topic-index.tex",
    *[f"chapters/back-topic-index-{page}.tex" for page in range(487, 492)],
]

TEX_ITEM = re.compile(
    r"\\item\s*\[\s*\\textbf\s*\{\s*(\d+)\.(\d+)\s*\}\s*\]"
)
TEX_INPUT = re.compile(r"\\input\s*\{([^}]+)\}")
TEX_ENVIRONMENT = re.compile(r"\\(begin|end)\s*\{([^}]+)\}")


def source_lines(text: str) -> str:
    """Discard only unescaped TeX comments before source-level checks."""
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line)
                     for line in text.splitlines())


def balanced_tex(text: str) -> tuple[bool, str]:
    """Check brace nesting and matching begin/end environments (not full TeX)."""
    text = source_lines(text)
    brace_depth = 0
    environments: list[str] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for position, character in enumerate(line):
            if character not in "{}":
                continue
            if position and line[position - 1] == "\\":
                continue
            brace_depth += 1 if character == "{" else -1
            if brace_depth < 0:
                return False, f"unexpected close brace on line {line_number}"
        for match in TEX_ENVIRONMENT.finditer(line):
            action, name = match.groups()
            if action == "begin":
                environments.append(name)
            elif not environments or environments.pop() != name:
                return False, f"environment mismatch on line {line_number}"
    if brace_depth:
        return False, f"braces not balanced: depth={brace_depth}"
    if environments:
        return False, f"unclosed environments: {environments}"
    return True, ""


class MathematicalProofsSourceQA(unittest.TestCase):
    def test_all_main_and_nested_topic_inputs_exist_and_are_unique(self):
        main = source_lines((BOOK / "main.tex").read_text(encoding="utf-8"))
        inputs = TEX_INPUT.findall(main)
        self.assertGreaterEqual(len(inputs), 140, "unexpectedly short main file")
        self.assertEqual(len(inputs), len(set(inputs)), "duplicate top-level inputs")
        topic = source_lines(
            (BOOK / "chapters/back-topic-index.tex").read_text(encoding="utf-8")
        )
        topic_inputs = TEX_INPUT.findall(topic)
        self.assertEqual(len(topic_inputs), 5)
        self.assertEqual(len(topic_inputs), len(set(topic_inputs)))
        for relative_path in inputs + topic_inputs:
            with self.subTest(input=relative_path):
                self.assertTrue((BOOK / relative_path).is_file())

    def test_original_online_odd_answer_numbers_are_exact(self):
        for chapter, expected in ORIGINAL_ODD_ANSWER_NUMBERS.items():
            found: list[int] = []
            for part in ANSWER_PARTS[chapter]:
                source_path = (
                    BOOK / f"chapters/answers-odd-ch{chapter:02d}-{part}.tex"
                )
                content = source_path.read_text(encoding="utf-8")
                for number_chapter, number in TEX_ITEM.findall(
                    source_lines(content)
                ):
                    self.assertEqual(int(number_chapter), chapter)
                    found.append(int(number))
            with self.subTest(chapter=chapter):
                self.assertEqual(found, expected)

    def test_recent_answer_and_backmatter_tex_is_structurally_balanced(self):
        paths = SOURCE_BACKMATTER_FILES.copy()
        for chapter, parts in ANSWER_PARTS.items():
            paths.extend(
                f"chapters/answers-odd-ch{chapter:02d}-{part}.tex"
                for part in parts
            )
        paths += [
            "main.tex",
            "chapters/ch18-ordered-completeness.tex",
            "chapters/ch19-exercises-b.tex",
        ]
        for relative_path in paths:
            with self.subTest(path=relative_path):
                good, message = balanced_tex(
                    (BOOK / relative_path).read_text(encoding="utf-8")
                )
                self.assertTrue(good, message)

    def test_source_backmatter_entry_counts(self):
        def count(file_name: str, pattern: str) -> int:
            content = source_lines(
                (BOOK / "chapters" / file_name).read_text(encoding="utf-8")
            )
            return len(re.findall(pattern, content))

        self.assertEqual(count("back-references.tex", r"\\item\b"), 16)
        self.assertEqual(count("back-credits.tex", r"\\item\b"), 33)
        self.assertEqual(count("back-symbol-index.tex", r"\\origsi\{"), 80)
        self.assertEqual(
            sum(count(f"back-topic-index-{page}.tex", r"\\origti\{")
                for page in range(487, 492)),
            407,
        )
        self.assertEqual(
            sum(count(f"back-topic-index-{page}.tex", r"\\origsub\{")
                for page in range(487, 492)),
            349,
        )

    def test_mathematical_formula_regression(self):
        self.assertEqual((3 - 1j) ** 2, 8 - 6j)  # 18.69(a)
        self.assertEqual((1 + 2j) ** 3, -11 - 2j)  # 18.69(b)
        self.assertEqual(1j ** 5 * (3 + 2j) ** 2, -12 + 5j)  # 18.69(c)
        self.assertEqual((2 + 1j) * (1 + 3j) * (4 - 5j), 31 + 33j)
        self.assertAlmostEqual(
            ((1 + 1j) / (1 - 1j)) ** 6,
            -1 + 0j,
        )  # 18.69(f)
        z = math.sqrt(2) + 1j
        self.assertAlmostEqual((z ** 3).real, -math.sqrt(2))  # 18.71
        self.assertAlmostEqual((z ** 3).imag, 5.0)
        square_root = 1.5 + math.sqrt(3) / 2 * 1j
        square = square_root ** 2  # 18.103
        self.assertAlmostEqual(square.real, 1.5)
        self.assertAlmostEqual(square.imag, 3 * math.sqrt(3) / 2)
        self.assertTrue(all(i * (i + 1) > 0 for i in range(1, 20)))

    def test_18_10_density_bound_allows_exact_integer_endpoint(self):
        # If nb is an integer, the intermediate lower bound is an equality:
        # a < b - 1/n <= (ceil(nb)-1)/n < b.
        a, b, n = Fraction(1, 2), Fraction(1, 1), 3
        self.assertLess(Fraction(1, n), b - a)
        m0 = math.ceil(n * b)
        r = Fraction(m0 - 1, n)
        self.assertEqual(b - Fraction(1, n), r)
        self.assertLess(a, r)
        self.assertLess(r, b)
        content = (
            BOOK / "chapters/ch18-ordered-completeness.tex"
        ).read_text(encoding="utf-8")
        self.assertIn(
            r"a<b-\frac1n\le\frac{m_0-1}{n}<b.", content
        )

    def test_false_original_19_26_retained_and_explicitly_corrected(self):
        # The identity map on a two-point indiscrete space is continuous
        # but cannot be constant. All maps into an indiscrete codomain
        # are continuous: preimages of its only opens are X or empty.
        universe = frozenset({0, 1})
        indiscrete_topology = {frozenset(), universe}
        identity = {0: 0, 1: 1}
        self.assertEqual(len(set(identity.values())), 2)
        for open_set in indiscrete_topology:
            inverse_image = frozenset(
                point for point, value in identity.items()
                if value in open_set
            )
            self.assertIn(inverse_image, indiscrete_topology)

        source = (
            BOOK / "chapters/ch19-exercises-b.tex"
        ).read_text(encoding="utf-8")
        self.assertIn(r"\item[\textbf{19.26}]", source)
        self.assertIn("原著命题有误", source)
        self.assertIn(r"f=\operatorname{id}_X", source)
        self.assertIn("豪斯多夫空间", source)
        self.assertIn(r"（b）如果 $(X,\tau)$ 是拓扑空间", source)
        self.assertNotIn(r"（b）如果 $(X,d)$ 是拓扑空间", source)

    def test_source_note_not_confused_with_original_19_31(self):
        content = (BOOK / "chapters/answers-odd-ch19-b.tex").read_text(
            encoding="utf-8"
        )
        self.assertIn("译校补证（非原书原文）", content)
        self.assertIn("原著提示", content)


if __name__ == "__main__":
    unittest.main()
