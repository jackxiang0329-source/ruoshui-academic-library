#!/usr/bin/env python3
"""Audit legacy translated-book migration inventory without changing book sources.
Run: python3 scripts/verify_legacy_migration.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "docs/legacy-translation-inventory-2026-10-26.json"


def check():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    books = data["books"]
    assert len(books) == data["books_count"] == data["canonical_project_count"] == 14
    assert len({b["target"] for b in books}) == len(books), "duplicate canonical targets"
    assert all(b["target"].startswith("books/") and ".." not in Path(b["target"]).parts for b in books)
    assert sum(b["file_count"] for b in books) == data["source_files"]
    assert sum(b["copied_file_count"] for b in books) == data["migrated_original_files"]
    assert sum(b["missing_file_count"] for b in books) == data["remaining_original_files"]
    assert data["source_files"] == data["migrated_original_files"] + data["remaining_original_files"]
    assert sum(not b["missing_file_count"] for b in books) == data["complete_file_migrations"]
    assert sum(bool(b["missing_file_count"]) for b in books) == data["partially_copied_projects"]
    for book in books:
        target = ROOT / book["target"]
        assert target.is_dir(), f"missing project directory: {target}"
        assert (target / ".migration-pending").is_file(), f"missing release gate: {target}"
        assert book["copied_file_count"] + book["missing_file_count"] == book["file_count"], book["target"]
        assert len(book["missing_file_details"]) == book["missing_file_count"], book["target"]
        for missing in book["missing_file_details"]:
            sha = missing["git_blob_sha"]
            assert len(sha) == 40 and all(c in "0123456789abcdef" for c in sha)
            assert missing["bytes"] > 0
            assert not (target / missing["path"]).exists(), f"stale missing-file inventory: {missing['path']}"
    print(f"PASS: {len(books)} projects; {data['migrated_original_files']}/{data['source_files']} migrated; {data['remaining_original_files']} source-only; release gates present")


if __name__ == "__main__":
    check()
