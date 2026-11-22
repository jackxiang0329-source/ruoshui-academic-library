#!/usr/bin/env python3
"""Independent provenance gate for Kelley–Peterson 2nd edition.

Only authenticates metadata and source boundaries; never counts a bookshelf
entry or an unrelated Peterson PDF as a verified mathematics page.
This is not part of the mathematical unittest definition count.
"""
from __future__ import annotations
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT/"qa/kelley-second-ed-source-provenance.json"
BOOK = ROOT/"books/kelley-peterson-difference-equations-zh"
MAIN = BOOK/"main.tex"

def must(condition: bool, reason: str) -> None:
    if not condition:
        raise AssertionError(reason)

def main() -> int:
    obj = json.loads(REG.read_text(encoding="utf-8"))
    book, src = obj["book"], obj["actual_source"]
    must(obj["schema_version"] == 1, "provenance schema changed")
    must(obj["status"] in ("correct_edition_source_unavailable",
                          "verified_source_partial", "verified_source_complete"),
         "unknown source status")
    must(book["edition"] == 2, "incorrect requested edition")
    must(book["title"] == "Difference Equations: An Introduction with Applications",
         "incorrect source work title")
    must(book["authors"] == ["Walter G. Kelley", "Allan C. Peterson"],
         "incorrect coauthor pair")
    must(book["print_isbn13"] == "9780124033306",
         "print ISBN mismatch")
    must(book["authors_second_ed_sample_index_url"].endswith("sample_kp.html"),
         "unreconciled author sample URL")
    must((ROOT/obj["qa_report"]).is_file(), "missing provenance report")
    must(obj["test_methods"]["actual_mathematics"] == 0 or
         obj["status"].startswith("verified"),
         "cannot count mathematics from metadata alone")
    reject = obj["rejected_sources"]
    must(len(reject) >= 2, "lost wrong-book blacklist")
    must("Dynamic Equations on Time Scales" in reject[0]["real_title"],
         "lost wrong-author-pair sample rejection")
    must("The Theory of Differential Equations" in reject[1]["real_title"],
         "lost another-work errata rejection")
    main_text = MAIN.read_text(encoding="utf-8")
    if obj["status"] == "correct_edition_source_unavailable":
        must(src["file_path"] is None and src["sha256"] is None,
             "source status conflicts with supplied original file")
        must(obj["q1_math_pages_verified"] == 0 and
             obj["q2_original_math_problems_verified"] == 0 and
             obj["q3_source_figures_verified"] == 0,
             "source-unavailable status cannot certify unknown math pages")
        must(src["readable_english_math_pages"] == 0,
             "unread source cannot certify math pages")
        must(r"\input{chapters/" not in main_text,
             "a Kelley chapter was connected without source verification")
        print("::warning title=Kelley second-edition Q1 blocked::"
              "Official author index exists, but genuine readable "
              "2nd-edition mathematical source is not authenticated; "
              "0 Q1 pages, 0 Q2 original exercises, 0 Q3 source figures.")
        print("KELLEY_SECOND_ED_Q1_UNVERIFIED")
    else:
        must(isinstance(src["sha256"], str) and
             re.fullmatch(r"[0-9a-f]{64}", src["sha256"]) is not None,
             "verified source requires real SHA256")
        must(all(src[key] is True for key in
                 ("title_page_checked", "authors_checked",
                  "edition_checked", "isbn_checked")),
             "verified source requires visible title/author/edition/ISBN evidence")
        must(isinstance(src["total_physical_pages"], int) and
             src["total_physical_pages"] > 0,
             "verified source must report actual page count")
        print("KELLEY_SECOND_ED_AUTHENTICATED_SOURCE_METADATA_PRESENT")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, AssertionError) as exc:
        print("::error title=Kelley second edition provenance gate::"+str(exc),
              file=sys.stderr)
        sys.exit(1)
