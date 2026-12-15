#!/usr/bin/env python3
"""Regression test: acceptance JSON keeps exact failures and earlier results.

All scenarios use temporary synthetic QA files and a stub command. They do
not claim to run any Slinko mathematics, GAP, XeLaTeX or PDF checks.
"""
from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import run_publication_acceptance as runner


def sample_files(directory: Path, syntax_failure: bool = False) -> None:
    for i in range(1, 29):
        body = "def malformed(" if syntax_failure and i == 8 else "print('synthetic')\n"
        (directory / f"verify_synthetic_{i:02d}.py").write_text(body, encoding="utf-8")


def check_execution_failure(directory: Path) -> None:
    sample_files(directory)
    report = {}

    def simulate(argv, **kwargs):
        name = Path(argv[-1]).name
        if name == "verify_synthetic_11.py":
            raise RuntimeError("intentional execution failure")
        if name == "verify_synthetic_04.py":
            return "SKIP: real GAP runtime is not installed"
        return "synthetic success"

    with patch.object(runner, "QA", directory), patch.object(runner, "command", simulate):
        try:
            runner.run_python_regressions(report)
        except RuntimeError as exc:
            assert "intentional execution failure" in str(exc)
        else:
            raise AssertionError("synthetic QA failure was not propagated")
    checks = report["checks"]
    assert len(checks) == 11, checks
    assert [c["status"] for c in checks[:3]] == ["PASS"] * 3
    assert checks[3]["status"].startswith("SKIP:")
    assert [c["status"] for c in checks[4:10]] == ["PASS"] * 6
    assert checks[-1]["file"] == "verify_synthetic_11.py"
    assert checks[-1]["status"] == "FAIL: execution"
    assert "intentional execution failure" in checks[-1]["message"]
    assert report["current_check"] == "verify_synthetic_11.py"


def check_syntax_failure(directory: Path) -> None:
    sample_files(directory, syntax_failure=True)
    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", side_effect=AssertionError("must not execute any test")
    ):
        try:
            runner.run_python_regressions(report)
        except SyntaxError:
            pass
        else:
            raise AssertionError("syntax error was not propagated")
    assert len(report["checks"]) == 1, report
    assert report["checks"][0]["file"] == "verify_synthetic_08.py"
    assert report["checks"][0]["status"] == "FAIL: syntax"


def check_success(directory: Path) -> None:
    sample_files(directory)
    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", return_value="synthetic success"
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 28 and checks is report["checks"]
    assert all(c["status"] == "PASS" for c in checks)
    assert "current_check" not in report


def check_gap_attestation(directory: Path) -> None:
    """Synthetic successful exit without a real GAP marker must not PASS."""
    sample_files(directory)
    (directory / "verify_synthetic_08.py").rename(
        directory / "verify_appendix_gap_listings.py"
    )
    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", return_value="synthetic Python exit zero, no GAP proof"
    ):
        try:
            runner.run_python_regressions(report)
        except RuntimeError as exc:
            assert "omitted the real GAP execution marker" in str(exc)
        else:
            raise AssertionError("missing runtime proof falsely counted as PASS")
    assert report["checks"][0]["status"] == "FAIL: execution"
    assert report["checks"][0]["file"] == "verify_appendix_gap_listings.py"

    report = {}
    marker = runner.GAP_EVIDENCE["verify_appendix_gap_listings.py"]
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", return_value=marker
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 28
    assert all(item["status"] == "PASS" for item in checks)

    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", return_value="SKIP: real GAP runtime is not installed"
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 28
    assert all(item["status"].startswith("SKIP:") for item in checks)


def check_virtual_eight_rounds(directory: Path) -> None:
    """Keep eight granular archive reports in the actual acceptance inventory."""
    sample_files(directory)
    (directory / runner.ARCHIVE_SCRIPT).write_text(
        "# synthetic audit archive placeholder\\n", encoding="utf-8"
    )
    calls = []

    def simulate(argv, **kwargs):
        calls.append([str(x) for x in argv])
        return "synthetic success"

    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", simulate
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 36, checks  # 28 physical and eight archived
    assert all(c["status"] == "PASS" for c in checks)
    observed = [c["file"] for c in checks if c["file"] in runner.ARCHIVED_ROUNDS]
    assert observed == list(runner.ARCHIVED_ROUNDS), observed
    assert sum(v[-1] == "--verify-only" for v in calls) == 1
    assert sum(v[-1] in runner.ARCHIVED_ROUNDS for v in calls) == 8


def check_two_archives_report_all_fourteen(directory: Path) -> None:
    """Synthetic checks must retain 8+6 independently reported QA cases."""
    sample_files(directory)
    for archive_name in (runner.ARCHIVE_SCRIPT, runner.SECOND_ARCHIVE_SCRIPT):
        (directory / archive_name).write_text(
            "# synthetic archive placeholder\n", encoding="utf-8"
        )
    invoked = []

    def simulate(argv, **kwargs):
        invoked.append([str(x) for x in argv])
        return "synthetic success"

    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", simulate
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 42, checks  # 28 physical + eight + six
    assert all(c["status"] == "PASS" for c in checks)
    expected = set(runner.ARCHIVED_ROUNDS) | set(runner.SECOND_ARCHIVED)
    observed = {c["file"] for c in checks}
    assert expected <= observed
    assert sum(v[-1] == "--verify-only" for v in invoked) == 2
    assert sum(v[-1] in expected for v in invoked) == 14
    assert "current_check" not in report


def check_three_archives_keep_eighteen_cases(directory: Path) -> None:
    """Three SHA archives remain 18 separately reported tests, not three."""
    sample_files(directory)
    for archive_name in (
        runner.ARCHIVE_SCRIPT, runner.SECOND_ARCHIVE_SCRIPT,
        runner.THIRD_ARCHIVE_SCRIPT,
    ):
        (directory / archive_name).write_text("# synthetic archive\n",
                                               encoding="utf-8")
    invoked = []

    def simulate(argv, **kwargs):
        invoked.append([str(v) for v in argv])
        return "synthetic success"

    report = {}
    with patch.object(runner, "QA", directory), patch.object(
        runner, "command", simulate
    ):
        checks = runner.run_python_regressions(report)
    assert len(checks) == 46, checks  # 28 physical + 8 + 6 + 4
    assert all(c["status"] == "PASS" for c in checks)
    expected = (
        set(runner.ARCHIVED_ROUNDS) |
        set(runner.SECOND_ARCHIVED) |
        set(runner.THIRD_ARCHIVED)
    )
    assert expected <= {c["file"] for c in checks}
    assert sum(v[-1] == "--verify-only" for v in invoked) == 3
    assert sum(v[-1] in expected for v in invoked) == 18
    assert "current_check" not in report


def check_missing_archive_fails_closed(book: Path) -> None:
    """A missing four-test archive MUST fail even if >=28 tests remain."""
    directory = book / "qa"
    directory.mkdir()
    sample_files(directory)
    for archive_name in (runner.ARCHIVE_SCRIPT, runner.SECOND_ARCHIVE_SCRIPT):
        (directory / archive_name).write_text("# synthetic archive\n",
                                               encoding="utf-8")
    report = {}
    with patch.object(runner, "BOOK", book), patch.object(
        runner, "QA", directory
    ), patch.object(
        runner, "command", side_effect=AssertionError("MUST NOT run QA")
    ):
        try:
            runner.run_python_regressions(report)
        except FileNotFoundError as exc:
            assert runner.THIRD_ARCHIVE_SCRIPT in str(exc)
        else:
            raise AssertionError("missing archived math checks were skipped")
    assert report["checks"] == [{
        "file": runner.THIRD_ARCHIVE_SCRIPT,
        "status": "FAIL: missing archive",
        "message": "missing required original-source QA archives: " +
                   runner.THIRD_ARCHIVE_SCRIPT,
    }], report["checks"]


def main() -> None:
    with TemporaryDirectory(prefix="slinko_acceptance_runner_tests_") as tmp:
        directory = Path(tmp)
        check_execution_failure(directory)
        check_syntax_failure(directory)
        check_success(directory)
        check_gap_attestation(directory)
    with TemporaryDirectory(prefix="slinko_archive_reporting_tests_") as tmp:
        check_virtual_eight_rounds(Path(tmp))
    with TemporaryDirectory(prefix="slinko_two_archive_tests_") as tmp:
        check_two_archives_report_all_fourteen(Path(tmp))
    with TemporaryDirectory(prefix="slinko_three_archive_tests_") as tmp:
        check_three_archives_keep_eighteen_cases(Path(tmp))
    with TemporaryDirectory(prefix="slinko_missing_archive_tests_") as tmp:
        check_missing_archive_fails_closed(Path(tmp))
    print("Acceptance runner report persistence selftest: PASS (synthetic scenarios)")


if __name__ == "__main__":
    main()
