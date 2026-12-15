#!/usr/bin/env python3
"""Build the two complete ElegantBook translations with local XeLaTeX.

This is a fallback when GitHub Actions cannot allocate a runner.  Nothing is
published unless --push is explicitly requested. PDFs are not fabricated from
a partial preview; 100+ A4 pages and PDF metadata are required.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ("elaydi-difference-equations-zh", "mickens-difference-equations-zh")


def command(*parts: str, cwd: Path = ROOT, env: dict | None = None) -> str:
    done = subprocess.run(
        list(parts), cwd=cwd, env=env, check=False, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, errors="replace"
    )
    if done.returncode:
        print("Command failed: " + " ".join(parts), file=sys.stderr)
        print("\\n".join(done.stdout.splitlines()[-100:]), file=sys.stderr)
        raise subprocess.CalledProcessError(done.returncode, parts)
    return done.stdout


def pdf_metadata(pdf: Path) -> tuple[int, float, float]:
    if shutil.which("pdfinfo"):
        info = command("pdfinfo", str(pdf))
        count = re.search(r"^Pages:\s+(\d+)\s*$", info, re.M)
        size = re.search(
            r"^Page size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", info, re.M
        )
        if not count or not size:
            raise RuntimeError(f"pdfinfo did not report the PDF format: {pdf}")
        return int(count.group(1)), float(size.group(1)), float(size.group(2))
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "Install Poppler's pdfinfo or run: python -m pip install pypdf"
        ) from exc
    reader = PdfReader(str(pdf))
    box = reader.pages[0].mediabox
    return len(reader.pages), float(box.width), float(box.height)


def git_clean() -> bool:
    return not command("git", "status", "--porcelain").strip()


def make_pdf(book_id: str) -> list[Path]:
    book = ROOT / "books" / book_id
    src = book / "main.tex"
    klass = book / "elegantbook.cls"
    if not src.is_file() or not klass.is_file():
        raise RuntimeError(f"Missing ElegantBook class or main.tex: {book_id}")
    if r"{elegantbook}" not in src.read_text(encoding="utf-8"):
        raise RuntimeError(f"Not an ElegantBook main.tex: {book_id}")
    print(f"Building full ElegantBook: {book_id}", flush=True)
    env = dict(os.environ)
    env.setdefault("max_print_line", "1000")
    command(
        "latexmk", "-xelatex", "-interaction=nonstopmode",
        "-halt-on-error", "-file-line-error", "main.tex",
        cwd=book, env=env
    )
    built = book / "main.pdf"
    if not built.is_file() or built.stat().st_size < 100_000:
        raise RuntimeError(f"PDF missing or unexpectedly small: {built}")
    pages, width, height = pdf_metadata(built)
    if pages < 100:
        raise RuntimeError(f"Refusing to publish short preview ({pages} pp): {built}")
    if abs(width - 595.276) > 2 or abs(height - 841.890) > 2:
        raise RuntimeError(f"Expected A4 portrait PDF, got {width}x{height}pt")
    outputs = book / "builds"
    outputs.mkdir(parents=True, exist_ok=True)
    target = outputs / "full-elegantbook.pdf"
    shutil.copyfile(built, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    sha_path = outputs / "full-elegantbook.pdf.sha256"
    sha_path.write_text(f"{digest}  {target.name}\n", encoding="utf-8")
    print(f"PASS: {book_id}: {pages} A4 pages, SHA-256 {digest}", flush=True)
    return [target, sha_path]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Full ElegantBook translation build and optional GitHub push"
    )
    parser.add_argument("--book", choices=("all", *BOOKS), default="all")
    parser.add_argument(
        "--push", action="store_true",
        help="Commit verified PDFs and SHA-256 files and push to origin/main"
    )
    args = parser.parse_args()
    for executable in ("latexmk", "xelatex"):
        if not shutil.which(executable):
            raise RuntimeError(f"{executable} not found in PATH")
    if args.push:
        branch = command("git", "branch", "--show-current").strip()
        if branch != "main" or not git_clean():
            raise RuntimeError(
                "--push requires a clean main branch; resolve local changes first"
            )
    command(sys.executable, str(ROOT / "scripts" / "verify_difference_books.py"))
    command(sys.executable, str(ROOT / "scripts" / "test_difference_math_batch32.py"), "-v")
    selected = BOOKS if args.book == "all" else (args.book,)
    paths = []
    for book in selected:
        paths.extend(make_pdf(book))
    print("Verified outputs:")
    for path in paths:
        print(f"  {path.relative_to(ROOT)}")
    if args.push:
        relative = [str(p.relative_to(ROOT)) for p in paths]
        command("git", "add", "-f", "--", *relative)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode:
            command(
                "git", "commit", "-m",
                "Publish verified full ElegantBook difference-equation PDFs"
            )
            print(command("git", "push", "origin", "main").strip())
        else:
            print("PDFs match existing tracked artifacts; no new commit needed.")
    else:
        print("Not pushed. Use --push from a clean main branch to publish.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError, OSError) as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
