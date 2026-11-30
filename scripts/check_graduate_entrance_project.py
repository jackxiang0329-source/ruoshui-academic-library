#!/usr/bin/env python3
"""Validate two independent graduate-exam books against all 3,003 source IDs.

Structural and provenance checks only: they cannot authenticate every historic
exam scan, prove solutions mathematically, or certify a PDF build.
"""
from __future__ import annotations

from collections import Counter
import csv
import hashlib
from functools import lru_cache
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "graduate-entrance-problems"
DOCS = ROOT / "docs"
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
INPUT = re.compile(r"\\input\{graduate-entrance-problems/([^}]+\.tex)\}")
BATCHES = [(i, 64 + (i - 2) * 63, min(938, 64 + (i - 1) * 63 - 1))
           for i in range(2, 16)]


CHAPTER_BUNDLES = {
    "analysis": (
        ("01-05.tex", (
            ("01.tex", "8aeaa5c43e374ddca19b7b27b93ff55fb82791cd", 94709),
            ("02.tex", "484f16db8baaa2b4ef6d5a3fe79213ebe56a5872", 48663),
            ("03.tex", "9693c8b504af69c0fb7c3ae37008520444b4ce7c", 80971),
            ("04.tex", "052ec7480de7d9adf704db3a4c0001b3f1431286", 111240),
            ("05.tex", "34d5eb7ddd047efb025adbf8b5ff263467bd26ae", 88384),
        )),
        ("06-10.tex", (
            ("06.tex", "6a89f4df7e71e74ae76b96cf2ba47c74f7edcfb5", 15553),
            ("07.tex", "fcdba61876028af5a07068233d6edaa498003f98", 195872),
            ("08.tex", "eb2c3c02596a19578a2413c017040dbf25b99a18", 53777),
            ("09.tex", "ef1905a1815ad173e17557976f2e5499e0602a26", 125997),
            ("10.tex", "3be4ba12fc30d1760253f2b79e85a0c367ec5c14", 135019),
        )),
        ("11-15.tex", (
            ("11.tex", "6ac368e3a250b8fa982f4b762524b880da53e911", 58526),
            ("12.tex", "cab75082baa2b506181c2dc93ed376fc4a32d15a", 35467),
            ("13.tex", "1b75fa1cc90b8311f857dd2bdf739a3b562c8e8e", 18558),
            ("14.tex", "12eca9e0f16f8223ea326aaf9a24e5341fe77e35", 80421),
            ("15.tex", "46286b62d745743493c1314daab14edb753d9995", 76589),
        )),
        ("16-20.tex", (
            ("16.tex", "f57f634381daf1f7da2a73e3709a504262071c9d", 32395),
            ("17.tex", "0a4cfee24de9512e1a7e0f0487ca3ce5d569bc58", 134117),
            ("18.tex", "923350de547cc0278b8b9826f60aff6cb4cb5929", 76626),
            ("19.tex", "d2164dabfc5ec78ddcc1a6cbf953d704d381aa5b", 87780),
            ("20.tex", "03309e665a353ac3d83582a008f59a90babce7b4", 125662),
        )),
    ),
    "algebra": (
        ("01-05.tex", (
            ("01.tex", "a376be88c6879d72e71ae2c2c24fd099fff15e05", 49780),
            ("02.tex", "dcf30f6450ac8db9447b41b0c3c8452577d9f017", 38741),
            ("03.tex", "a2a3e6d72222add7adb270b369ccdeebed93f5f9", 47402),
            ("04.tex", "44dd451b5188f70ab0296d5406bc71de4e7a9ce0", 38244),
            ("05.tex", "97872e6e002a4f283efd7f4ae7f97f229e1e1267", 45311),
        )),
        ("06-10.tex", (
            ("06.tex", "d41584aebb66ab5686e70f83acde3c9bad4ece28", 29635),
            ("07.tex", "392381932e26d7b931be4dd8bcca615eee1b2abd", 51594),
            ("08.tex", "7a7d3ef1212d3501430053a3515e116b7c46d4bf", 79356),
            ("09.tex", "42e8e2116d1541f060878c1c95526d9221e7a43c", 48356),
            ("10.tex", "348ac6acafdabe0077499361a720e4ec639017dd", 43098),
        )),
    ),
}

@lru_cache(maxsize=2)
def chapter_sources(subject: str) -> dict[str, str]:
    """Recover and verify logical chapters directly from active TeX bundles."""
    folder = EXAMS / "chapters" / subject
    result = {}
    for bundle, parts in CHAPTER_BUNDLES[subject]:
        raw = (folder / bundle).read_bytes()
        cursor = 0
        for name, sha, size in parts:
            begin = f"% === BEGIN EXAM CHAPTER {name} SHA {sha} BYTES {size} ===\n".encode()
            end = f"% === END EXAM CHAPTER {name} ===\n".encode()
            assert raw.count(begin) == raw.count(end) == 1, (subject, name)
            offset = raw.index(begin, cursor)
            if cursor:
                assert offset == cursor, (subject, name, "unexpected extra source")
            else:
                assert all(not line or line.startswith(b"%") for line in raw[:offset].splitlines())
            start = offset + len(begin)
            original = raw[start:start + size]
            assert len(original) == size and original.endswith(b"\n"), name
            assert raw[start+size:start+size+len(end)] == end, name
            assert hashlib.sha1(b"blob " + str(size).encode() + b"\0" + original).hexdigest() == sha, name
            assert not (folder / name).exists() and name[:-4] not in result, name
            result[name[:-4]] = original.decode("utf-8")
            cursor = start + size + len(end)
        assert cursor == len(raw), bundle
    count = 20 if subject == "analysis" else 10
    assert list(result) == [f"{i:02d}" for i in range(1, count + 1)]
    return result


def check_exams() -> tuple[int, int]:
    chapter_label_map: dict[str, tuple[str, str]] = {}
    totals = Counter()
    for subject, count in (("analysis", 20), ("algebra", 10)):
        master = (EXAMS / f"{subject}.tex").read_text(encoding="utf8")
        all_inputs = INPUT.findall(master)
        assert all_inputs.count('shared-preamble.tex') == 1, subject
        chapter_inputs = [name for name in all_inputs if name.startswith('chapters/')]
        expect = [f"chapters/{subject}/{bundle}" for bundle, _ in CHAPTER_BUNDLES[subject]]
        expect.append(f"chapters/{subject}/{'21' if subject == 'analysis' else '11'}-original.tex")
        assert chapter_inputs == expect, (subject, "out-of-order/missing chapter inputs")
        assert master.count(r"\begin{document}") == master.count(r"\end{document}") == 1
        for chapter, data in chapter_sources(subject).items():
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
        data = chapter_sources("analysis")[chapter]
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
        expected = {name for name, _ in CHAPTER_BUNDLES[subject]}
        expected.add(f"{count + 1:02d}-original.tex")
        assert actual == expected, (subject, "unexpected chapter files", actual ^ expected)
    print("PASS compact layout: 3 root TeX entries, six source bundles covering 30 logical chapters, 2 separate exercise sets")


if __name__ == "__main__":
    check_compact_layout()
    check_exams()
    check_boshi_source_ledger()
    check_zju_2007_recovery()
    print("PASS structural QA only; full mathematical and XeLaTeX acceptance remain separate")
