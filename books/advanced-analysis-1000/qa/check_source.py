#!/usr/bin/env python3
"""Static integrity checks for the advanced-analysis 1000-exercise workbook.

Run from any working directory:
    python3 books/advanced-analysis-1000/qa/check_source.py

This checks numbering, proof source coverage and obvious textual collisions.
It DOES NOT check mathematical correctness, independent difficulty,
XeLaTeX compilation, PDF layout, or copyright/license provenance.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.tex"
PROOFS = (
    ROOT / "qa/independent-proofs-523-527-528-532.tex",
    ROOT / "qa/independent-proofs-2026-11-21-batch2.tex",
    ROOT / "qa/independent-proofs-2026-11-21-batch3a.tex",
    ROOT / "qa/independent-proofs-2026-11-21-batch3b.tex",
    ROOT / "qa/independent-proofs-2026-11-21-batch4.tex",
    ROOT / "qa/independent-proofs-2026-11-21-batch5.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-551-555.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-563-567.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-568-989.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-787-796.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-797-806.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-807-816.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-817-826.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-827-836.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-837-841.tex",
    ROOT / "qa/independent-proofs-2026-11-21-exam-842-846.tex",
)
EXPECTED = {
    504, 505, 506, 508, 516, 521, 523, 524, 527, 528, 529, 530,
    532, 533, 538, 543, 549, 551, 552, 553, 556, 561, 562, 584, 599,
    526, 535, 540, 545, 546, 547, 548, 550, 539, 544, 560, 554, 555, 557, 558, 559, 563, 564, 565, 566, 567, 568, 569, 570, 571, 672, 673, 738, 739, 988, 989, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 797, 798, 799, 800, 801, 802, 803, 804, 805, 806, 807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 819, 820, 821, 822, 823, 824, 825, 826, 827, 828, 829, 830, 831, 832, 833, 834, 835, 836, 837, 838, 839, 840, 841, 842, 843, 844, 845, 846,
}
EXERCISE = re.compile(
    r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}"
    r"(?P<body>.*?)\\end\{\1\}", re.DOTALL
)
EXERCISE_START = re.compile(r"\\begin\{(?:bookexercise|supplementexercise)\}\{\d+\}")
HEADING = re.compile(r"\\section\*\{第\s*(\d+)\s*题")
TOPIC = re.compile(r"\\topic(?:\[[^\]]*\])?\{[^}]+\}\{(\d+)\}\{(\d+)\}")


def check(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def normalize(text: str) -> str:
    text = re.sub(r"\\(?:left|right|biggl|biggr|Bigl|Bigr)\b", "", text)
    text = re.sub(r"(?<![A-Za-z_])\d+(?:\.\d+)?", "#", text)
    text = re.sub(r"\s+", "", text)
    return text.translate(str.maketrans("", "", "。．，,；;（）()"))


def main() -> None:
    source = MAIN.read_text(encoding="utf-8")
    matches = list(EXERCISE.finditer(source))
    ids = [int(m.group(2)) for m in matches]
    check(len(matches) == 1000, f"Expected 1000 exercises, got {len(matches)}")
    check(ids == list(range(1, 1001)), "Exercise IDs not exactly sequential 1–1000")
    check(
        len(EXERCISE_START.findall(source)) == len(matches),
        "Malformed or unmatched exercise environment",
    )
    topics = [(int(m[1]), int(m[2])) for m in TOPIC.finditer(source)]
    check(len(topics) == 20, f"Expected 20 topic ranges, got {len(topics)}")
    covered = [i for lo, hi in topics for i in range(lo, hi + 1)]
    check(covered == list(range(1, 1001)), "Topic ranges do not partition 1–1000")
    proof_ids: list[int] = []
    for file in PROOFS:
        data = file.read_text(encoding="utf-8")
        heading_ids = [int(n) for n in HEADING.findall(data)]
        check(heading_ids, f"No independent-proof headings in {file}")
        proof_ids.extend(heading_ids)
        directive = "\\input{" + file.relative_to(ROOT).with_suffix("").as_posix() + "}"
        check(directive in source, f"Missing {directive} in main.tex")
    check(len(proof_ids) == len(set(proof_ids)), "Duplicate solution IDs")
    check(set(proof_ids) == EXPECTED, (
        f"Unexpected solution coverage: missing={sorted(EXPECTED - set(proof_ids))}, "
        f"extra={sorted(set(proof_ids) - EXPECTED)}"
    ))
    statements = {int(m[2]): m["body"] for m in matches}
    for id_ in EXPECTED:
        body = statements[id_]
        check(len(body.strip()) > 100, f"Suspiciously short problem statement #{id_}")
        check("bookexercise" not in body and "supplementexercise" not in body,
              f"Literal environment name inside problem #{id_}: possible JS $1 corruption")
    groups: dict[str, list[int]] = defaultdict(list)
    for id_, body in statements.items():
        groups[normalize(body)].append(id_)
    collisions = [ids for ids in groups.values() if len(ids) > 1]
    check(
        not any(set(x) & EXPECTED for x in collisions),
        "An independently rebuilt statement shares a normalized duplicate with another",
    )
    check("\\appendix" in source and source.rstrip().endswith("\\end{document}"),
          "Missing appendix or document ending")
    print(
        "PASS: 20 chapters, 1000 consecutive IDs, "
        f"{len(EXPECTED)} distinct solution headings included in main.tex, "
        f"{len(groups)} normalized statement groups; "
        f"{sum(len(ids)-1 for ids in collisions)} possible surface duplicates."
    )
    print("NOTE: This is source-only, NOT proof verification or PDF validation.")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
