#!/usr/bin/env python3
"""Dependency-free integrity gate for all 127 byte-exact archived QA programs.

This gate invokes each archive's existing --verify-only entrypoint and never
executes its mathematical tests, reads original copyrighted PDFs, or builds
XeLaTeX. Each archive checks its recorded historical Git blob SHA-1 and UTF-8
byte size; some also AST-parse originals. The return code is authoritative.

Usage:
  python3 scripts/verify_python_qa_archives.py
  python3 scripts/verify_python_qa_archives.py --list
  python3 scripts/verify_python_qa_archives.py --only books/mooculus-calculus-zh/qa_remaining_archive.py
  python3 scripts/verify_python_qa_archives.py --self-test
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
# Path -> number of original SHA-checked scripts, NOT source/PDF validations.
ARCHIVES = {
    "books/aksoy-real-complex-analysis-zh/qa_sixpass_01_05_archive.py": 5,
    "books/aksoy-real-complex-analysis-zh/qa_sixpass_05_followups.py": 10,
    "books/aksoy-real-complex-analysis-zh/qa_sixpass_06_archive.py": 3,
    "books/icons-of-mathematics-zh/tools/verify_source_archive.py": 4,
    "books/math-made-visual-cn/validate_source_and_figures_archive.py": 6,
    "books/math-made-visual-cn/validate_strict_math_archive.py": 5,
    "books/mathematical-space-odyssey-zh/qa/verify_ch01_figures_archive.py": 3,
    "books/mathematical-space-odyssey-zh/qa/verify_chapters_02_06_archive.py": 5,
    "books/mathematical-space-odyssey-zh/qa/verify_chapters_07_10_archive.py": 4,
    "books/mathematical-space-odyssey-zh/qa/verify_solutions_archive.py": 3,
    "books/mathematical-space-odyssey-zh/qa/verify_solutions_figures_early_archive.py": 4,
    "books/mathematical-space-odyssey-zh/qa/verify_solutions_figures_late_archive.py": 3,
    "books/mathematical-tapas-zh/qa/verify_volume1_batches.py": 8,
    "books/mathematical-tapas-zh/qa/verify_volume1_special_archive.py": 6,
    "books/mathematical-tapas-zh/qa/verify_volume2_batches.py": 13,
    "books/mooculus-calculus-zh/qa_math_post6_archive.py": 3,
    "books/mooculus-calculus-zh/qa_math_rounds.py": 6,
    "books/mooculus-calculus-zh/qa_remaining_archive.py": 6,
    "books/proofs-long-form-zh/qa/verify_chapters_archive.py": 12,
    "books/slinko-algebra-for-applications-zh/qa/audit_ch11_math_archive.py": 4,
    "books/slinko-algebra-for-applications-zh/qa/audit_eight_pass_archive.py": 8,
    "books/slinko-algebra-for-applications-zh/qa/audit_six_round_archive.py": 6,
}
EXPECTED_ARCHIVES = 22
EXPECTED_ORIGINALS = 127


def validate_manifest() -> None:
    if len(ARCHIVES) != EXPECTED_ARCHIVES or sum(ARCHIVES.values()) != EXPECTED_ORIGINALS:
        raise ValueError("Archived QA inventory count changed; update the manifest")
    if any(not p.startswith("books/") or ".." in Path(p).parts or
           Path(p).is_absolute() or not p.endswith(".py") for p in ARCHIVES):
        raise ValueError("Unsafe archive path in QA inventory")


def run_checks(root: Path, entries: dict[str, int], timeout: int = 45) -> bool:
    failed = []
    passed = 0
    originals = 0
    for name, count in entries.items():
        path = root / name
        if not path.is_file():
            failed.append((name, "missing archive"))
            print(f"FAIL {name}: missing archive", flush=True)
            continue
        try:
            proc = subprocess.run(
                [sys.executable, "-B", str(path), "--verify-only"],
                cwd=root, text=True, capture_output=True, timeout=timeout,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            failed.append((name, str(exc)))
            print(f"FAIL {name}: {exc}", flush=True)
            continue
        if proc.returncode:
            details = (proc.stderr or proc.stdout).strip()[-1200:]
            failed.append((name, details or f"exit code {proc.returncode}"))
            print(f"FAIL {name}: {details or proc.returncode}", flush=True)
            continue
        passed += 1
        originals += count
        print(f"PASS {name} ({count} original programs)", flush=True)
    print(f"Archive integrity: {passed}/{len(entries)} archives; "
          f"{originals}/{sum(entries.values())} original programs", flush=True)
    if failed:
        print(f"FAIL: {len(failed)} archive integrity checks", file=sys.stderr)
    return not failed


def self_test() -> None:
    """Synthetic process test: success, nonzero mathematical failure, missing."""
    with TemporaryDirectory(prefix="archive_gate_selftest_") as tmp:
        root = Path(tmp)
        good = root / "books" / "qa_ok.py"
        good.parent.mkdir()
        good.write_text(
            "import sys\nassert sys.argv[1:] == ['--verify-only']\n"
            "print('ARCHIVE PASS')\n", encoding="utf-8"
        )
        bad = root / "books" / "qa_fail.py"
        bad.write_text("raise SystemExit(3)\n", encoding="utf-8")
        assert run_checks(root, {"books/qa_ok.py": 1})
        assert not run_checks(root, {"books/qa_fail.py": 1})
        assert not run_checks(root, {"books/qa_missing.py": 1})
    print("Synthetic archive-gate self-test: PASS (success/failure/missing)", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="Show all QA source archives")
    parser.add_argument("--only", action="append", metavar="REPO_PATH",
                        help="Verify one archive; repeat to select several")
    parser.add_argument("--self-test", action="store_true",
                        help="Run isolated synthetic success/failure tests")
    args = parser.parse_args()
    validate_manifest()
    if args.self_test:
        self_test()
        return 0
    if args.list:
        for name, count in ARCHIVES.items():
            print(f"{count:2} {name}")
        print(f"TOTAL: {len(ARCHIVES)} archives / {sum(ARCHIVES.values())} originals")
        return 0
    names = args.only or list(ARCHIVES)
    if any(n not in ARCHIVES for n in names):
        parser.error("unknown archived QA path")
    entries = {name: ARCHIVES[name] for name in names}
    return 0 if run_checks(ROOT, entries) else 1


if __name__ == "__main__":
    sys.exit(main())
