#!/usr/bin/env python3
"""Boshi 15-pass ledger and special-source regression checks after consolidation.

All original 2026-11-22 individual checker code remains in Git history.
This current runner checks physical-page source coverage and critical source IDs
without requiring deleted one-off TeX paths. Not a proof of mathematical quality.
"""
from __future__ import annotations
import argparse
import csv
from pathlib import Path
import re
from check_graduate_entrance_project import EXAMS, DOCS, BATCHES, check_zju_2007_recovery

def _source_map() -> dict[str, dict[str, str]]:
    with (EXAMS / "source-map.tsv").open(encoding="utf8", newline="") as f:
        return {row["source_id"]: row for row in csv.DictReader(f, delimiter="\t")}

def check_batch(num: int) -> None:
    ledger = (DOCS / "BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(encoding="utf8")
    if num == 1:
        assert "| 1/15 | 1–63 |" in ledger
        ids = _source_map()
        for year in range(2000, 2007):
            assert any(k.startswith(f"forum:cas:{year}:") for k in ids), year
        print("PASS Boshi batch 01: source-first 1–63 and CAS 2000–2006")
        return
    first, last = next((a, b) for i, a, b in BATCHES if i == num)
    name = f"BOSHI_BATCH{num:02d}_{first:03d}_{last:03d}_PAGE_AUDIT.md"
    bundle = (DOCS / "BOSHI_PAGE_AUDITS.md").read_text(encoding="utf8")
    begin, end = f"<!-- BOSHI_AUDIT_START:{name} -->", f"<!-- BOSHI_AUDIT_END:{name} -->"
    assert bundle.count(begin) == bundle.count(end) == 1, name
    audit = bundle.split(begin, 1)[1].split(end, 1)[0]
    assert f"| {num}/15 | {first}–{last} |" in ledger
    for p in range(first, last + 1):
        assert re.search(rf"^\| {p} \|", audit, re.M), (num, p)
    print(f"PASS Boshi batch {num:02d}: all physical PDF pages {first}–{last}")

def check_school_sources() -> None:
    idx = _source_map()
    for n in range(1, 10):
        sid = f"forum:zju:2015:algebra:{n}"
        assert idx[sid]["discipline"] == "algebra"
        assert idx[sid]["original_file"] == (
            "forum-zju-2015-algebra-01-05.tex" if n <= 5
            else "forum-zju-2015-algebra-06-09.tex"
        )
    for n in range(1, 4):
        assert idx[f"forum:nju:2008:algebra:{n}"]["discipline"] == "algebra"
    assert idx["forum:whu:2015:analysis:2"]["discipline"] == "analysis"
    assert idx["forum:yunnan:2003:1"]["discipline"] == "analysis"
    assert idx["forum:yunnan:2003:5"]["discipline"] == "analysis"
    for n in range(1, 9):
        assert idx[f"forum:zju:2007:analysis:{n}"]["discipline"] == "analysis"
    check_zju_2007_recovery()
    print("PASS ZJU2015, NJU2008, WHU2015, Yunnan2003 and ZJU2007 source classification")

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    x = parser.add_mutually_exclusive_group(required=True)
    x.add_argument("--all", action="store_true", help="run all source and 15 batch checks")
    x.add_argument("--batch", choices=[f"{i:02d}" for i in range(1, 16)])
    args = parser.parse_args()
    for n in range(1, 16) if args.all else [int(args.batch)]:
        check_batch(n)
    if args.all:
        check_school_sources()
        print("PASS 15 batches and source-attribution regressions")
    print("LIMIT: mathematical proof correctness and PDF compilation not certified")

if __name__ == "__main__":
    main()
