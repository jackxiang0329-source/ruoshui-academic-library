#!/usr/bin/env python3
"""Preserve exact per-fragment checks when printed-page TeX files are merged.

The original text remains inside explicitly named comment markers; tests can
still read and validate precisely the old source slice, not just a whole book.
"""
from pathlib import Path
import re

MERGED = {
    "ch11_6.tex": ["ch11_6_1_1.tex","ch11_6_1_2.tex","ch11_6_2_1.tex","ch11_6_2_2_a.tex","ch11_6_2_2_b.tex","ch11_6_2_3.tex"],
    "ch11_5.tex": ["ch11_5_1_1.tex","ch11_5_1_2.tex","ch11_5_1_3.tex","ch11_5_1_4.tex","ch11_5_2_1.tex","ch11_5_2_2.tex","ch11_5_3_2.tex"],
    "ch11_4.tex": ["ch11_4_1_1.tex","ch11_4_1_2.tex","ch11_4_1_3.tex","ch11_4_2_1.tex","ch11_4_2_2.tex","ch11_4_2_4.tex","ch11_4_3.tex"],
    "ch11_3.tex": ["ch11_3_1_1.tex","ch11_3_1_3.tex","ch11_3_1_4.tex","ch11_3_1_5.tex","ch11_3_1_6.tex","ch11_3_1_7.tex","ch11_3_2_1.tex","ch11_3_2_2.tex","ch11_3_2_3.tex","ch11_3_2_4.tex","ch11_3_3_1.tex","ch11_3_3_2.tex","ch11_3_3_3.tex","ch11_3_4_1.tex","ch11_3_4_2.tex"],
    "ch11_2.tex": ["ch11_2_1_1.tex","ch11_2_1_2.tex","ch11_2_1_3.tex","ch11_2_3_1.tex","ch11_2_3_2.tex","ch11_2_4_1.tex","ch11_2_4_2.tex","ch11_2_4_3.tex","ch11_2_5.tex"],
    "ch11_1.tex": ["ch11_1_1.tex","ch11_1_2.tex","ch11_1_3.tex","ch11_1_4.tex","ch11_1_5.tex","ch11_1_6.tex","ch11_1_7.tex","ch11_1_8.tex","ch11_1_9.tex"],
    "ch11_7.tex": ["ch11_7_1_1.tex","ch11_7_1_2.tex","ch11_7_1_3.tex","ch11_7_1_4.tex","ch11_7_1_5.tex","ch11_7_1_6.tex","ch11_7_1_7.tex","ch11_7_1_8.tex","ch11_7_2_1.tex","ch11_7_2_2.tex","ch11_7_3_1.tex","ch11_7_3_2.tex","ch11_7_3_3.tex"],
    "ch11_8.tex": ["ch11_8_1_2.tex","ch11_8_1_3.tex","ch11_8_2_1.tex","ch11_8_2_2.tex","ch11_8_2_3.tex","ch11_8_2_4.tex"],
}


def source_position(book: Path, filename: str) -> tuple[int, int]:
    """Stable source order across canonical TeX files and old logical sections."""
    master = (book / "main.tex").read_text(encoding="utf-8")
    for merged, fragments in MERGED.items():
        if filename in fragments:
            needle = r"\input{chapters/" + merged + "}"
            assert master.count(needle) == 1, (needle, filename)
            return (master.index(needle), fragments.index(filename))
    needle = r"\input{chapters/" + filename + "}"
    assert master.count(needle) == 1, (needle, filename)
    return (master.index(needle), 0)


def from_chapters(book: Path, filename: str) -> str:
    path = book / "chapters" / filename
    if path.is_file():
        return path.read_text(encoding="utf-8")
    for merged, fragments in MERGED.items():
        if filename not in fragments:
            continue
        text = (book / "chapters" / merged).read_text(encoding="utf-8")
        start = "% --- BEGIN ORIGINAL " + filename + " ---"
        end = "% --- END ORIGINAL " + filename + " ---"
        matches = re.findall(
            r"(?ms)^" + re.escape(start) + r"\n(.*?)^" + re.escape(end) + r"$",
            text,
        )
        assert len(matches) == 1, ("missing or duplicated merged fragment", filename)
        return matches[0]
    raise FileNotFoundError(filename)


def verify_bundle(book: Path, bundle: str) -> None:
    text = (book / "chapters" / bundle).read_text(encoding="utf-8")
    fragments = MERGED[bundle]
    starts = re.findall(r"(?m)^% --- BEGIN ORIGINAL ([^\n]+) ---$", text)
    ends = re.findall(r"(?m)^% --- END ORIGINAL ([^\n]+) ---$", text)
    assert starts == ends == fragments, (bundle, starts, ends)
    for fragment in fragments:
        assert from_chapters(book, fragment).strip(), fragment
