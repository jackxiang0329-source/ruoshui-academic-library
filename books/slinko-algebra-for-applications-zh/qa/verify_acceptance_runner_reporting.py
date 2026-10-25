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


def main() -> None:
    with TemporaryDirectory(prefix="slinko_acceptance_runner_tests_") as tmp:
        directory = Path(tmp)
        check_execution_failure(directory)
        check_syntax_failure(directory)
        check_success(directory)
    print("Acceptance runner report persistence selftest: PASS (synthetic scenarios)")


if __name__ == "__main__":
    main()
