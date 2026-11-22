#!/usr/bin/env python3
"""Q0 source-identity/provenance gate for the Raffoul Chinese translation.

This program intentionally does NOT claim to have compared any English
mathematical page. It does not count toward the mathematical unittest suite.
It reports independently documented publisher-vs-legacy-PDF discrepancy,
and refuses any premature "verified" flip without the actual source file
fingerprint, title/copyright-page checks and a print-to-PDF page map.
"""
from __future__ import annotations
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "qa/raffoul-source-provenance.json"
REPORT = ROOT / "qa/2026-11-22-raffoul-source-identity-round25.md"

def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError("SOURCE PROVENANCE AUDIT: " + message)

def main() -> int:
    raw = REGISTRY.read_text(encoding="utf-8")
    record = json.loads(raw)
    check(record["schema_version"] == 1, "schema version unexpected")
    book = record["book"]
    check(book["isbn13"] == "9780443314926", "ISBN mismatch")
    check(book["official_publisher_page_count"] == 338,
          "publisher page-count not reconciled")
    check(book["official_print_page_ranges"]["chapter_6"] == "235-284",
          "chapter-6 official printed page range changed")
    check(book["official_print_page_ranges"]["index"] == "321-324",
          "publisher index page range changed")
    for field in ("publisher_catalog_url", "official_toc_url"):
        check(book[field].startswith("https://"), "missing official URL: " + field)
    check(REPORT.exists(), "missing independent source-identity QA report")
    report = REPORT.read_text(encoding="utf-8")
    for marker in ("338", "544", "235", "284", "legacy_unmapped",
                   "ISBN 978-0-443-31492-6", "Q0"):
        check(marker in report, "missing identity evidence in report: " + marker)
    claims = record["legacy_unmapped_claims"]
    check(len(claims) >= 3, "lost historical source claim tracking")
    for item in claims:
        path = ROOT / item["path"]
        check(path.is_file(), "missing referenced legacy source " + str(path))
        body = path.read_text(encoding="utf-8")
        check(item["literal"] in body, "legacy physical page claim disappeared or "
              "needs review: " + item["path"])
    page = record["claimed_source_pdf"]
    mandatory = ("sha256", "total_physical_pages", "title_page_verified",
                 "copyright_page_verified", "isbn_verified",
                 "print_to_pdf_page_map_verified")
    check(all(field in page for field in mandatory),
          "incomplete source-PDF verification schema")
    if record["status"] == "source_verified":
        check(isinstance(page["sha256"], str) and
              re.fullmatch(r"[0-9a-f]{64}", page["sha256"]) is not None,
              "cannot certify without real SHA256")
        check(isinstance(page["total_physical_pages"], int) and
              page["total_physical_pages"] > 0,
              "cannot certify without real PDF page count")
        check(all(page[k] is True for k in
                  ("title_page_verified", "copyright_page_verified",
                   "isbn_verified", "print_to_pdf_page_map_verified")),
              "cannot certify missing title/edition/physical-page mapping")
        check(record["claims_policy"]["english_page_provenance_certified"] is True,
              "source status disagrees with Q1 provenance flag")
        print("SOURCE_Q0_VERIFIED: independent source file and mapping metadata present")
    else:
        check(record["status"] == "legacy_unmapped",
              "unknown or misleading provenance status")
        check(record["claims_policy"]["english_page_provenance_certified"] is False,
              "Q1 must remain unverified without source PDF")
        check(page["sha256"] is None and
              page["total_physical_pages"] is None,
              "legacy source needs independent identity verification")
        # GitHub Actions will visibly warn, but source uncertainty cannot be
        # misrepresented as a failure of mathematical Python regressions.
        print("::warning title=Raffoul Q0/Q1 source provenance unresolved::"
              "Publisher ISBN 9780443314926 volume is 338 pages, while "
              "legacy Chinese README claims original-PDF physical page 544. "
              "No fingerprinted original file / page-map exists; "
              "do not assert English-page fidelity.")
        print("SOURCE_Q1_UNVERIFIED: legacy_unmapped; mathematics Q2 separate")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, AssertionError) as exc:
        print("::error title=Source provenance audit failure::" + str(exc),
              file=sys.stderr)
        sys.exit(1)
