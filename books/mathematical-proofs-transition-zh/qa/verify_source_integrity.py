#!/usr/bin/env python3
"""Static source and independently reproducible arithmetic checks for this book.

This script never reads the copyrighted reference PDF, writes files, compiles TeX,
or creates a PDF. It checks only the tracked, user-authored source tree.
It is not a substitute for full mathematical review or XeLaTeX.
"""
from __future__ import annotations

import math
import hashlib
from fractions import Fraction
from pathlib import Path
import re
import unittest


BOOK = Path(__file__).resolve().parents[1]

LEGACY_ANSWER_PARTS = (
    ("answers/odd-answers-ch01.tex", "d84b6ee740b4179138113e5614f7fba03668cff6", 6493),
    ("answers/odd-answers-ch02-a.tex", "7c6265805046cc6dd7514da461d49c0efb021649", 4221),
    ("answers/odd-answers-ch02-b.tex", "0e52ee7956f70a9dee29d7b046b2443d70f5de45", 4997),
    ("answers/odd-answers-ch03.tex", "4eca28cb9f8e4d0a3a574a0e2fccb0fc606e6516", 5493),
    ("answers/odd-answers-ch04-a.tex", "fcf049d2acb1447fcd1a9ef8b92096f054202116", 3661),
    ("answers/odd-answers-ch04-b.tex", "6fa72f24e0663bbe9bdbced44b1f8bb5ab47abac", 4327),
    ("answers/odd-answers-ch05.tex", "2a4d72382fd4008ac3e3878d4d6671eaf6248521", 7367),
    ("answers/odd-answers-ch06.tex", "e510b95527faae652b001993df5c9e625f54b8a0", 8352),
    ("answers/odd-answers-ch07-a.tex", "4b46519f116e0c4ad7c4a7d93e9cd45601111798", 5274),
    ("answers/odd-answers-ch07-b.tex", "1d89e0c65583bdc4cd2bc281ad0b85ef4d3e94bc", 3880),
    ("answers/odd-answers-ch08-a.tex", "91dbb81027b03496fc0087a31d9045f90146ba6e", 3554),
    ("answers/odd-answers-ch08-b.tex", "419709fa33828ef04e68de535ac4e9701c680d8e", 3248),
    ("answers/odd-answers-ch09-a.tex", "972c78c3cb7f04555753c8966908078feaef7d8a", 3003),
    ("answers/odd-answers-ch09-b.tex", "b3e9f7c531d859fc4da3d66fe51788d31ecac635", 4901),
    ("answers/odd-answers-ch10-a.tex", "542d4b35a9a9853cdfc8025ba2d1ae82ccabb620", 4940),
    ("answers/odd-answers-ch10-b.tex", "3102dd96ef95fc0104de053e9bc7c26879100017", 5559),
)
LEGACY_ARCHIVE = BOOK / "archive/early-odd-answers-ch01-10.txt"
LEGACY_ARCHIVE_HEADER = "# Historical odd-numbered answers, chapters 1-10 (NOT a TeX build input)\n# Original UTF-8 bytes preserved verbatim; each source carries Git blob SHA and byte size.\n"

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

SOURCE_BACKMATTER_FILES = ["chapters/backmatter.tex"]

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


def original_chapter_segment(chapter: int, filename: str) -> str:
    """Return the original pre-merge section, not another chapter subsection."""
    source = (BOOK / f"chapters/ch{chapter:02}.tex").read_text(encoding="utf-8")
    label = f"ch{chapter:02}-{filename}.tex"
    anchors = list(re.finditer(
        r"(?m)^% --- 原分节：(ch\d\d-[^\n]+\.tex) ---$", source
    ))
    for i, marker in enumerate(anchors):
        if marker.group(1) == label:
            end = anchors[i + 1].start() if i + 1 < len(anchors) else len(source)
            return source[marker.end():end]
    raise AssertionError(f"Missing old TeX section: {label}")



ANSWER_GROUP_PATHS = {
    **{n: "chapters/answers-odd-01-10.tex" for n in range(1, 11)},
    **{n: "chapters/answers-odd-12-15.tex" for n in range(12, 16)},
    **{n: "chapters/answers-odd-16-19.tex" for n in range(16, 20)},
}


def compacted_source(relative_path: str, merged_path: str) -> str:
    """Recover unchanged original TeX text from its merged source."""
    content = (BOOK / merged_path).read_text(encoding="utf-8")
    marker = re.search(
        r"(?m)^% BEGIN ORIGINAL " + re.escape(relative_path) +
        r" BLOB [0-9a-f]{40}\n", content
    )
    assert marker is not None, ("Missing original TeX segment", relative_path)
    end = "% END ORIGINAL " + relative_path + "\n"
    tail = content.find(end, marker.end())
    assert tail >= 0, ("Unclosed TeX segment", relative_path)
    return content[marker.end():tail]


def answer_source(chapter: int) -> str:
    if chapter == 11:
        return (BOOK / "answers/odd-answers-ch11.tex").read_text(encoding="utf-8")
    return compacted_source(
        f"chapters/answers-odd-ch{chapter:02d}.tex",
        ANSWER_GROUP_PATHS[chapter],
    )


def backmatter_source(file_name: str) -> str:
    return compacted_source("chapters/" + file_name, "chapters/backmatter.tex")


def original_answer_segment(chapter: int, part: str) -> str:
    """Return the exact original answer fragment from a compact chapter."""
    original_name = f"answers-odd-ch{chapter:02d}-{part}.tex"
    path = BOOK / "chapters" / original_name
    if path.is_file():
        return path.read_text(encoding="utf-8")
    combined = answer_source(chapter)
    marks = list(re.finditer(
        r"(?m)^% --- 原答案文件：(answers-odd-ch\d\d-[a-d]\.tex) ---$",
        combined,
    ))
    expected = [f"answers-odd-ch{chapter:02d}-{p}.tex"
                for p in ANSWER_PARTS[chapter]]
    assert [m.group(1) for m in marks] == expected, (
        "Answer fragment missing, duplicated or reordered", chapter
    )
    for i, mark in enumerate(marks):
        if mark.group(1) == original_name:
            end = marks[i + 1].start() if i + 1 < len(marks) else len(combined)
            return combined[mark.end():end]
    raise AssertionError(f"Missing original answer fragment: {original_name}")


def original_topic_index_pages() -> list[str]:
    """Recover the original five index pages from the consolidated file."""
    text = backmatter_source("back-topic-index.tex")
    chunks = re.split(r"(?m)^% --- 原书索引分页 (\d{3}) ---[ \t]*$", text)
    assert chunks[1::2] == [str(p) for p in range(487, 492)]
    assert len(chunks) == 11
    return chunks[2::2]


class MathematicalProofsSourceQA(unittest.TestCase):
    def test_all_main_and_nested_topic_inputs_exist_and_are_unique(self):
        main = source_lines((BOOK / "main.tex").read_text(encoding="utf-8"))
        inputs = TEX_INPUT.findall(main)
        # Source files may be merged; guard chapter coverage rather than fragment count.
        self.assertGreaterEqual(len(inputs), 22, "main entrypoint unexpectedly truncated")
        chapter_count = sum(
            len(re.findall(r"\\chapter\{", source_lines(
                (BOOK / name).read_text(encoding="utf-8")
            )))
            for name in inputs if (BOOK / name).is_file()
        )
        self.assertGreaterEqual(chapter_count, 20, "one or more book chapters missing")
        self.assertEqual(len(inputs), len(set(inputs)), "duplicate top-level inputs")
        topic = source_lines(backmatter_source("back-topic-index.tex"))
        topic_inputs = TEX_INPUT.findall(topic)
        self.assertEqual(topic_inputs, [], "index must not include page files")
        self.assertEqual(len(original_topic_index_pages()), 5)
        for relative_path in inputs + topic_inputs:
            with self.subTest(input=relative_path):
                self.assertTrue((BOOK / relative_path).is_file())

    def test_compacted_chapters_are_complete_and_ordered(self):
        """Check that eleven consolidated chapters retain every former section."""
        expected = {
            19: ("metric-spaces", "open-metric", "continuity-metric", "topological-spaces", "continuity-topological", "exercises-a", "exercises-b"),
            18: ("ordered-completeness", "open-closed", "compactness", "complex-numbers", "de-moivre-euler", "exercises-a", "exercises-b", "exercises-c"),
            17: ("vectors-spaces", "matrices-properties", "subspaces-spans", "independence", "linear-transformations", "exercises"),
            8: ("conjectures-quantifiers", "testing-quantifier-exercises",
                "testing-exercises", "supplemental-exercises", "quiz-solutions"),
            12: ("divisibility", "division-algorithm", "gcd",
                 "euclidean-algorithm", "relatively-prime",
                 "fundamental-arithmetic", "divisor-sums",
                 "supplemental-exercises"),
            10: ("functions-definition", "injective-surjective-bijective",
                 "composition", "inverse-functions", "supplemental-exercises"),
            11: ("equivalent-sets", "denumerable-sets", "uncountable-sets",
                 "comparing-cardinalities", "schroeder-bernstein",
                 "supplemental-exercises"),
            13: ("multiplication-addition", "inclusion-exclusion",
                 "pigeonhole", "permutations-combinations", "pascal-triangle",
                 "binomial-theorem", "repetition", "supplemental-exercises"),
            14: ("sequence-limits", "infinite-series", "function-limits",
                 "limit-properties", "continuity", "differentiability",
                 "supplemental-exercises"),
            15: ("binary-operations", "groups", "permutation-groups",
                 "group-properties", "subgroups", "isomorphisms",
                 "supplemental-exercises"),
            16: ("rings", "properties-subrings", "domains-fields", "exercises"),
        }
        main = source_lines((BOOK / "main.tex").read_text(encoding="utf-8"))
        top_level = TEX_INPUT.findall(main)
        for ch, fragments in expected.items():
            path = BOOK / f"chapters/ch{ch:02}.tex"
            with self.subTest(chapter=ch):
                content = path.read_text(encoding="utf-8")
                provenance = re.findall(
                    r"(?m)^% --- 原分节：(ch\d\d-[^\n]+\.tex) ---$",
                    content,
                )
                self.assertEqual(
                    provenance,
                    [f"ch{ch:02}-{fragment}.tex" for fragment in fragments],
                )
                self.assertEqual(
                    top_level.count(f"chapters/ch{ch:02}.tex"), 1
                )
                self.assertEqual(
                    len(re.findall(r"\\chapter\{", source_lines(content))), 1
                )
                good, message = balanced_tex(content)
                self.assertTrue(good, message)
                for former in provenance:
                    self.assertFalse(
                        (BOOK / "chapters" / former).exists(),
                        f"obsolete file still tracked: {former}",
                    )
                    self.assertNotIn(f"chapters/{former}", top_level)

    def test_original_online_odd_answer_numbers_are_exact(self):
        for chapter, expected in ORIGINAL_ODD_ANSWER_NUMBERS.items():
            found: list[int] = []
            for part in ANSWER_PARTS[chapter]:
                content = original_answer_segment(chapter, part)
                for number_chapter, number in TEX_ITEM.findall(
                    source_lines(content)
                ):
                    self.assertEqual(int(number_chapter), chapter)
                    found.append(int(number))
            with self.subTest(chapter=chapter):
                self.assertEqual(found, expected)

    def test_consolidated_odd_answers_preserve_source_order(self):
        expected = {
            6: "ab", 7: "ab", 10: "ab", 12: "ab",
            13: "ab", 14: "ab", 15: "ab",
            16: "ab", 17: "ab", 18: "abcd", 19: "ab",
        }
        main = source_lines((BOOK / "main.tex").read_text(encoding="utf-8"))
        refs = TEX_INPUT.findall(main)
        for chapter, parts in expected.items():
            with self.subTest(chapter=chapter):
                name = f"answers-odd-ch{chapter:02d}.tex"
                source = answer_source(chapter)
                found = re.findall(
                    r"(?m)^% --- 原答案文件：(answers-odd-ch\d\d-[a-d]\.tex) ---$",
                    source,
                )
                self.assertEqual(
                    found,
                    [f"answers-odd-ch{chapter:02d}-{p}.tex" for p in parts],
                )
                self.assertEqual(refs.count(ANSWER_GROUP_PATHS[chapter]), 1)
                good, reason = balanced_tex(source)
                self.assertTrue(good, reason)
                for old_name in found:
                    self.assertFalse((BOOK / "chapters" / old_name).exists())

    def test_recent_answer_and_backmatter_tex_is_structurally_balanced(self):
        paths = SOURCE_BACKMATTER_FILES.copy()
        paths.extend(sorted(set(ANSWER_GROUP_PATHS.values())))
        paths += [
            "main.tex",
            "chapters/ch18.tex",
            "chapters/ch19.tex",
        ]
        for relative_path in paths:
            with self.subTest(path=relative_path):
                good, message = balanced_tex(
                    (BOOK / relative_path).read_text(encoding="utf-8")
                )
                self.assertTrue(good, message)

    def test_source_backmatter_entry_counts(self):
        def count(file_name: str, pattern: str) -> int:
            content = source_lines(backmatter_source(file_name))
            return len(re.findall(pattern, content))

        self.assertEqual(count("back-references.tex", r"\\item\b"), 16)
        self.assertEqual(count("back-credits.tex", r"\\item\b"), 33)
        self.assertEqual(count("back-symbol-index.tex", r"\\origsi\{"), 80)
        pages = original_topic_index_pages()
        main_counts = [len(re.findall(r"\\origti\{", source_lines(p))) for p in pages]
        sub_counts = [len(re.findall(r"\\origsub\{", source_lines(p))) for p in pages]
        self.assertEqual(main_counts, [84, 94, 91, 78, 60])
        self.assertEqual(sub_counts, [49, 66, 69, 81, 84])
        self.assertEqual(sum(main_counts), 407)
        self.assertEqual(sum(sub_counts), 349)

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
        content = original_chapter_segment(18, "ordered-completeness")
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

        source = original_chapter_segment(19, "exercises-b")
        self.assertIn(r"\item[\textbf{19.26}]", source)
        self.assertIn("原著命题有误", source)
        self.assertIn(r"f=\operatorname{id}_X", source)
        self.assertIn("豪斯多夫空间", source)
        self.assertIn(r"（b）如果 $(X,\tau)$ 是拓扑空间", source)
        self.assertNotIn(r"（b）如果 $(X,d)$ 是拓扑空间", source)

    def test_17_17_spanning_and_17_30_composition(self):
        # Exact integer checks for the displayed standard-basis identities.
        w1, w2, w3 = (1, 1, 0), (0, 1, 1), (1, 1, 1)

        def combine(a, b, c):
            return tuple(a * x + b * y + c * z
                         for x, y, z in zip(w1, w2, w3))

        self.assertEqual(combine(0, -1, 1), (1, 0, 0))
        self.assertEqual(combine(1, 1, -1), (0, 1, 0))
        self.assertEqual(combine(-1, 0, 1), (0, 0, 1))

        span_source = original_chapter_segment(17, "subspaces-spans")
        self.assertIn(
            r"\boldsymbol i=-\boldsymbol w_2+\boldsymbol w_3",
            span_source,
        )
        self.assertIn(
            r"\boldsymbol j=\boldsymbol w_1+\boldsymbol w_2-\boldsymbol w_3",
            span_source,
        )

        def first(a, b, c):
            return (a + 2 * b - c, 3 * b + 2 * c)

        def second(a, b):
            return (b, 2 * a, a + b)

        for a, b, c in ((0, 0, 0), (1, 2, 3), (-2, 4, 1), (5, -1, -3)):
            self.assertEqual(
                second(*first(a, b, c)),
                (3 * b + 2 * c, 2 * a + 4 * b - 2 * c, a + 5 * b + c),
            )
        composition_source = original_chapter_segment(17, "linear-transformations")
        self.assertIn(
            r"=(3b+2c,2a+4b-2c,a+5b+c).",
            composition_source,
        )

    def test_19_13_finite_topology_axioms_exhaustive(self):
        # All subsets of {a,b,c,d} are represented as 4-bit masks.
        X = 0b1111
        empty = 0
        a, b, c, d = 1, 2, 4, 8
        families = (
            {empty, a, a | b, a | c},
            {empty, X, a | b, a | c},
            {empty, X, a, a | b, a | d, a | b | d},
        )

        def is_topology(family):
            if empty not in family or X not in family:
                return False
            # For a finite family, closure under binary unions and
            # intersections is equivalent to the required topology axioms.
            return all((s | t) in family and (s & t) in family
                       for s in family for t in family)

        self.assertEqual(
            [is_topology(family) for family in families],
            [False, False, True],
        )
        contents = original_answer_segment(19, "a")
        self.assertIn(r"\item[\textbf{19.13}]", contents)

    def test_18_37_complex_quadratic_roots(self):
        # For z^2+2iz+(2-4i), the two displayed roots solve the
        # original equation, and their Vieta sum and product agree.
        roots = (1 + 1j, -1 - 3j)
        for z in roots:
            self.assertEqual(z * z + 2j * z + (2 - 4j), 0j)
        self.assertEqual(sum(roots), -2j)
        self.assertEqual(roots[0] * roots[1], 2 - 4j)
        source = original_chapter_segment(18, "de-moivre-euler")
        self.assertIn(r"z_1=1+i,\qquad z_2=-1-3i.", source)

    def test_17_25_derivative_of_constant_polynomial(self):
        # A degree-zero polynomial lacks c_1 and must differentiate to zero.
        coefficients = (Fraction(7, 3),)
        derived = tuple(
            power * coefficients[power]
            for power in range(1, len(coefficients))
        )
        self.assertEqual(derived, ())
        source = original_chapter_segment(17, "linear-transformations")
        self.assertIn(r"译校注（零次多项式）", source)
        self.assertIn(r"$D(c_0)=0$", source)

    def test_18_27_heine_borel_empty_compact_set(self):
        # Empty has a finite subcover (the empty subfamily) for every
        # open cover, but taking max(J) is undefined when J is empty.
        finite_subcover = []
        self.assertEqual(len(finite_subcover), 0)
        self.assertEqual(set().issubset(set().union(*finite_subcover)), True)
        source = original_chapter_segment(18, "compactness")
        self.assertIn(r"定理 18.27", source)
        self.assertIn(r"若 $S=\varnothing$", source)
        self.assertIn(r"以下始终设 $S\ne\varnothing$", source)

    def test_18_65_empty_compact_set_is_handled(self):
        # The empty set is compact. The author's finite-subcover
        # minimum-of-radii argument only applies to nonempty S.
        # A direct valid choice for S=empty is U=empty, V=R.
        S = set()
        U = set()
        self.assertTrue(S.issubset(U))
        self.assertTrue(S.isdisjoint(U))
        source = original_answer_segment(18, "c")
        self.assertIn(r"\item[\textbf{18.65}]", source)
        self.assertIn(r"若 $S=\varnothing$", source)
        self.assertIn(r"$V=\mathbb R$", source)
        self.assertIn(r"以下设 $S\ne\varnothing$", source)

    def test_19_7_minimum_coordinate_distance_fails_M2_and_M4(self):
        # The original answer shows only failure of M2. Independently,
        # a three-point example also disproves the triangle axiom M4.
        def distance(p, q):
            return min(abs(p[0] - q[0]), abs(p[1] - q[1]))

        P, Q, R = (0, 0), (0, 1), (1, 1)
        self.assertEqual(distance(P, Q), 0)
        self.assertNotEqual(P, Q)
        self.assertEqual(distance(P, R), 1)
        self.assertEqual(distance(Q, R), 0)
        self.assertGreater(
            distance(P, R), distance(P, Q) + distance(Q, R)
        )
        grid = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]
        for p in grid:
            for q in grid:
                self.assertGreaterEqual(distance(p, q), 0)  # M1
                self.assertEqual(distance(p, q), distance(q, p))  # M3
        exercise = original_chapter_segment(19, "exercises-a")
        answer = original_answer_segment(19, "a")
        self.assertIn(
            r"\min\{|x_1-x_2|,|y_1-y_2|\}", exercise
        )
        self.assertIn("译校补充（非原书答案）", answer)
        self.assertIn("恰有 M1、M3 成立", answer)

    def test_19_6_bounded_transform_metric_finite_samples(self):
        # Finite rational grid spot-check for both proposed transforms.
        # This is NOT a universal proof of either metric theorem.
        points = tuple(range(-3, 4))

        def transform_fraction(x, y):
            d = abs(x - y)
            return Fraction(d, d + 1)

        def transform_cutoff(x, y):
            return min(1, abs(x - y))

        for distance in (transform_fraction, transform_cutoff):
            for x in points:
                for y in points:
                    self.assertGreaterEqual(distance(x, y), 0)
                    self.assertEqual(distance(x, y) == 0, x == y)
                    self.assertEqual(distance(x, y), distance(y, x))
                    for z in points:
                        self.assertLessEqual(
                            distance(x, z), distance(x, y) + distance(y, z)
                        )
        source = original_chapter_segment(19, "exercises-a")
        self.assertIn(r"\frac{d(x,y)}{1+d(x,y)}", source)
        self.assertIn(r"\min\{1,d(x,y)\}", source)

    def test_18_52_no_finite_subcover(self):
        # For a finite nonempty set of cover indices, the union of
        # intervals (1/n, 2) is (1/N, 2), N the largest index.
        # It misses 1/(2*N), which belongs to S=(0,2).
        for indices in ([1], [1, 2], [1, 2, 7], [5, 8, 21]):
            N = max(indices)
            missed = Fraction(1, 2 * N)
            self.assertLess(0, missed)
            self.assertLess(missed, 2)
            self.assertFalse(any(missed > Fraction(1, n)
                                 for n in indices))
        source = original_chapter_segment(18, "exercises-b")
        self.assertIn(r"\item[\textbf{18.52}]", source)
        self.assertIn(r"S_n=(1/n,2)", source)

    def test_19_5_special_pair_metric_exhaustive(self):
        # Exact exhaustive check on four distinct elements, not a general
        # proof for all sets A. The adjacent editorial proof handles that.
        elements = ("a", "b", "c", "d")
        exceptional = frozenset(("a", "b"))

        def metric(x, y):
            if x == y:
                return 0
            return 1 if {x, y} == exceptional else 2

        for x in elements:
            for y in elements:
                self.assertGreaterEqual(metric(x, y), 0)
                self.assertEqual(metric(x, y) == 0, x == y)
                self.assertEqual(metric(x, y), metric(y, x))
                for z in elements:
                    self.assertLessEqual(
                        metric(x, z), metric(x, y) + metric(y, z)
                    )
        original = original_chapter_segment(19, "exercises-a")
        translated = original_answer_segment(19, "a")
        self.assertIn(r"\item[\textbf{19.5}]", original)
        self.assertIn(r"\{x,y\}=\{a,b\}", original)
        self.assertIn("译校补证（非原书提示）", translated)
        self.assertIn("四条公理均成立", translated)

    def test_18_11_explicit_nonzero_rational_selection(self):
        # Finite exact-rational witnesses for positive, negative and
        # zero-crossing intervals; the text gives the universal argument.
        intervals = [
            (Fraction(-1), Fraction(1)),
            (Fraction(-1, 2), Fraction(0)),
            (Fraction(0), Fraction(1, 2)),
            (Fraction(1), Fraction(2)),
        ]
        for a, b in intervals:
            self.assertLess(a, b)
            sub_left = max(Fraction(0), a) if b > 0 else a
            witness = (sub_left + b) / 2
            self.assertLess(a, witness)
            self.assertLess(witness, b)
            self.assertNotEqual(witness, 0)
        source = original_chapter_segment(18, "ordered-completeness")
        self.assertIn("不含零的非空开子区间", source)
        self.assertIn(r"则 $r\ne0$", source)

    def test_cover_is_vector_only_deterministic_and_has_no_draft_metadata(self):
        main = (BOOK / "main.tex").read_text(encoding="utf-8")
        cover = (BOOK / "cover-design.tex").read_text(encoding="utf-8")
        self.assertIn(r"\input{cover-design.tex}", main)
        self.assertIn(r"\begin{titlepage}", cover)
        self.assertIn(r"\begin{tikzpicture}", cover)
        self.assertIn(r"\BookTitle", cover)
        self.assertIn(r"\BookSubtitle", cover)
        self.assertIn("原著第四版", cover)
        self.assertNotIn(r"\includegraphics", cover)
        self.assertNotIn(r"\pgfmathrandom", cover)
        self.assertNotIn(r"\CoverSeed", main)
        self.assertNotIn("中文研读译稿", main)
        self.assertTrue(balanced_tex(cover)[0])

    def test_no_editorial_draft_status_in_typeset_sources(self):
        # Do not ban "草稿" when the author discusses draft proofs as
        # actual mathematics-writing content (chapter 0), or blank
        # original exercises. Only ban editorial production markers.
        forbidden = re.compile(
            r"初译|待校勘|本译稿|中文研读译稿|"
            r"待补结论|待补证明|TODO|FIXME|TBD|"
            r"草稿版|待完善|待核验|译者待"
        )
        main = source_lines((BOOK / "main.tex").read_text(encoding="utf-8"))
        direct = TEX_INPUT.findall(main)
        required_chapters = {"chapters/ch00-communicating-mathematics.tex"} | {
            f"chapters/ch{i:02d}.tex" for i in range(1, 20)
        }
        required_answers = set(ANSWER_GROUP_PATHS.values()) | {
            "answers/odd-answers-ch11.tex"
        }
        self.assertTrue(required_chapters.issubset(set(direct)),
                        "Missing current chapter inputs")
        self.assertTrue(required_answers.issubset(set(direct)),
                        "Missing active answer inputs")
        paths = [
            BOOK / "main.tex",
            *(BOOK / name for name in direct),
            *sorted((BOOK / "chapters").rglob("*.tex")),
        ]
        paths = sorted(set(paths))
        self.assertTrue(all(path.is_file() for path in paths),
                        "Missing current TeX input file")
        for source in paths:
            with self.subTest(file=str(source.relative_to(BOOK))):
                rendered_text = source_lines(source.read_text(encoding="utf-8"))
                self.assertIsNone(
                    forbidden.search(rendered_text),
                    f"editorial status remains in {source.name}",
                )

    def test_legacy_odd_answers_archive_integrity(self):
        """Compare all archived fragments with their original Git blob SHA-1."""
        payload = LEGACY_ARCHIVE.read_bytes()
        header = LEGACY_ARCHIVE_HEADER.encode("utf-8")
        self.assertTrue(payload.startswith(header))
        cursor = len(header)
        self.assertEqual(len(LEGACY_ANSWER_PARTS), 16)
        for original_path, git_blob_sha, nbytes in LEGACY_ANSWER_PARTS:
            with self.subTest(original=original_path):
                start = (
                    f"%% BEGIN ORIGINAL {original_path} {git_blob_sha} {nbytes}\n"
                ).encode("utf-8")
                self.assertEqual(payload[cursor:cursor+len(start)], start)
                cursor += len(start)
                body = payload[cursor:cursor+nbytes]
                self.assertEqual(len(body), nbytes)
                computed = hashlib.sha1(
                    b"blob " + str(nbytes).encode("ascii") + b"\0" + body
                ).hexdigest()
                self.assertEqual(computed, git_blob_sha)
                cursor += nbytes
                end = f"%% END ORIGINAL {original_path}\n".encode("utf-8")
                self.assertEqual(payload[cursor:cursor+len(end)], end)
                cursor += len(end)
                self.assertFalse((BOOK / original_path).exists(),
                                 "Former answer file should be in archive")
        self.assertEqual(cursor, len(payload), "Unexpected archive trailing bytes")
        self.assertTrue((BOOK / "answers/odd-answers-ch11.tex").is_file())

    def test_vacuous_proof_and_ch8_original_erratum_consistency(self):
        terminology = (BOOK / "terminology.md").read_text(encoding="utf-8")
        early = (
            BOOK / "chapters/ch03.tex"
        ).read_text(encoding="utf-8")
        later = original_chapter_segment(8, "testing-quantifier-exercises")
        answer = answer_source(8)
        self.assertIn("| vacuous proof | 空真证明 |", terminology)
        self.assertIn(r"\section{平凡证明与空真证明}", early)
        self.assertNotIn("空泛证明", early)
        self.assertNotIn("空泛证明", later)
        self.assertIn("译校注（原书答案笔误）", answer)
        self.assertIn("a=(a-2)+1+1", answer)
        for number in range(-11, 12, 2):
            self.assertEqual((number - 2) + 1 + 1, number)
            self.assertEqual((number - 2) % 2, 1)

    def test_original_fill_in_exercise_and_index_page_notices(self):
        source = original_chapter_segment(12, "supplemental-exercises")
        self.assertIn(r"\textbf{结论（填空）}", source)
        self.assertIn(r"\textbf{证明（填空）}", source)
        self.assertIn(r"\underline{\hspace{4cm}}", source)
        for name in (
            "back-credits.tex",
            "back-symbol-index.tex",
            "back-topic-index.tex",
        ):
            content = backmatter_source(name)
            self.assertIn("本书中文版", content)
            self.assertNotIn("本中文译稿", content)

    def test_source_note_not_confused_with_original_19_31(self):
        content = original_answer_segment(19, "b")
        self.assertIn("译校补证（非原书原文）", content)
        self.assertIn("原著提示", content)


if __name__ == "__main__":
    unittest.main()
