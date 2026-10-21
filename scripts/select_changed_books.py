#!/usr/bin/env python3
"""Return book IDs changed in the triggering push, or all books when manually invoked."""
import json
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent.parent
all_books = sorted(p.name for p in (root / "books").glob("*") if p.is_dir() and (p / "main.tex").is_file())
for book in all_books:
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", book):
        raise SystemExit("Invalid book-id: " + book)

event = os.getenv("GITHUB_EVENT_NAME", "workflow_dispatch")
before = os.getenv("GITHUB_EVENT_BEFORE") or ""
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
