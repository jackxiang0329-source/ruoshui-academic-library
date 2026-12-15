#!/usr/bin/env python3
"""Static checks for literal main.tex inputs in all book projects.

Recognizes the Mathematical Tapas literal \\TapaInput wrapper as a file input.
Does not claim to resolve arbitrary macro-expanded names, nested TeX dependencies,
system fonts/packages, or to replace an actual XeLaTeX build.
"""
from pathlib import Path
from urllib.parse import unquote
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "books"
INPUT = re.compile(r"\\(?:input|include|subfile|TapaInput)\s*(?:\[[^\]]*\]\s*)?\{([^}]+)\}")


def uncomment(text):
    lines = []
    for line in text.splitlines():
        for i, char in enumerate(line):
            if char == "%" and (len(line[:i]) - len(line[:i].rstrip("\\"))) % 2 == 0:
                line = line[:i]
                break
        lines.append(line)
    return "\n".join(lines)


def check_book(book):
    main = book / "main.tex"
    if not main.is_file():
        return 0, 0, [f"{book.name}: main.tex missing"]
    literal = dynamic = 0
    errors = []
    for name in INPUT.findall(uncomment(main.read_text(encoding="utf-8"))):
        if "#" in name or "\\" in name:
            dynamic += 1
            continue
        literal += 1
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or not name.strip():
            errors.append(f"{book.name}: unsafe input {name!r}")
            continue
        options = [book / rel] if rel.suffix else [book / rel, book / (name + ".tex")]
        if not any(p.is_file() and p.resolve().is_relative_to(book.resolve()) for p in options):
            errors.append(f"{book.name}: missing input {name!r}")
    return literal, dynamic, errors



# Inline links may contain an optional title and an angle-bracketed target.
# Check only .md destinations; URL schemes and fragment-only links are filtered later.
MD_LINK = re.compile(
    r"""\]\(\s*<?([^<>\s)\n]+?\.md)(?:#[^<>\s)\n]*)?>?(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^)\n]*\)))?\s*\)""",
    re.IGNORECASE,
)
URI_SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.IGNORECASE)
MD_REFERENCE = re.compile(
    r"(?m)^[ \t]{0,3}\[[^\]\r\n]+\]:[ \t]*<?([^\s<>]+?\.md)(?:#[^\s<>]*)?>?(?=[ \t]|$)",
    re.IGNORECASE,
)


def check_markdown_links(book):
    """Check local .md link targets without changing any historical report."""
    if (book / ".migration-pending").exists():
        return []  # Legacy imports have immutable source-hash preservation gates.
    errors = []
    for document in sorted(book.rglob("*.md")):
        if not document.is_file():
            continue
        clean_lines = []
        fence = None
        for line in document.read_text(encoding="utf-8").splitlines():
            stripped = line.lstrip()
            opening = re.match(r"^(`{3,}|~{3,})", stripped)
            if opening:
                marker = opening.group(1)[0]
                if fence is None:
                    fence = marker
                elif marker == fence:
                    fence = None
                continue
            if fence is None:
                clean_lines.append(re.sub(r"`[^`\n]*`", "", line))
        clean_text = "\n".join(clean_lines)
        # Also validate reference-style Markdown link destinations: [label]: qa/audit.md#round.
        # These are common in longer editorial reports and survive ordinary inline-link scans.
        for target in MD_LINK.findall(clean_text) + MD_REFERENCE.findall(clean_text):
            target = unquote(target.strip())
            if target.startswith(("/", "#")) or URI_SCHEME.match(target):
                continue
            if not (document.parent / target).resolve().is_file():
                errors.append(
                    f"{book.name}: broken Markdown link in "
                    f"{document.relative_to(book)}: {target!r}"
                )
    return errors


def main():
    if not ROOT.is_dir():
        raise SystemExit("books directory missing")
    books = sorted(p for p in ROOT.iterdir() if p.is_dir() and not (p / '.moved-to-math-analysis').is_file())
    if not books:
        raise SystemExit("No book projects found")
    results = [check_book(book) for book in books]
    errors = [e for result in results for e in result[2]]
    for book in books:
        errors.extend(check_markdown_links(book))
    print(f"{len(books)} books, {sum(r[0] for r in results)} literal references checked; "
          f"{sum(r[1] for r in results)} dynamic references excluded")
    for error in errors:
        print("FAIL: " + error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
