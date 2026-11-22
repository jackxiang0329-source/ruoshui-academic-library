#!/usr/bin/env python3
"""Validate two independent graduate-exam books against all 3,003 source IDs.

Structural and provenance checks only: they cannot authenticate every historic
exam scan, prove solutions mathematically, or certify a PDF build.
"""
from __future__ import annotations

from collections import Counter
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "graduate-entrance-problems"
DOCS = ROOT / "docs"
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
INPUT = re.compile(r"\\input\{graduate-entrance-problems/([^}]+\.tex)\}")
BATCHES = [(i, 64 + (i - 2) * 63, min(938, 64 + (i - 1) * 63 - 1))
           for i in range(2, 16)]


def check_exams() -> tuple[int, int]:
    chapter_label_map: dict[str, tuple[str, str]] = {}
    totals = Counter()
    for subject, count in (("analysis", 20), ("algebra", 10)):
        master = (EXAMS / f"{subject}.tex").read_text(encoding="utf8")
        all_inputs = INPUT.findall(master)
        assert all_inputs.count('shared-preamble.tex') == 1, subject
        chapter_inputs = [name for name in all_inputs if name.startswith('chapters/')]
        expect = [f"chapters/{subject}/{n:02d}.tex" for n in range(1, count + 1)]
        expect.append(f"chapters/{subject}/{'21' if subject == 'analysis' else '11'}-original.tex")
        assert chapter_inputs == expect, (subject, "out-of-order/missing chapter inputs")
        assert master.count(r"\begin{document}") == master.count(r"\end{document}") == 1
        for n in range(1, count + 1):
            chapter = f"{n:02d}"
            data = (EXAMS / "chapters" / subject / f"{chapter}.tex").read_text(encoding="utf8")
            assert data.count(r"\chapter{") == 1, (subject, chapter, "unexpected main headings")
            labels = PROBLEM.findall(data)
            for env in ("examproblem", "examsolution"):
                assert data.count(r"\begin{" + env + "}") == len(labels)
                assert data.count(r"\end{" + env + "}") == len(labels)
            for label in labels:
                assert label not in chapter_label_map, f"duplicate source ID {label}"
                assert label.startswith(("fecit:", "forum:", "liu:")), label
                if label.startswith("fecit:"):
                    assert subject == "analysis", label
                if label.startswith("liu:"):
                    num = int(label.split(":")[1].split(".")[0])
                    assert (num <= 7) == (subject == "analysis"), label
                if label.startswith("forum:"):
                    if ":analysis:" in label:
                        assert subject == "analysis", label
                    if ":algebra:" in label or ":linear-algebra:" in label:
                        assert subject == "algebra", label
                chapter_label_map[label] = (subject, chapter)
                totals[label.split(":")[0]] += 1
                totals[subject] += 1
        extension = (EXAMS / "chapters" / subject /
                     ("21-original.tex" if subject == "analysis" else "11-original.tex")).read_text(encoding="utf8")
        supplement = PROBLEM.findall(extension)
        assert len(supplement) == 12 and all(x.startswith("supp:") for x in supplement)
        for env in ("examproblem", "examsolution"):
            assert extension.count(r"\begin{" + env + "}") == 12
            assert extension.count(r"\end{" + env + "}") == 12
    assert totals == Counter({"fecit": 1417, "forum": 1044, "liu": 542,
                             "analysis": 2380, "algebra": 623}), totals
    with (EXAMS / "source-map.tsv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 3003, len(rows)
    referenced = set()
    for row in rows:
        sid = row["source_id"]
        assert sid not in referenced, sid
        referenced.add(sid)
        assert chapter_label_map.get(sid) == (row["discipline"], row["chapter"]), sid
        name = row["original_file"]
        expect_prefix = {"fecit": "fecit-", "forum": "forum-", "liu": "liu-yi-"}[sid.split(":")[0]]
        assert name.startswith(expect_prefix) and name.endswith(".tex"), (sid, name)
    assert referenced == set(chapter_label_map), "source-map/source-chapter mismatch"
    original_names = {row["original_file"] for row in rows}
    assert len(original_names) == 318, len(original_names)
    # The nine provisional DLUT 2001 source IDs are *not* part of the 3,003.
    candidate = EXAMS / "pending" / "forum-dlut-2001-analysis-pending.tex"
    assert candidate.is_file() and len(PROBLEM.findall(candidate.read_text(encoding="utf8"))) == 9
    assert not any(s.startswith("pending:") for s in referenced)
    print("PASS 30 thematic chapters, 2 independent masters and 24 separate original exercises")
    print("PASS 3,003 unique sourced IDs (analysis 2,380; algebra 623)")
    print("PASS exact 3,003-row source-to-topic crosswalk; 318 original source files accounted for")
    return 30, len(referenced)


def check_boshi_source_ledger() -> None:
    ledger = (DOCS / "BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(encoding="utf8")
    audit = (DOCS / "BOSHI_PAGE_AUDITS.md").read_text(encoding="utf8")
    assert "| 1/15 | 1–63 |" in ledger and "3003" in ledger and "1044" in ledger
    count = 63
    for num, first, last in BATCHES:
        filename = f"BOSHI_BATCH{num:02d}_{first:03d}_{last:03d}_PAGE_AUDIT.md"
        begin = f"<!-- BOSHI_AUDIT_START:{filename} -->"
        end = f"<!-- BOSHI_AUDIT_END:{filename} -->"
        assert audit.count(begin) == audit.count(end) == 1, filename
        section = audit.split(begin, 1)[1].split(end, 1)[0]
        assert f"| {num}/15 | {first}–{last} |" in ledger
        for page in range(first, last + 1):
            assert re.search(rf"^\| {page} \|", section, re.M), (num, page)
        count += last - first + 1
    assert count == 938, count
    print("PASS all 938 physical PDF pages represented in 15 provenance batches")


def check_zju_2007_recovery() -> None:
    with (EXAMS / "source-map.tsv").open(encoding="utf8", newline="") as f:
        rows = {row["source_id"]: row for row in csv.DictReader(f, delimiter="\t")}
    for n in range(1, 9):
        id_ = f"forum:zju:2007:analysis:{n}"
        assert rows[id_]["discipline"] == "analysis"
        chapter = rows[id_]["chapter"]
        data = (EXAMS / "chapters" / "analysis" / f"{chapter}.tex").read_text(encoding="utf8")
        assert data.count(r"\begin{examproblem}{" + id_ + "}") == 1
        assert rows[id_]["original_file"] == (
            "forum-zju-2007-analysis-01-04.tex" if n <= 4
            else "forum-zju-2007-analysis-05-08.tex"
        )
    print("PASS ZJU 2007 source IDs 1–8 retained with their independent source crosswalk")


def check_compact_layout() -> None:
    """No obsolete one-off source fragments or mixed-subject PDFs in active tree."""
    expected = {"analysis.tex", "algebra.tex", "shared-preamble.tex"}
    actual = {p.name for p in EXAMS.glob("*.tex")}
    assert actual == expected, ("unexpected root-level TeX", actual ^ expected)
    assert not (EXAMS / "solutions.pdf").exists(), "obsolete combined PDF"
    assert not (EXAMS / "legacy" / "solutions-combined.pdf").exists(), "obsolete legacy combined PDF"
    for subject, count in (("analysis", 20), ("algebra", 10)):
        folder = EXAMS / "chapters" / subject
        actual = {p.name for p in folder.glob("*.tex")}
        expected = {f"{i:02d}.tex" for i in range(1, count + 1)}
        expected.add(f"{count + 1:02d}-original.tex")
        assert actual == expected, (subject, "unexpected chapter files", actual ^ expected)
    print("PASS compact layout: 3 root TeX entries, 30 source chapters, 2 separate exercise sets")


if __name__ == "__main__":
    check_compact_layout()
    check_exams()
    check_boshi_source_ledger()
    check_zju_2007_recovery()
    print("PASS structural QA only; full mathematical and XeLaTeX acceptance remain separate")
