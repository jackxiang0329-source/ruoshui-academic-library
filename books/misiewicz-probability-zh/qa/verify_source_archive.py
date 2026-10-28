#!/usr/bin/env python3
"""Check archived probability QA reports against historical Git blob SHA values."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "qa/source-archive-manifest.json"


def git_blob(data: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\x00" + data
    ).hexdigest()


def verify() -> None:
    info = json.loads(MANIFEST.read_text(encoding="utf-8"))
    sources = []
    for group in info["groups"]:
        archive = ROOT / group["archive"]
        if not archive.is_file():
            raise AssertionError(f"Missing archive: {archive}")
        content = archive.read_bytes()
        cursor = 0
        for source in group["sources"]:
            name = source["path"]
            begin = f"<!-- BEGIN ORIGINAL {name} -->\n".encode("utf-8")
            end = f"<!-- END ORIGINAL {name} -->\n".encode("utf-8")
            if content.count(begin) != 1 or content.count(end) != 1:
                raise AssertionError(f"Missing or duplicated markers: {name}")
            a = content.find(begin, cursor)
            if a < cursor:
                raise AssertionError(f"Archived order changed: {name}")
            a += len(begin)
            b = content.find(end, a)
            if b < a:
                raise AssertionError(f"Closing marker missing: {name}")
            original = content[a:b]
            if source.get("separator_lf"):
                if not original.endswith(b"\n"):
                    raise AssertionError(f"Missing optional separator: {name}")
                original = original[:-1]
            if git_blob(original) != source["sha"]:
                raise AssertionError(f"Git blob SHA differs: {name}")
            if (ROOT / name).exists():
                raise AssertionError(f"Obsolete separate file remains: {name}")
            sources.append(source)
            cursor = b + len(end)
    if len(sources) != 19 or len({s["path"] for s in sources}) != 19:
        raise AssertionError("Expected 19 unique original QA documents")
    for basename in ("progress.md", "quality-check.md"):
        text = (ROOT / basename).read_text(encoding="utf-8")
        for group in info["groups"]:
            for source in group["sources"]:
                dest = f"({group['archive']}#{source['anchor']})"
                if dest not in text and basename == "progress.md":
                    raise AssertionError(f"Progress navigation missing: {dest}")
    print("OK: 19 original Markdown Git blobs and current navigation verified")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
