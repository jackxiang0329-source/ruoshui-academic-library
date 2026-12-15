#!/usr/bin/env python3
"""Regression tests for the 14-project migration reconciliation gate."""
import copy
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from verify_legacy_migration import REQUIRED_PROJECT_FILES, audit, safe_relative
from verify_legacy_migration import load_manifest, read_archive, SOURCES


class LegacyMigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        folder = self.root / "books" / "example"
        folder.mkdir(parents=True)
        for name in REQUIRED_PROJECT_FILES:
            (folder / name).write_text("fixture\n", encoding="utf-8")
        self.inv = {
            "schema_version": 2, "source": "private/source",
            "destination": "private/destination", "source_main_commit": "1" * 40,
            "books_count": 1, "canonical_project_count": 1, "source_files": 2,
            "migrated_original_files": 1, "copied_original_files": 1,
            "remaining_original_files": 1, "still_in_source_only": 1,
            "complete_file_migrations": 0, "partially_copied_projects": 1,
            "books": [{
                "name": "Original", "target": "books/example",
                "source_tree_sha": "2" * 40,
                "unreviewed_marker_present": True, "file_count": 2,
                "copied_file_count": 1, "missing_file_count": 1,
                "missing_file_details": [{
                    "path": "archive/old.pdf", "git_blob_sha": "4" * 40,
                    "bytes": 100,
                }],
            }],
        }
        self.manifest = {
            "schema_version": 1, "source_repo": "private/source",
            "target_repo": "private/destination", "source_commit": "1" * 40,
            "counts": {"projects": 1, "source_files": 2,
                       "present_in_target": 1, "retained_in_source": 1},
            "files": [
                {"source_project": "Original", "source_path": "chapters/a.tex",
                 "target_path": "books/example/chapters/a.tex",
                 "blob_sha": "3" * 40, "bytes": 10, "status": "copied_verified"},
                {"source_project": "Original", "source_path": "archive/old.pdf",
                 "target_path": "books/example/archive/old.pdf",
                 "blob_sha": "4" * 40, "bytes": 100, "status": "retained_in_source"},
            ],
        }

    def test_valid_inventory_passes(self):
        self.assertIn("1/2 file records", audit(self.root, self.inv, self.manifest))

    def test_changed_missing_blob_hash_is_rejected(self):
        self.inv["books"][0]["missing_file_details"][0]["git_blob_sha"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "Missing files/SHA/sizes differ"):
            audit(self.root, self.inv, self.manifest)

    def test_release_gate_cannot_be_removed(self):
        (self.root / "books/example/.migration-pending").unlink()
        with self.assertRaisesRegex(ValueError, "Missing required project file"):
            audit(self.root, self.inv, self.manifest)

    def test_migrated_file_count_drift_is_rejected(self):
        self.inv["books"][0]["copied_file_count"] = 2
        with self.assertRaisesRegex(ValueError, "File count mismatch"):
            audit(self.root, self.inv, self.manifest)

    def test_duplicate_blob_target_is_rejected(self):
        self.manifest["files"][1]["target_path"] = "books/example/chapters/a.tex"
        with self.assertRaisesRegex(ValueError, "Duplicate blob target"):
            audit(self.root, self.inv, self.manifest)

    def test_invalid_source_mapping_is_rejected(self):
        self.manifest["files"][0]["source_project"] = "Incorrect source"
        with self.assertRaisesRegex(ValueError, "Source project mismatch"):
            audit(self.root, self.inv, self.manifest)

    def test_retained_file_now_present_requires_manifest_update(self):
        archive = self.root / "books/example/archive/old.pdf"
        archive.parent.mkdir(parents=True)
        archive.write_bytes(b"test")
        with self.assertRaisesRegex(ValueError, "formerly missing file exists"):
            audit(self.root, self.inv, self.manifest)

    def test_combined_legacy_manifest_is_byte_exact(self):
        archive = read_archive()
        self.assertEqual(set(archive["sources"]), set(SOURCES))
        inv = load_manifest("inventory")
        blobs = load_manifest("blobs")
        self.assertEqual(inv["books_count"], blobs["counts"]["projects"])
        self.assertEqual(inv["source_files"], len(blobs["files"]))
        self.assertEqual(len(blobs["files"]), 714)
        self.assertEqual(blobs["counts"]["retained_in_source"], 18)

    def test_copied_blob_checker_reads_restored_manifest(self):
        from verify_legacy_migration import verify_copied_legacy_blobs
        with patch("verify_legacy_migration.load_manifest",
                   side_effect=RuntimeError("archived-blob-manifest-loaded")) as reader:
            with self.assertRaisesRegex(RuntimeError, "archived-blob-manifest-loaded"):
                verify_copied_legacy_blobs()
            reader.assert_called_once_with("blobs")

    def test_unsafe_paths_are_rejected(self):
        for invalid in ("../escape.tex", "books//example/file.tex",
                        "./file.tex", "books\\example\\file.tex"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    safe_relative(invalid)


if __name__ == "__main__":
    unittest.main()
