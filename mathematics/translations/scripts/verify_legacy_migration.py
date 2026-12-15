#!/usr/bin/env python3
"""Cross-check legacy migration inventory against the 714-file provenance manifest.

This is a non-publishing structural gate. Use the same file for the former
independent 714-source SHA audit (--verify-blobs-only).
Run: python3 scripts/verify_legacy_migration.py
"""
from __future__ import annotations

import argparse
import json
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "docs/legacy-translation-archive-2026-10-26.json"
MANIFEST = ARCHIVE
SOURCES = {
    "inventory": (
        "docs/legacy-translation-inventory-2026-10-26.json",
        "c65e78c2f0f3ca825aac6ac3d0faa645cfda1ffa", 10523
    ),
    "blobs": (
        "docs/legacy-translation-blobs-2026-10-26.json",
        "b794e27894107a44395e41b41008a181e26b0763", 259626
    ),
}


def read_archive() -> dict:
    content = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    if content.get("schema_version") != 1 or set(content.get("sources", {})) != set(SOURCES):
        raise ValueError("Legacy combined archive layout differs")
    return content


def load_manifest(kind: str) -> dict:
    if kind not in SOURCES:
        raise KeyError(kind)
    archive = read_archive()
    original_path, old_sha, old_bytes = SOURCES[kind]
    part = archive["sources"][kind]
    if (part.get("original_path"), part.get("git_blob_sha"), part.get("bytes")) != (
        original_path, old_sha, old_bytes
    ):
        raise ValueError(f"Legacy manifest metadata differs: {kind}")
    raw = part.get("raw_json")
    if not isinstance(raw, str):
        raise ValueError(f"Legacy JSON body missing: {kind}")
    data = raw.encode("utf-8")
    if len(data) != old_bytes:
        raise ValueError(f"Legacy manifest byte count differs: {kind}")
    sha = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if sha != old_sha:
        raise ValueError(f"Legacy manifest Git Blob SHA differs: {kind}")
    if (ROOT / original_path).exists():
        raise ValueError(f"Obsolete manifest path still present: {original_path}")
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError(f"Legacy manifest is not a JSON object: {kind}")
    return parsed


def verify_archive() -> None:
    inventory = load_manifest("inventory")
    blobs = load_manifest("blobs")
    if not (inventory["source_files"] == blobs["counts"]["source_files"] == 714):
        raise ValueError("Legacy source count mismatches")
    if not (inventory["books_count"] == blobs["counts"]["projects"] == 14):
        raise ValueError("Legacy project count mismatches")
    if len(blobs["files"]) != 714:
        raise ValueError("Legacy file list truncated")
    print("PASS: historical inventory and 714-source blob manifest restored exactly; two original Git SHAs match.")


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


# Original standalone checker SHA df571ff03a0d2df86e1dfafb05da3b1c6018f70f;
# functionality consolidated here with its unchanged source-file SHA comparisons.
def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    digest = hashlib.sha1()
    digest.update(b"blob " + str(len(data)).encode("ascii") + b"\0")
    digest.update(data)
    return digest.hexdigest()


def verify_copied_legacy_blobs(root: Path = ROOT) -> int:
    if not MANIFEST.is_file():
        print("Legacy manifest absent on this branch: skipped.")
        return 0

    obj = load_manifest("blobs")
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
        target = root.joinpath(*relpath.parts)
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
            if not (root / "books" / book / rel).is_file():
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



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-blobs-only", action="store_true")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    if args.verify_blobs_only:
        try:
            return verify_copied_legacy_blobs(args.root)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print(f"Legacy SHA audit error: {exc}", file=sys.stderr)
            return 1
    try:
        inv = load_manifest("inventory")
        manifest = load_manifest("blobs")
        print(audit(args.root, inv, manifest))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Legacy inventory cross-check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
