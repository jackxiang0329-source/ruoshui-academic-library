#!/usr/bin/env python3
"""Verify byte-exact Git SHA provenance of 2026-10-28 TeX module bundles.

This is a static source audit only: it does not run TeX or check mathematics,
translation, permissions, PDF pagination or figures.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "books"
# book, merged module, input driver, exact old inputs, (path, git_sha, utf8_size)
GROUPS = (
    ("biler-analysis-exercises-zh", "chapters/frontmatter-combined.tex",
     "content.tex", ("chapters/frontmatter.tex", "chapters/translator.tex", "chapters/preface.tex"),
     (
       ("chapters/frontmatter.tex", "1811544c552e670580852c10d379279ccc049dff", 15614),
       ("chapters/translator.tex", "06243f10988e09da3e11e07e74492a24a438be34", 4093),
       ("chapters/preface.tex", "2b43f2b2d8155d990d5f3fc95213d900db5c7e01", 2933),
     )),
    ("biler-analysis-exercises-zh", "chapters/backmatter-combined.tex",
     "content.tex", ("chapters/bibliography.tex", "chapters/index.tex"),
     (
       ("chapters/bibliography.tex", "a96cf2f70062cb9a2c1486a030f564bc95523c67", 11262),
       ("chapters/index.tex", "e17370af124ec8141f47cff764428c466a46ff14", 12630),
     )),
    ("berkovich-math-olympiad-zh", "chapters/frontmatter-combined.tex",
     "Berkovich.tex", ("chapters/preface_trans", "chapters/intro_trans", "chapters/advice_trans"),
     (
       ("chapters/preface_trans.tex", "3672b736c2979fd65c57397b9ea1d2e1325f6d8b", 2371),
       ("chapters/intro_trans.tex", "61b42d0af053ea266000fbbf32359e28760c42bb", 8125),
       ("chapters/advice_trans.tex", "2ef28f12e68f0fff2ddd8b94a9ab71554d3dd04d", 2282),
     )),
    ("goldbach-conjecture-essays-zh", "appendix-combined.tex",
     "app.tex", ("app_helfgott", "app_bio1", "app_bio2", "app_refs", "app_bib"),
     (
       ("app_helfgott.tex", "4b53d91d7e95095d00c2edc49f1e524eda5ef45c", 8518),
       ("app_bio1.tex", "a15e6dd8aceefc79f0e50cfc242bd53f58c2b62c", 11341),
       ("app_bio2.tex", "9c045caffbc72a1abf94a6dd077210c9e8f9a63c", 6002),
       ("app_refs.tex", "6441070973e10b379a7e414a2e699f28e0256077", 6211),
       ("app_bib.tex", "b02f634a29926b5ac63509ec208b3e0ef276a243", 9386),
     )),
)


def git_blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def assert_driver(book: Path, new_path: str, driver: str,
                  old_names: tuple[str, ...]) -> None:
    body = (book / driver).read_text(encoding="utf-8")
    # The old original group appeared contiguously and in order.
    merged_token = r"\\input\s*\{" + re.escape(new_path.removesuffix(".tex")) + r"(?:\.tex)?\}"
    assert len(re.findall(merged_token, body)) == 1, (
        "Exactly one merged input required", book.name, new_path)
    for name in old_names:
        old = name.removesuffix(".tex")
        assert not re.search(r"\\input\s*\{" + re.escape(old) + r"(?:\.tex)?\}", body), (
            "Old input still in driver", book.name, name)
    if driver == "content.tex" and book.name == "biler-analysis-exercises-zh":
        tokens = re.findall(r"(?m)^\\input\{([^}]+)\}", body)
        assert tokens[0] == "chapters/frontmatter-combined.tex"
        assert tokens[-1] == "chapters/backmatter-combined.tex"
        assert len(tokens) == 12, ("Biler expected 12 content inputs", tokens)
    if driver == "Berkovich.tex":
        tokens = re.findall(r"(?m)^\\input\{([^}]+)\}", body)
        assert tokens[0] == "chapters/frontmatter-combined"
        assert tokens[-1] == "chapters/refs_trans"
        assert len(tokens) == 12, ("Berkovich expected 12 inputs", tokens)
    if driver == "app.tex":
        tokens = re.findall(r"(?m)^\\input\{([^}]+)\}", body)
        assert tokens == ["appendix-combined"], ("Goldbach appendix input", tokens)
        assert r"\chapter{附录}" in body


def verify() -> tuple[int, int]:
    matched = 0
    for book_name, dest, driver, old_names, sources in GROUPS:
        book = BOOKS / book_name
        content = (book / dest).read_bytes()
        assert_driver(book, dest, driver, old_names)
        cursor = 0
        for name, sha, size in sources:
            begin = (
                f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {size} ===\n"
            ).encode("utf-8")
            end = (f"% === END ARCHIVED SOURCE {name} ===\n").encode("utf-8")
            assert content.count(begin) == content.count(end) == 1, (
                "Duplicate/absent archive markers", name)
            start_marker = content.find(begin, cursor)
            assert start_marker >= cursor, ("Archive order changed", name)
            start = start_marker + len(begin)
            original = content[start : start + size]
            assert len(original) == size and git_blob_sha(original) == sha, (
                "Original source bytes or Git SHA changed", name)
            # A source originally without terminal LF needs a single
            # separator LF to keep the following TeX marker on a new line.
            ending = start + size
            if not original.endswith(b"\n"):
                assert content[ending : ending + 1] == b"\n", name
                ending += 1
            assert content[ending : ending + len(end)] == end, (
                "Source end marker missing", name)
            assert not (book / name).exists(), ("Obsolete source remains", name)
            cursor = ending + len(end)
            matched += 1
    return matched, len(GROUPS)


if __name__ == "__main__":
    originals, bundles = verify()
    assert (originals, bundles) == (13, 4)
    print(f"PASS: {originals} original TeX Git blobs preserved exactly in "
          f"{bundles} bundles; 9 net TeX files removed; inputs checked")
    print("LIMIT: no mathematical proof, translation, XeLaTeX or PDF verification")
