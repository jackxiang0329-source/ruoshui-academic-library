#!/usr/bin/env python3
"""Validate exact Markdown archives with historical Git blob SHA-1."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "qa_math_audit_archive_manifest.json"


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()



def verify_outer_archives(manifest: dict) -> None:
    """Exact Git SHA restoration for the four former higher-level archives."""
    outer = manifest["outer_archive"]
    path = ROOT / outer["path"]
    data = path.read_bytes()
    assert data.count(b"<!-- GALOIS_QA_BEGIN ") == len(outer["sources"])
    assert data.count(b"<!-- GALOIS_QA_END ") == len(outer["sources"])
    cursor = 0
    for source in outer["sources"]:
        name, sha, count = source["path"], source["git_blob_sha"], source["bytes"]
        begin = f"<!-- GALOIS_QA_BEGIN name={name} sha={sha} bytes={count} -->\n".encode()
        end = f"\n<!-- GALOIS_QA_END name={name} -->".encode()
        at = data.find(begin, cursor)
        assert at >= cursor, ("Missing or reordered outer archive", name)
        start = at + len(begin)
        raw = data[start:start+count]
        assert len(raw) == count and data[start+count:start+count+len(end)] == end, name
        assert git_blob_sha(raw) == sha, ("Old outer Git Blob SHA changed", name)
        assert not (ROOT / name).exists(), ("Stale standalone QA archive", name)
        cursor = start + count + len(end)
    assert not data[cursor:].strip(), "Trailing unexpected outer archive content"
    for group in manifest["groups"]:
        assert group["archive"] == outer["path"], "Old archive pointer remains"
    control = (ROOT / "qa-second-pass-six-rounds.md").read_text(encoding="utf-8")
    for source in outer["sources"]:
        assert f"]({source['path']}" not in control, ("Stale control link", source["path"])

def verify() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    verify_outer_archives(manifest)
    names = []
    for group in manifest["groups"]:
        archive = ROOT / group["archive"]
        if not archive.is_file():
            raise AssertionError(f"Missing archive: {archive}")
        data = archive.read_bytes()
        cursor = 0
        for item in group["sources"]:
            name = item["path"]
            begin_marker = f"<!-- BEGIN ORIGINAL: {name} -->\n".encode("utf-8")
            end_marker = f"<!-- END ORIGINAL: {name} -->\n".encode("utf-8")
            if data.count(begin_marker) != 1 or data.count(end_marker) != 1:
                raise AssertionError(f"Missing or duplicate marker: {name}")
            start = data.find(begin_marker, cursor)
            if start < cursor:
                raise AssertionError(f"Original document reordered: {name}")
            start += len(begin_marker)
            stop = data.find(end_marker, start)
            if stop < start:
                raise AssertionError(f"Missing closing marker: {name}")
            payload = data[start:stop]
            if item.get("added_separator_newline"):
                if not payload.endswith(b"\n"):
                    raise AssertionError(f"Separator newline missing: {name}")
                payload = payload[:-1]
            if git_blob_sha(payload) != item["git_blob_sha"]:
                raise AssertionError(f"Original report modified: {name}")
            if (ROOT / name).exists():
                raise AssertionError(f"Old standalone file still present: {name}")
            cursor = stop + len(end_marker)
            names.append(name)
    if len(names) != 17 or len(set(names)) != 17:
        raise AssertionError("Expected 17 unique archived reports")
    control = (ROOT / "qa-second-pass-six-rounds.md").read_text(encoding="utf-8")
    for name in names:
        if name in control and f"[{name}]" not in control:
            raise AssertionError(f"Unmigrated report link: {name}")
    print("OK: 4 former outer QA archive blobs + 17 nested reports retain exact SHA/order/links")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, KeyError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
