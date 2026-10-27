#!/usr/bin/env python3
"""Audit the original Git blob SHAs of private legacy book imports."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "legacy-translation-blobs-2026-10-26.json"


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    digest = hashlib.sha1()
    digest.update(b"blob " + str(len(data)).encode("ascii") + b"\0")
    digest.update(data)
    return digest.hexdigest()


def main() -> int:
    if not MANIFEST.is_file():
        print("Legacy manifest absent on this branch: skipped.")
        return 0

    obj = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if obj.get("schema_version") != 1:
        raise ValueError("Unsupported provenance manifest schema")

    files = obj["files"]
    counts = obj["counts"]
    if len(files) != counts["source_files"] or len(files) != 714:
        raise ValueError("Source manifest count mismatch")

    seen_paths: set[str] = set()
    book_ids: set[str] = set()
    present = 0
    retained = 0
    failures: list[str] = []
    for item in files:
        relative = item["target_path"]
        relpath = PurePosixPath(relative)
        if relpath.is_absolute() or ".." in relpath.parts or len(relpath.parts) < 3 or relpath.parts[0] != "books":
            raise ValueError(f"Unsafe target path: {relative!r}")
        if relative in seen_paths:
            raise ValueError(f"Duplicate target: {relative}")
        seen_paths.add(relative)
        book_ids.add(relpath.parts[1])

        expected_sha = item["blob_sha"]
        status = item["status"]
        target = ROOT.joinpath(*relpath.parts)
        if status == "copied_verified":
            present += 1
            if not target.is_file():
                failures.append(f"MISSING {relative}")
                continue
            if target.stat().st_size != item["bytes"]:
                failures.append(f"SIZE {relative}")
                continue
            actual_sha = git_blob_sha(target)
            if actual_sha != expected_sha:
                failures.append(f"SHA {relative}: {actual_sha} != {expected_sha}")
        elif status == "retained_in_source":
            retained += 1
            if target.exists():
                failures.append(f"UNEXPECTED SOURCE-ONLY FILE {relative}")
        else:
            raise ValueError(f"Unrecognized status {status!r}: {relative}")

    if present != counts["present_in_target"] or retained != counts["retained_in_source"]:
        raise ValueError(f"Counts mismatch: {present} copied; {retained} retained")
    if len(book_ids) != counts["projects"]:
        raise ValueError(f"Unique source projects mismatch: {len(book_ids)}")
    for book in sorted(book_ids):
        for rel in (".migration-pending", "main.tex", "README.md", "progress.md", "quality-check.md"):
            if not (ROOT / "books" / book / rel).is_file():
                failures.append(f"MISSING PROJECT GATE/FILE books/{book}/{rel}")

    if failures:
        for line in failures[:50]:
            print(line, file=sys.stderr)
        if len(failures) > 50:
            print(f"... {len(failures) - 50} additional failures", file=sys.stderr)
        raise ValueError(f"Legacy import audit failed: {len(failures)} issue(s)")

    print(f"Legacy source SHA OK: {present}/{len(files)} files in {len(book_ids)} books; "
          f"{retained} historical PDF/ZIP files retained in source repository.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Legacy SHA audit error: {exc}", file=sys.stderr)
        sys.exit(1)
