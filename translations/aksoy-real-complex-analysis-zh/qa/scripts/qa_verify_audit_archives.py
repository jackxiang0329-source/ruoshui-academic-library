#!/usr/bin/env python3
"""Verify no-loss archiving of Aksoy mathematics audits by original Git blob hash."""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parents[1]
REPORTS = SCRIPTS.parent / "reports"
MANIFEST = SCRIPTS / "qa_audit_archive_manifest.json"
CURRENT_INDEXES = (
    "PROGRESS.md",
    "qa/reports/QA_EIGHT_ROUNDS_CONTROL.md",
    "qa/reports/QA_EIGHT_PAGE_LEDGER.md",
    "ERRATA.md",
    "qa/reports/QUALITY_AUDIT_SIXPASS.md",
    "README.md",
)


def blob_sha(content: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()



def verify_publication_standards_archive() -> None:
    """Restore three independent editorial guidance Git blobs byte-for-byte."""
    archive = REPORTS / "PUBLICATION_STANDARDS_ARCHIVE.md"
    data = archive.read_bytes()
    originals = (
        ("PUBLICATION_EDITORIAL_STANDARD.md", "bc60626bab39712f2f0070a1f033936f66d0b6a1", 6000),
        ("PUBLICATION_STYLE.md", "8b0fac8bdfa993e6b6805c9fef3f60a8df14db3c", 4128),
        ("PUBLICATION_STYLE_GUIDE.md", "fa5b024ed4ca072a66375ba31e6fd43b3b52b342", 4365),
    )
    assert data.count(b"<!-- AKSOY_PUB_BEGIN ") == len(originals)
    assert data.count(b"<!-- AKSOY_PUB_END ") == len(originals)
    cursor = 0
    for name, sha, count in originals:
        begin = f"<!-- AKSOY_PUB_BEGIN name={name} sha={sha} bytes={count} -->\n".encode()
        end = f"\n<!-- AKSOY_PUB_END name={name} -->".encode()
        at = data.find(begin, cursor)
        assert at >= cursor, ("Missing or reordered original publication guide", name)
        start = at + len(begin)
        raw = data[start:start+count]
        assert len(raw) == count and data[start+count:start+count+len(end)] == end, name
        assert blob_sha(raw) == sha, ("Original publication guide hash changed", name)
        assert not (ROOT / name).exists() and not (REPORTS / name).exists(), ("Old standalone publication guide remains", name)
        cursor = start + count + len(end)
    assert data[cursor:].strip() == b"", "Unexpected trailing publication archive content"
    for filename in ("README.md", "PROGRESS.md"):
        document = (ROOT / filename).read_text(encoding="utf-8")
        for name, _, _ in originals:
            assert f"]({name})" not in document, ("Broken legacy publication link", filename, name)

def verify() -> None:
    doc = json.loads(MANIFEST.read_text(encoding="utf-8"))
    complete_name = doc["complete_archive"]
    complete_path = REPORTS / complete_name
    data = complete_path.read_bytes()
    assert len(doc["historic_archive_groups"]) == len(doc["groups"]) == 5
    cursor = 0
    for entry in doc["historic_archive_groups"]:
        old_name, sha, size = entry["path"], entry["sha"], entry["bytes"]
        begin = (
            f"<!-- BEGIN HISTORIC ARCHIVE {old_name} SHA {sha} "
            f"BYTES {size} -->\n"
        ).encode("utf-8")
        end = f"<!-- END HISTORIC ARCHIVE {old_name} -->\n".encode("utf-8")
        assert data.count(begin) == data.count(end) == 1, old_name
        marker = data.find(begin, cursor)
        assert marker >= cursor, ("Archive group order changed", old_name)
        start = marker + len(begin)
        original = data[start:start + size]
        assert len(original) == size and original.endswith(b"\n"), old_name
        assert data[start + size:start + size + len(end)] == end, old_name
        assert blob_sha(original) == sha, ("Historical archive Git SHA differs", old_name)
        assert not (ROOT / old_name).exists() and not (REPORTS / old_name).exists(), ("Redundant archive still exists", old_name)
        cursor = start + size + len(end)
    assert data[cursor:].strip() == b"", "Unexpected extra content after archives"
    seen = set()
    for group in doc["groups"]:
        assert group["archive"] == complete_name, "Split archive path persists"
        archive = REPORTS / group["archive"]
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
            if (ROOT / path).exists() or (REPORTS / path).exists():
                raise AssertionError(f"Redundant file not removed: {path}")
            cursor = b + len(end)
    if len(seen) != 32:
        raise AssertionError(f"Expected 32 original reports, found {len(seen)}")
    for file in CURRENT_INDEXES:
        path = ROOT / file
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        for group in doc["groups"]:
            for item in group["sources"]:
                old = item["path"]
                if old in content:
                    target = Path(os.path.relpath(REPORTS / group["archive"], path.parent)).as_posix()
                    link = f"[{old}]({target}#{item['anchor']})"
                    if f"[[{old}]" in content or f"]([{old}]" in content:
                        raise AssertionError(f"Nested Markdown link in {file}: {old}")
                    if f"]({old})" in content:
                        raise AssertionError(f"Old deleted Markdown link in {file}: {old}")
                    if link not in content:
                        raise AssertionError(f"Stale unlinked source name in {file}: {old}")
    verify_publication_standards_archive()
    print(f"OK: {len(doc['historic_archive_groups'])} historic archive Git blobs + "
          f"{len(seen)} original audit Git blobs unchanged; live links checked")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
