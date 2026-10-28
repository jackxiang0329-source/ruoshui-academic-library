#!/usr/bin/env python3
"""Check exact Git blob preservation and TeX input wiring after figure consolidation."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "qa_figure_merge_manifest.json"


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def verify() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    deleted = set()
    for group in manifest["groups"]:
        target = ROOT / group["target"]
        if not target.is_file():
            raise AssertionError(f"Missing consolidated TeX: {target}")
        data = target.read_bytes()
        cursor = 0
        for source in group["sources"]:
            name = source["path"]
            begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
            end = f"% END ORIGINAL: {name}\n".encode("utf-8")
            if data.count(begin) != 1 or data.count(end) != 1:
                raise AssertionError(f"Duplicate or missing provenance markers: {name}")
            first = data.find(begin, cursor)
            if first < cursor:
                raise AssertionError(f"Original source order changed: {name}")
            start = first + len(begin)
            stop = data.find(end, start)
            if stop < 0:
                raise AssertionError(f"No end marker: {name}")
            payload = data[start:stop]
            actual = git_blob_sha(payload)
            if actual != source["git_blob_sha"]:
                raise AssertionError(f"Original TeX changed: {name}: {actual}")
            cursor = stop + len(end)
            if name != group["target"]:
                if (ROOT / name).exists():
                    raise AssertionError(f"Redundant source still present: {name}")
                deleted.add(name)

    for driver, expected in manifest["drivers"].items():
        text = (ROOT / driver).read_text(encoding="utf-8")
        active = re.findall(r"(?m)^[ \t]*\\input\s*\{([^}]+)\}", text)
        for target in expected:
            if active.count(target) != 1:
                raise AssertionError(f"{driver}: required input not unique: {target}")
        for old in deleted:
            if old in active:
                raise AssertionError(f"{driver}: dangling input to deleted TeX: {old}")

    print(f"OK: {sum(len(g['sources']) for g in manifest['groups'])} original TeX blobs unchanged, "
          f"{len(deleted)} redundant sources absent, drivers rewired.")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
