#!/usr/bin/env python3
"""Select only books whose build inputs changed; allow targeted manual builds."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
DEDICATED_BOOKS = {"mooculus-calculus-zh"}
BUILD_SUFFIXES = {
    ".tex", ".cls", ".sty", ".bib", ".bst", ".bbx", ".cbx",
    ".png", ".jpg", ".jpeg", ".webp", ".svg", ".eps", ".pdf",
    ".py", ".sh", ".bat", ".lua", ".csv", ".dat", ".json",
}
BUILD_DIRS = {"figures", "figure-assets", "images", "assets", "chapters"}
SHARED_DIRS = ("scripts/", ".github/workflows/", "templates/elegantbook/")


def discover_books(root: Path = ROOT) -> list[str]:
    books = sorted(
        p.name for p in (root / "books").glob("*")
        if p.is_dir() and (p / "main.tex").is_file()
        and not (p / ".migration-pending").exists()  # Never auto-publish unreviewed legacy books
        and p.name not in DEDICATED_BOOKS
    )
    for book in books:
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", book):
            raise ValueError(f"Invalid book-id: {book}")
    return books


def choose_changed_books(paths: list[str], books: list[str]) -> list[str]:
    """Ignore progress/report-only edits; retain every material TeX/build input."""
    if any(p.startswith(SHARED_DIRS) for p in paths):
        return books[:]
    chosen = set()
    for path in paths:
        parts = Path(path).parts
        if len(parts) < 3 or parts[0] != "books":
            continue
        book = parts[1]
        if book not in books:
            continue
        rel = Path(*parts[2:])
        if rel.suffix.lower() in BUILD_SUFFIXES or parts[2] in BUILD_DIRS:
            chosen.add(book)
    return [book for book in books if book in chosen]


def choose_manual_book(requested: str, books: list[str]) -> list[str]:
    value = requested.strip()
    if not value or value.lower() == "all":
        return books[:]
    if value not in books:
        raise ValueError(
            f"Unknown book: {value!r}. Choose 'all' or one of: {', '.join(books)}"
        )
    return [value]


def read_push_before() -> str:
    before = os.getenv("GITHUB_EVENT_BEFORE") or ""
    if before:
        return before
    event_path = os.getenv("GITHUB_EVENT_PATH")
    if event_path:
        try:
            obj = json.loads(Path(event_path).read_text(encoding="utf-8"))
            value = obj.get("before", "")
            return value if isinstance(value, str) else ""
        except (OSError, ValueError, TypeError):
            return ""
    return ""


def select() -> list[str]:
    books = discover_books()
    if os.getenv("GITHUB_EVENT_NAME", "workflow_dispatch") == "workflow_dispatch":
        return choose_manual_book(os.getenv("BUILD_BOOK", "all"), books)
    before = read_push_before()
    after = os.getenv("GITHUB_SHA") or "HEAD"
    if re.fullmatch(r"[0-9a-f]{40}", before) and before != "0" * 40:
        try:
            changed = subprocess.check_output(
                ["git", "diff", "--name-only", before, after],
                cwd=ROOT, text=True,
            ).splitlines()
        except subprocess.CalledProcessError:
            return books
        return choose_changed_books(changed, books)
    return books


def main() -> None:
    result = json.dumps(select(), ensure_ascii=True, separators=(",", ":"))
    print("Selected books:", result)
    output_path = os.getenv("GITHUB_OUTPUT")
    if output_path:
        with open(output_path, "a", encoding="utf-8") as out:
            print("books=" + result, file=out)


if __name__ == "__main__":
    main()
