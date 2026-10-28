#!/usr/bin/env python3
"""Verify no-loss archiving of Aksoy mathematics audits by original Git blob hash."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "qa_audit_archive_manifest.json"
CURRENT_INDEXES = (
    "PROGRESS.md",
    "QA_EIGHT_ROUNDS_CONTROL.md",
    "QA_EIGHT_PAGE_LEDGER.md",
    "ERRATA.md",
    "QUALITY_AUDIT_SIXPASS.md",
    "README.md",
)


def blob_sha(content: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()


def verify() -> None:
    doc = json.loads(MANIFEST.read_text(encoding="utf-8"))
    seen = set()
    for group in doc["groups"]:
        archive = ROOT / group["archive"]
        if not archive.is_file():
            raise AssertionError(f"Archive missing: {archive}")
        data = archive.read_bytes()
        cursor = 0
        for item in group["sources"]:
            path = item["path"]
            if path in seen:
                raise AssertionError(f"Duplicate original source: {path}")
            seen.add(path)
            begin = f"<!-- BEGIN ORIGINAL: {path} -->\n".encode("utf-8")
            end = f"<!-- END ORIGINAL: {path} -->\n".encode("utf-8")
            if data.count(begin) != 1 or data.count(end) != 1:
                raise AssertionError(f"Source boundaries duplicated or missing: {path}")
            a = data.find(begin, cursor)
            if a < cursor:
                raise AssertionError(f"Changed source order: {path}")
            a += len(begin)
            b = data.find(end, a)
            if b < a:
                raise AssertionError(f"Missing closing source boundary: {path}")
            original = data[a:b]
            if item.get("added_final_newline"):
                if not original.endswith(b"\n"):
                    raise AssertionError(f"No separator LF: {path}")
                original = original[:-1]
            if blob_sha(original) != item["sha"]:
                raise AssertionError(f"Original bytes changed: {path}")
            if (ROOT / path).exists():
                raise AssertionError(f"Redundant file not removed: {path}")
            cursor = b + len(end)
    if len(seen) != 30:
        raise AssertionError(f"Expected 30 original reports, found {len(seen)}")
    for file in CURRENT_INDEXES:
        path = ROOT / file
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        for group in doc["groups"]:
            for item in group["sources"]:
                old = item["path"]
                if old in content:
                    link = f"[{old}]({group['archive']}#{item['anchor']})"
                    if f"[[{old}]" in content or f"]([{old}]" in content:
                        raise AssertionError(f"Nested Markdown link in {file}: {old}")
                    if f"]({old})" in content:
                        raise AssertionError(f"Old deleted Markdown link in {file}: {old}")
                    if link not in content:
                        raise AssertionError(f"Stale unlinked source name in {file}: {old}")
    print(f"OK: {len(seen)} original audit Git blobs unchanged; live links checked")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
