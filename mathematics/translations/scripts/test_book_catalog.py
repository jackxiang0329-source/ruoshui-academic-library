#!/usr/bin/env python3
"""Regression tests: any new book directory must be registered in the catalog."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import update_book_catalog as catalog


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "books").mkdir()
        self.patch_root = patch.object(catalog, "ROOT", self.root)
        self.patch_root.start()
        self.addCleanup(self.patch_root.stop)
        self.book = self.root / "books" / "sample-math-zh"
        self.book.mkdir()
        for name in ("README.md", "main.tex", "progress.md", "quality-check.md"):
            (self.book / name).write_text("sample", encoding="utf-8")
        self.entry = {
            "id": "sample-math-zh",
            "title_zh": "示例数学书",
            "title_en": "Sample Mathematics",
            "authors": ["Example Author"],
            "subject": "数学",
            "summary": "示例内容简介",
            "status": "初译中",
            "qa": "待核验",
            "progress_path": "books/sample-math-zh/progress.md",
            "qa_path": "books/sample-math-zh/quality-check.md",
            "notes": "单元测试示例",
        }
        self.data = {"schema_version": 1, "last_checked": "2026-10-22", "books": [self.entry]}

    def test_existing_registered_book_passes(self):
        catalog.validate(self.data)

    def test_new_unregistered_book_directory_fails(self):
        (self.root / "books" / "second-book").mkdir()
        with self.assertRaisesRegex(ValueError, "second-book"):
            catalog.validate(self.data)

    def test_new_unregistered_project_without_main_tex_fails(self):
        (self.root / "books" / "new-translation").mkdir()
        (self.root / "books" / "new-translation" / "README.md").write_text("new", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "new-translation"):
            catalog.validate(self.data)

    def test_registered_project_missing_entrypoint_fails(self):
        (self.book / "main.tex").unlink()
        with self.assertRaisesRegex(ValueError, "main.tex"):
            catalog.validate(self.data)

    def test_missing_bilingual_metadata_fails(self):
        self.entry["title_en"] = ""
        with self.assertRaisesRegex(ValueError, "title_en"):
            catalog.validate(self.data)

    def test_duplicate_id_fails(self):
        self.data["books"].append(dict(self.entry))
        with self.assertRaisesRegex(ValueError, "Duplicate book-id"):
            catalog.validate(self.data)

    def test_progress_path_must_be_inside_own_book(self):
        self.entry["progress_path"] = "books/other/progress.md"
        with self.assertRaisesRegex(ValueError, "invalid project link"):
            catalog.validate(self.data)


    def test_removed_qa_report_path_fails(self):
        """A merged-away QA report must not remain the catalog target."""
        self.entry["qa_path"] = "books/sample-math-zh/qa/removed-report.md"
        with self.assertRaisesRegex(ValueError, "invalid project link"):
            catalog.validate(self.data)

    def test_render_uses_canonical_repo_and_qa_path(self):
        """The generated catalog must not emit redirected legacy repo links."""
        rendered = catalog.render(self.data)
        self.assertIn("https://github.com/jackxiang0329-source/ruoshui-academic-library/actions", rendered)
        self.assertIn("https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations", rendered)
        self.assertNotIn("https://github.com/jackxiang0329-source/ruoshui_math_tran/actions", rendered)
        self.assertNotIn("https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/translations", rendered)
        self.assertIn("(books/sample-math-zh/quality-check.md)", rendered)
        self.assertNotIn("github.com/jackxiang0329-source/math_tran/", rendered)


if __name__ == "__main__":
    unittest.main()
