#!/usr/bin/env python3
"""Return book IDs changed in the triggering push, or all books when manually invoked."""
import json
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent.parent
# MOOCULUS is built by its dedicated six-round mathematics QA workflow.
# Exclude it even when a push changes this selector or the shared workflow.
dedicated_workflow_books = {"mooculus-calculus-zh"}
all_books = sorted(
    p.name
    for p in (root / "books").glob("*")
    if p.is_dir() and (p / "main.tex").is_file() and p.name not in dedicated_workflow_books
)
for book in all_books:
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", book):
        raise SystemExit("Invalid book-id: " + book)

event = os.getenv("GITHUB_EVENT_NAME", "workflow_dispatch")
# GitHub does not populate GITHUB_EVENT_BEFORE automatically. Read the
# push payload from GITHUB_EVENT_PATH so unrelated books are not rebuilt.
before = os.getenv("GITHUB_EVENT_BEFORE") or ""
if event == "push" and not before:
    event_path = os.getenv("GITHUB_EVENT_PATH")
    if event_path:
        try:
            payload = json.loads(Path(event_path).read_text(encoding="utf-8"))
            candidate = payload.get("before", "")
            before = candidate if isinstance(candidate, str) else ""
        except (OSError, ValueError, TypeError):
            pass
after = os.getenv("GITHUB_SHA") or "HEAD"
if event == "push" and re.fullmatch("[0-9a-f]{40}", before) and before != "0" * 40:
    try:
        changes = subprocess.check_output(
            ["git", "diff", "--name-only", before, after], cwd=root, text=True
        ).splitlines()
    except subprocess.CalledProcessError:
        changes = ["scripts/select_changed_books.py"]
    if any(c.startswith(("scripts/", ".github/workflows/")) for c in changes):
        chosen = all_books
    else:
        changed = set()
        for c in changes:
            parts = Path(c).parts
            if len(parts) >= 3 and parts[0] == "books":
                changed.add(parts[1])
        chosen = [b for b in all_books if b in changed]
else:
    chosen = all_books

result = json.dumps(chosen, ensure_ascii=True, separators=(",", ":"))
print("Selected books:", result)
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as out:
    print("books=" + result, file=out)
