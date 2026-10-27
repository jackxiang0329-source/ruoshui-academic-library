#!/usr/bin/env python3
"""Cross-check legacy migration inventory against the 714-file provenance manifest.

This is a non-publishing structural gate. The independent SHA auditor
(scripts/verify_legacy_translation_sha.py) verifies the copied file bytes.
Run: python3 scripts/verify_legacy_migration.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "docs/legacy-translation-inventory-2026-10-26.json"
BLOBS = ROOT / "docs/legacy-translation-blobs-2026-10-26.json"
SHA_RE = re.compile(r"[0-9a-f]{40}\Z")
REQUIRED_PROJECT_FILES = (
    ".migration-pending", "main.tex", "README.md",
    "progress.md", "quality-check.md",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def safe_relative(path: str, prefix: str | None = None) -> PurePosixPath:
    require(isinstance(path, str) and bool(path), "Missing path")
    require("\\" not in path, f"Non-POSIX path: {path!r}")
    result = PurePosixPath(path)
    require(not result.is_absolute() and ".." not in result.parts and
            "." not in path.split("/") and
            "" not in path.split("/"), f"Unsafe path: {path!r}")
    if prefix is not None:
        require(len(result.parts) >= 3 and result.parts[0] == "books" and
                result.parts[1] == prefix, f"Unexpected target book: {path!r}")
    return result


def audit(root: Path, inv: dict, provenance: dict) -> str:
    require(inv.get("schema_version") == 2, "Wrong inventory schema")
    require(provenance.get("schema_version") == 1, "Wrong blob manifest schema")
    require(inv.get("source") == provenance.get("source_repo"), "Source repository mismatch")
    require(inv.get("destination") == provenance.get("target_repo"), "Destination repository mismatch")
    require(inv.get("source_main_commit") == provenance.get("source_commit"), "Source commit mismatch")

    books = inv["books"]
    require(isinstance(books, list) and len(books) == inv["books_count"] ==
            inv["canonical_project_count"], "Project count mismatch")
    require(len(books) == provenance["counts"]["projects"], "Manifest project count mismatch")
    by_target: dict[str, dict] = {}
    for book in books:
        book_id = book["target"]
        parts = PurePosixPath(book_id).parts
        require(len(parts) == 2 and parts[0] == "books" and
                re.fullmatch(r"[a-z0-9_-]+", parts[1]) is not None,
                f"Invalid canonical target: {book_id!r}")
        require(book_id not in by_target, f"Duplicate canonical target: {book_id}")
        by_target[book_id] = book
        require(SHA_RE.fullmatch(book["source_tree_sha"]) is not None,
                f"Invalid source tree SHA: {book_id}")
        require(book.get("unreviewed_marker_present") is True,
                f"Inventory wrongly permits publication: {book_id}")
        project = root / book_id
        for required in REQUIRED_PROJECT_FILES:
            require((project / required).is_file(),
                    f"Missing required project file: {book_id}/{required}")
        require(book["copied_file_count"] + book["missing_file_count"] ==
                book["file_count"], f"File count mismatch: {book_id}")
        require(len(book["missing_file_details"]) == book["missing_file_count"],
                f"Missing list count mismatch: {book_id}")

    files = provenance["files"]
    counts = provenance["counts"]
    require(len(files) == counts["source_files"] == inv["source_files"],
            "Source count mismatch between manifests")
    require(counts["present_in_target"] == inv["migrated_original_files"] ==
            inv["copied_original_files"], "Copied count mismatch")
    require(counts["retained_in_source"] == inv["remaining_original_files"] ==
            inv["still_in_source_only"], "Source-only count mismatch")
    require(counts["source_files"] == counts["present_in_target"] +
            counts["retained_in_source"], "Unaccounted source files")
    require(inv["complete_file_migrations"] + inv["partially_copied_projects"] ==
            len(books), "Complete/partial book count mismatch")

    actual_copied: Counter[str] = Counter()
    actual_missing: dict[str, dict[str, tuple[str, int]]] = {}
    target_paths: set[str] = set()
    for item in files:
        path = item["target_path"]
        rel = safe_relative(path)
        book_id = "/".join(rel.parts[:2])
        require(book_id in by_target, f"Unregistered blob target: {path}")
        require(path not in target_paths, f"Duplicate blob target: {path}")
        target_paths.add(path)
        book = by_target[book_id]
        require(item["source_project"] == book["name"],
                f"Source project mismatch: {path}")
        source_rel = safe_relative(item["source_path"])
        require(tuple(rel.parts[2:]) == source_rel.parts,
                f"Source/target relative paths differ: {path}")
        require(SHA_RE.fullmatch(item["blob_sha"]) is not None and
                isinstance(item["bytes"], int) and item["bytes"] >= 0,
                f"Invalid blob metadata: {path}")
        if item["status"] == "copied_verified":
            actual_copied[book_id] += 1
        elif item["status"] == "retained_in_source":
            require(item["bytes"] > 0, f"Empty retained archive: {path}")
            actual_missing.setdefault(book_id, {})[item["source_path"]] = (
                item["blob_sha"], item["bytes"])
            require(not (root / path).exists(),
                    f"Manifest stale; formerly missing file exists: {path}")
        else:
            raise ValueError(f"Unknown blob status: {path}: {item['status']}")

    require(sum(actual_copied.values()) == counts["present_in_target"],
            "Manifest copied status count mismatch")
    require(sum(map(len, actual_missing.values())) == counts["retained_in_source"],
            "Manifest retained status count mismatch")
    for book_id, book in by_target.items():
        require(actual_copied[book_id] == book["copied_file_count"],
                f"Copied mismatch for {book_id}")
        observed = actual_missing.get(book_id, {})
        expected: dict[str, tuple[str, int]] = {}
        for missing in book["missing_file_details"]:
            path = missing["path"]
            safe_relative(path)
            require(path not in expected, f"Duplicate missing file: {book_id}/{path}")
            expected[path] = (missing["git_blob_sha"], missing["bytes"])
        require(observed == expected, f"Missing files/SHA/sizes differ for {book_id}")
        require(len(observed) == book["missing_file_count"], f"Missing count mismatch: {book_id}")
    require(sum(not b["missing_file_count"] for b in books) ==
            inv["complete_file_migrations"], "Completed project count mismatch")
    require(sum(bool(b["missing_file_count"]) for b in books) ==
            inv["partially_copied_projects"], "Partial project count mismatch")
    return (f"PASS: {len(books)} projects; "
            f"{counts['present_in_target']}/{counts['source_files']} file records reconciled; "
            f"{counts['retained_in_source']} archives remain in source; "
            "all publication gates present")


def main() -> int:
    try:
        inv = json.loads(INVENTORY.read_text(encoding="utf-8"))
        manifest = json.loads(BLOBS.read_text(encoding="utf-8"))
        print(audit(ROOT, inv, manifest))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Legacy inventory cross-check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
