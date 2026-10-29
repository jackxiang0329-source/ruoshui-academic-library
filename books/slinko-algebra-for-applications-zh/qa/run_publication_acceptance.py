#!/usr/bin/env python3
"""Slinko 2nd ed. Chinese edition: reproducible fifth-stage acceptance runner.

This is an executable recipe for a REAL clean checkout, not evidence that the
GitHub Actions runner or full-book XeLaTeX has been executed. Default:
  - parse-check and execute EVERY standalone verify_*.py source/math test,
    except verify_compiled_pdf.py which requires the completed PDF;
  - explicitly report whether GAP is installed and execute its smoke test
    as part of verify_remediation_gap_round1.py only when available;
  - make TWO independent clean copies of the book sources in temporary dirs;
  - run XeLaTeX THREE times per copy;
  - execute verify_compiled_pdf.py on both complete PDFs;
  - compare actual page counts and pdftotext output of independent builds.

Run from any directory:
 python3 qa/run_publication_acceptance.py --require-gap
 python3 qa/run_publication_acceptance.py --qa-only
Optional: --report /path/to/acceptance.json

If any mandatory step cannot run, it is FAILED / BLOCKED, never invented PASS.
"""
from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

BOOK = Path(__file__).resolve().parents[1]
QA = BOOK / "qa"
SOURCE_SCRIPT = "verify_compiled_pdf.py"
ARCHIVE_SCRIPT = "audit_eight_pass_archive.py"
ARCHIVED_ROUNDS = tuple(f"verify_eight_pass_round{i}.py" for i in range(1, 9))
SECOND_ARCHIVE_SCRIPT = "audit_six_round_archive.py"
SECOND_ARCHIVED = (
    "verify_round1_6.py", "verify_round2_6.py", "verify_round3_6.py",
    "verify_round5_6.py", "verify_round6_later_solutions.py",
    "verify_round6_solutions.py",
)
THIRD_ARCHIVE_SCRIPT = "audit_ch11_math_archive.py"
THIRD_ARCHIVED = (
    "verify_ch11_codes_compression.py",
    "verify_ch11_fields_polynomials.py",
    "verify_ch11_finitefields_secretsharing.py",
    "verify_ch11_groups_ecc.py",
)
GAP_EVIDENCE = {
    "verify_remediation_gap_round1.py":
        "PASS: actual GAP interpreter loaded the helper and decoded example",
    "verify_appendix_gap_listings.py":
        "PASS: actual GAP executed all five printed codec definitions",
}


def command(argv, *, cwd=None, timeout=900):
    run = subprocess.run(
        [str(v) for v in argv], cwd=cwd,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace",
        timeout=timeout, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    if run.returncode:
        raise RuntimeError(
            f"exit={run.returncode} command={' '.join(map(str, argv))}\n"
            f"last output:\n{run.stdout[-6000:]}"
        )
    return run.stdout


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run_python_regressions(report):
    """Keep prior PASS/SKIP evidence and the exact failed check in JSON.

    In particular, don't postpone assigning report["checks"] until the suite
    has finished: a failed later check must not erase successful earlier ones.
    """
    checks = report["checks"] = []
    # The eight original 47-page rounds are virtual scripts after lossless
    # archiving: keep ALL eight individual reports and the >=28 QA gate.
    archives = {
        QA / ARCHIVE_SCRIPT: ARCHIVED_ROUNDS,
        QA / SECOND_ARCHIVE_SCRIPT: SECOND_ARCHIVED,
        QA / THIRD_ARCHIVE_SCRIPT: THIRD_ARCHIVED,
    }
    # Production must fail closed: a small missing archive could otherwise
    # leave >=28 logical tests and silently stop checking its original files.
    # Synthetic QA fixtures patch QA to an independent temporary directory.
    if QA.resolve() == (BOOK / "qa").resolve():
        missing = [p.name for p in archives if not p.is_file()]
        if missing:
            error = "missing required original-source QA archives: " + ", ".join(missing)
            checks.append({
                "file": ", ".join(missing), "status": "FAIL: missing archive",
                "message": error,
            })
            report["current_check"] = "required archived QA manifest"
            raise FileNotFoundError(error)
    # All archived originals remain distinct logical QA cases, even though
    # their old paths no longer exist as physical files.
    virtual_map = {
        QA / original: archive_path
        for archive_path, originals in archives.items()
        if archive_path.is_file()
        for original in originals
    }
    physical = {p for p in QA.glob("verify_*.py")
                if p.name != SOURCE_SCRIPT}
    names = sorted(physical | set(virtual_map))
    if len(names) < 28:
        raise RuntimeError(f"expected at least 28 QA scripts, found {len(names)}")
    for p in names:
        if p in virtual_map:
            continue  # --verify-only AST-parses every archived original
        report["current_check"] = p.name + " (syntax)"
        try:
            ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
        except Exception as exc:
            checks.append({
                "file": p.name, "status": "FAIL: syntax",
                "message": str(exc)[-4000:],
            })
            raise
    for archive_path in archives:
        if not archive_path.is_file():
            continue
        report["current_check"] = archive_path.name + " (integrity)"
        try:
            command([sys.executable, "-B", archive_path, "--verify-only"],
                    cwd=BOOK, timeout=900)
        except Exception as exc:
            checks.append({
                "file": archive_path.name, "status": "FAIL: archive integrity",
                "message": str(exc)[-6000:],
            })
            raise
    for i, path in enumerate(names, 1):
        report["current_check"] = path.name
        print(f"[QA {i}/{len(names)}] {path.name}", flush=True)
        try:
            argv = ([sys.executable, "-B", virtual_map[path], path.name]
                    if path in virtual_map else [sys.executable, "-B", path])
            out = command(argv, cwd=BOOK, timeout=900)
            # A passing Python exit does not prove GAP was exercised. The
            # two GAP-aware checks must attest their actual interpreter run.
            if (path.name in GAP_EVIDENCE
                    and "SKIP: real GAP runtime is not installed" not in out
                    and GAP_EVIDENCE[path.name] not in out):
                raise RuntimeError(
                    f"{path.name} omitted the real GAP execution marker"
                )
        except Exception as exc:
            checks.append({
                "file": path.name, "status": "FAIL: execution",
                "message": str(exc)[-6000:],
            })
            raise
        gap_skipped = "SKIP: real GAP runtime is not installed" in out
        checks.append({
            "file": path.name,
            "status": "SKIP: GAP runtime not installed" if gap_skipped else "PASS",
            "message": out[-900:],
        })
        if gap_skipped:
            print("  GAP test SKIPPED (not PASS)", flush=True)
    report.pop("current_check", None)
    return checks


def ensure_programs(require_gap):
    missing = [p for p in ("xelatex", "pdfinfo", "pdftotext", "pdffonts")
               if shutil.which(p) is None]
    if missing:
        raise RuntimeError("missing full-book build dependencies: "
                           + ", ".join(missing))
    if require_gap and not shutil.which("gap"):
        raise RuntimeError(
            "GAP interpreter is missing; --require-gap forbids silent SKIP"
        )


def clean_book_copy(target):
    target.mkdir(parents=True, exist_ok=False)
    for name in ("main.tex", "TERMS.csv", "chapters", "figures", "gap", "qa"):
        src = BOOK/name
        if not src.exists():
            raise FileNotFoundError(f"book source missing: {src}")
        dst = target/name
        if src.is_dir():
            shutil.copytree(
                src, dst,
                ignore=shutil.ignore_patterns(
                    "__pycache__", "*.pyc", "*.aux", "*.log", "*.pdf",
                    "*.toc", "*.out", "*.fls", "*.fdb_latexmk",
                ),
            )
        else:
            shutil.copy2(src, dst)


def compile_clean_copy(target, number):
    build = target/"_build"
    build.mkdir()
    for iteration in range(1, 4):
        print(f"[BUILD {number}] XeLaTeX pass {iteration}/3", flush=True)
        stdout = command([
            "xelatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", f"-output-directory={build}", "main.tex",
        ], cwd=target, timeout=2400)
        (build/f"xelatex_pass_{iteration}.txt").write_text(
            stdout, encoding="utf-8"
        )

    pdf = build/"main.pdf"
    log = build/"main.log"
    if not pdf.is_file() or not log.is_file():
        raise RuntimeError(f"XeLaTeX output/log missing: {build}")
    post = command([
        sys.executable, "-B", target/"qa"/SOURCE_SCRIPT, pdf
    ], cwd=target, timeout=600)
    if "preflight PASS" not in post:
        raise RuntimeError(f"unexpected PDF verifier output: {post[-1000:]}")
    info = command(["pdfinfo", pdf])
    match = re.search(r"^Pages:\s*(\d+)", info, re.MULTILINE)
    if not match:
        raise RuntimeError("pdfinfo has no page count")
    pages = int(match.group(1))
    extracted = command([
        "pdftotext", "-enc", "UTF-8", "-layout", pdf, "-"
    ], timeout=300)
    if "中文版目录" not in extracted:
        raise RuntimeError("compiled PDF has no genuine Chinese contents")
    return {
        "pages": pages,
        "text_sha256": sha256(extracted),
        "pdf_bytes": pdf.stat().st_size,
        "preflight": post.strip()[-1500:],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qa-only", action="store_true",
                        help="Run source/math QA, not publication PDF acceptance")
    parser.add_argument("--require-gap", action="store_true",
                        help="Block if the real GAP interpreter is unavailable")
    parser.add_argument("--report", type=Path,
                        help="Write a machine-readable result report")
    args = parser.parse_args()

    report = {
        "book": "slinko-algebra-for-applications-zh",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source_qa": "NOT RUN",
        "gap_runtime": "AVAILABLE" if shutil.which("gap") else "NOT AVAILABLE",
        "clean_xelatex": "NOT RUN",
        "compiled_pdf_preflight": "NOT RUN",
        "publication_signoff": "NOT ESTABLISHED",
        "checks": [],
        "builds": [],
    }
    code = 0
    try:
        # Require the actual interpreter, not merely absence of a SKIP string.
        if (args.require_gap or not args.qa_only) and not shutil.which("gap"):
            raise RuntimeError("real GAP executable missing; strict acceptance BLOCKED")
        run_python_regressions(report)
        gap_skips = [
            item["file"] for item in report["checks"]
            if item["status"].startswith("SKIP:")
        ]
        report["source_qa"] = (
            "PARTIAL: GAP interpreter unavailable" if gap_skips else "PASS"
        )
        report["gap_smoke_test"] = (
            "SKIPPED" if gap_skips else "PASS"
        )
        # Full publication acceptance never silently bypasses the GAP check,
        # even if a caller omitted --require-gap.
        if (args.require_gap or not args.qa_only) and gap_skips:
            raise RuntimeError(
                "full acceptance requires a real GAP interpreter; "
                f"skipped: {', '.join(gap_skips)}"
            )
        if args.qa_only:
            print(
                "SOURCE/MATH " + report["source_qa"] +
                "; full PDF compilation NOT EXECUTED"
            )
        else:
            ensure_programs(args.require_gap)
            with tempfile.TemporaryDirectory(
                prefix="slinko_publication_acceptance_"
            ) as work:
                root = Path(work)
                builds = report["builds"]
                for i in (1, 2):
                    report["current_check"] = f"clean XeLaTeX copy {i}/2"
                    clean = root/f"clean_copy_{i}"
                    clean_book_copy(clean)
                    builds.append(compile_clean_copy(clean, i))
                report.pop("current_check", None)
                assert builds[0]["pages"] == builds[1]["pages"], (
                    "independent builds have different page counts", builds
                )
                assert builds[0]["text_sha256"] == builds[1]["text_sha256"], (
                    "independent builds have different extracted content", builds
                )
                report["clean_xelatex"] = "PASS: 3+3 actual passes"
                report["compiled_pdf_preflight"] = "PASS: two independent PDFs"
                report["publication_signoff"] = (
                    "MECHANICAL PASS: human visual page-by-page "
                    "inspection remains REQUIRED"
                )
                print(
                    f"MECHANICAL PASS: two independent {builds[0]['pages']}-page "
                    "Chinese PDFs, six XeLaTeX passes and identical text"
                )
    except Exception as exc:
        code = 1
        if any(item["status"].startswith("FAIL") for item in report["checks"]):
            report["source_qa"] = "FAILED"
        report["error"] = str(exc)
        print(f"BLOCKED / FAILED: {exc}", file=sys.stderr)

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8"
        )
    if code:
        raise SystemExit(code)
    if args.qa_only:
        print("NOTICE: QA-only mode is not complete book publication signoff")


if __name__ == "__main__":
    main()
