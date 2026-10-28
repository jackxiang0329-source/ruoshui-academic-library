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


def verify() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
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
    print("OK: 17 archived reports match historical SHA, order, and links")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, KeyError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
