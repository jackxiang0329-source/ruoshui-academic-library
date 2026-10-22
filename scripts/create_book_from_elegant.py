#!/usr/bin/env python3
"""Create a Chinese ElegantBook 4.7 project with a per-book TikZ cover seed."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "elegantbook"
BOOKS = ROOT / "books"


def tex_escape(value: str) -> str:
    """Escape plain metadata strings; chapter TeX is left unchanged."""
    escaped = {
        "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
        "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
        "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
    }
    return "".join(escaped.get(character, character) for character in value)


def update_macro(source: str, name: str, replacement: str) -> str:
    pattern = rf"(?m)^\\newcommand{{\\{re.escape(name)}}}{{[^\n]*}}"
    if len(re.findall(pattern, source)) != 1:
        raise ValueError(f"Cannot safely replace macro {name}")
    return re.sub(pattern, lambda _: rf"\newcommand{{\{name}}}{{{replacement}}}", source, count=1)


def new_book(slug: str, title: str, subtitle: str, english_title: str, author: str) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", slug):
        raise ValueError("book-id must consist of lowercase ASCII letters, digits, _ or -")
    destination = BOOKS / slug
    if destination.exists():
        raise FileExistsError(f"Existing project must not be overwritten: {destination}")
    seed = int(hashlib.sha256(slug.encode("utf-8")).hexdigest()[:8], 16)
    # shutil.copytree copies only the maintained template source (not build output).
    shutil.copytree(TEMPLATE, destination, ignore=shutil.ignore_patterns("*.pdf", "*.aux", "*.log", "*.bbl", "*.bcf", "*.fls", "*.fdb_latexmk", "*.xdv", "*.out", "*.toc", "*.blg", "*.run.xml", "out"))
    main = destination / "main.tex"
    source = main.read_text(encoding="utf-8")
    for key, value in {
        "BookTitle": tex_escape(title),
        "BookSubtitle": tex_escape(subtitle),
        "BookEnglishTitle": tex_escape(english_title),
        "BookAuthor": tex_escape(author),
        "CoverSeed": str(seed),
    }.items():
        source = update_macro(source, key, value)
    main.write_text(source, encoding="utf-8")
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book_id")
    parser.add_argument("title", help="Chinese title")
    parser.add_argument("--subtitle", default="数学译著")
    parser.add_argument("--english-title", default="Mathematics")
    parser.add_argument("--author", default="原著作者")
    args = parser.parse_args()
    folder = new_book(args.book_id, args.title, args.subtitle, args.english_title, args.author)
    print(f"Created {folder.relative_to(ROOT)}; now register it in books/catalog.json")


if __name__ == "__main__":
    main()
