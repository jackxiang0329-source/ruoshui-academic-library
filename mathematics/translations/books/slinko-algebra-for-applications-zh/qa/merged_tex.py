#!/usr/bin/env python3
"""Preserve exact per-fragment checks when printed-page TeX files are merged.

The original text remains inside explicitly named comment markers; tests can
still read and validate precisely the old source slice, not just a whole book.
"""
from pathlib import Path
import hashlib
import re

MERGED = {
    "ch9_2.tex": ["ch9_2_1.tex","ch9_2_2.tex","ch9_2_3.tex"],
    "ch8_1.tex": ["ch8_1_1.tex","ch8_1_2.tex","ch8_1_3.tex"],
    "ch8_2.tex": ["ch8_2_1.tex","ch8_2_2.tex","ch8_2_3.tex","ch8_2_4.tex"],
    "ch7_1.tex": ["ch7_1_1.tex","ch7_1_2.tex","ch7_1_3.tex","ch7_1_4.tex","ch7_1_5.tex","ch7_1_6.tex","ch7_1_7.tex","ch7_1_8.tex"],
    "ch7_2.tex": ["ch7_2_1.tex","ch7_2_2.tex"],
    "ch7_3.tex": ["ch7_3_1.tex","ch7_3_2.tex","ch7_3_3.tex"],
    "ch5_1.tex": ["ch5_1_1.tex","ch5_1_2.tex","ch5_1_3.tex","ch5_1_4.tex"],
    "ch5_2.tex": ["ch5_2_1.tex","ch5_2_2.tex"],
    "ch5_3.tex": ["ch5_3_1.tex","ch5_3_2.tex"],
    "ch6_1.tex": ["ch6_1_1.tex","ch6_1_2.tex"],
    "ch6_2.tex": ["ch6_2_1.tex","ch6_2_2.tex","ch6_2_3.tex"],
    "ch4_1.tex": ["ch4_1_1.tex","ch4_1_2.tex","ch4_1_3.tex"],
    "ch4_2.tex": ["ch4_2_1.tex","ch4_2_2.tex","ch4_2_3_4.tex"],
    "ch3_1.tex": ["ch3_1_1.tex","ch3_1_2.tex","ch3_1_3.tex","ch3_1_4.tex","ch3_1_5.tex","ch3_1_6.tex","ch3_1_7.tex"],
    "ch3_2.tex": ["ch3_2_1.tex","ch3_2_2.tex","ch3_2_3.tex","ch3_2_4.tex"],
    "ch3_3.tex": ["ch3_3_1.tex","ch3_3_2.tex","ch3_3_3.tex"],
    "ch3_4.tex": ["ch3_4_1.tex","ch3_4_2.tex"],
    "ch11_6.tex": ["ch11_6_1_1.tex","ch11_6_1_2.tex","ch11_6_2_1.tex","ch11_6_2_2_a.tex","ch11_6_2_2_b.tex","ch11_6_2_3.tex"],
    "ch11_5.tex": ["ch11_5_1_1.tex","ch11_5_1_2.tex","ch11_5_1_3.tex","ch11_5_1_4.tex","ch11_5_2_1.tex","ch11_5_2_2.tex","ch11_5_3_2.tex"],
    "ch11_4.tex": ["ch11_4_1_1.tex","ch11_4_1_2.tex","ch11_4_1_3.tex","ch11_4_2_1.tex","ch11_4_2_2.tex","ch11_4_2_4.tex","ch11_4_3.tex"],
    "ch11_3.tex": ["ch11_3_1_1.tex","ch11_3_1_3.tex","ch11_3_1_4.tex","ch11_3_1_5.tex","ch11_3_1_6.tex","ch11_3_1_7.tex","ch11_3_2_1.tex","ch11_3_2_2.tex","ch11_3_2_3.tex","ch11_3_2_4.tex","ch11_3_3_1.tex","ch11_3_3_2.tex","ch11_3_3_3.tex","ch11_3_4_1.tex","ch11_3_4_2.tex"],
    "ch11_2.tex": ["ch11_2_1_1.tex","ch11_2_1_2.tex","ch11_2_1_3.tex","ch11_2_3_1.tex","ch11_2_3_2.tex","ch11_2_4_1.tex","ch11_2_4_2.tex","ch11_2_4_3.tex","ch11_2_5.tex"],
    "ch11_1.tex": ["ch11_1_1.tex","ch11_1_2.tex","ch11_1_3.tex","ch11_1_4.tex","ch11_1_5.tex","ch11_1_6.tex","ch11_1_7.tex","ch11_1_8.tex","ch11_1_9.tex"],
    "ch11_7.tex": ["ch11_7_1_1.tex","ch11_7_1_2.tex","ch11_7_1_3.tex","ch11_7_1_4.tex","ch11_7_1_5.tex","ch11_7_1_6.tex","ch11_7_1_7.tex","ch11_7_1_8.tex","ch11_7_2_1.tex","ch11_7_2_2.tex","ch11_7_3_1.tex","ch11_7_3_2.tex","ch11_7_3_3.tex"],
    "ch11_8.tex": ["ch11_8_1_2.tex","ch11_8_1_3.tex","ch11_8_2_1.tex","ch11_8_2_2.tex","ch11_8_2_3.tex","ch11_8_2_4.tex"],
}


# Chapter 11 now has one physical file with eight logically separate sections.
# All old logical page identifiers remain retrievable by name.
CHAPTER_PARTS = [f"ch11_{i}.tex" for i in range(1, 9)]
# Older chapters remain addressable by their historic physical source names.
CHAPTER_GROUPS = {
    "ch1.tex": ["ch1.tex", "ch1_3.tex", "ch1_4.tex", "ch1_5.tex"],
    "ch2_1.tex": ["ch2_1.tex", "ch2_1_hill.tex", "ch2_2.tex",
                 "ch2_3_1.tex", "ch2_3_2.tex", "ch2_4_1.tex",
                 "ch2_4_2.tex", "ch2_4_3.tex", "ch2_5.tex"],
    "ch3_1.tex": ["ch3_1.tex", "ch3_2.tex", "ch3_3.tex", "ch3_4.tex"],
    "ch4_1.tex": ["ch4_1.tex", "ch4_2.tex", "ch4_3.tex"],
    "ch5_1.tex": ["ch5_1.tex", "ch5_2.tex", "ch5_3.tex"],
    "ch6_1.tex": ["ch6_1.tex", "ch6_2.tex", "ch6_3.tex"],
    "ch7_1.tex": ["ch7_1.tex", "ch7_2.tex", "ch7_3.tex"],
    "ch8_1.tex": ["ch8_1.tex", "ch8_2.tex", "ch8_3.tex"],
    "ch9_1.tex": ["ch9_1.tex", "ch9_2.tex", "ch9_3.tex",
                 "ch9_4_1.tex", "ch9_4_2.tex", "ch9_4_3.tex",
                 "ch9_4_4.tex"],
}


def _source_part(book: Path, filename: str) -> str:
    physical = "ch11.tex" if filename in CHAPTER_PARTS else next(
        (name for name, parts in CHAPTER_GROUPS.items() if filename in parts),
        None,
    )
    assert physical is not None, ("unknown source part", filename)
    text = (book / "chapters" / physical).read_text(encoding="utf-8")
    start = "% --- BEGIN SOURCE " + filename + " ---"
    end = "% --- END SOURCE " + filename + " ---"
    found = re.findall(
        r"(?ms)^" + re.escape(start) + r"\n(.*?)^" + re.escape(end) + r"$",
        text,
    )
    assert len(found) == 1, ("missing or duplicate chapter 11 part", filename)
    sha_line, separator, content = found[0].partition("\n")
    assert separator and sha_line.startswith("% Legacy chapter-part Git blob SHA: ")
    assert content.endswith("\n"), filename
    restored = content[:-1]  # one separator newline was appended during re-packing
    original_bytes = restored.encode("utf-8")
    actual = hashlib.sha1(
        b"blob " + str(len(original_bytes)).encode("ascii") + b"\0" + original_bytes
    ).hexdigest()
    expected = sha_line.removeprefix("% Legacy chapter-part Git blob SHA: ")
    assert actual == expected, ("Chapter 11 source SHA mismatch", filename, actual, expected)
    return restored



# Standalone original book-end files are now housed in one consecutive
# source file. Restore exact UTF-8 bytes before any old per-file QA.
BOOK_ENDMATTER = "book-endmatter-combined.tex"
BOOK_ENDMATTER_PARTS = (
    ("ch11_references.tex", "c5d8d6e02006ced26e86e42e160d6dd7b2ee9c91", 4336),
    ("index_zh.tex", "79312bdf9f24bdb444ce245b564ee1d822ad4bab", 19603),
)


def archived_endmatter(book: Path, filename: str) -> str:
    entries = {name: (sha, size) for name, sha, size in BOOK_ENDMATTER_PARTS}
    if filename not in entries:
        raise FileNotFoundError(filename)
    sha, size = entries[filename]
    data = (book / "chapters" / BOOK_ENDMATTER).read_bytes()
    begin = (f"% === BEGIN ARCHIVED SOURCE chapters/{filename} "
             f"SHA {sha} BYTES {size} ===\n").encode("utf-8")
    end = f"% === END ARCHIVED SOURCE chapters/{filename} ===\n".encode("utf-8")
    assert data.count(begin) == data.count(end) == 1, filename
    start = data.index(begin) + len(begin)
    original = data[start:start + size]
    assert len(original) == size and original.endswith(b"\n"), filename
    assert data[start + size:start + size + len(end)] == end, filename
    actual_sha = hashlib.sha1(
        b"blob " + str(size).encode("ascii") + b"\0" + original
    ).hexdigest()
    assert actual_sha == sha, ("historical Git blob changed", filename)
    assert not (book / "chapters" / filename).exists(), filename
    return original.decode("utf-8")


def verify_endmatter_archive(book: Path) -> None:
    data = (book / "chapters" / BOOK_ENDMATTER).read_bytes()
    positions = []
    for filename, sha, size in BOOK_ENDMATTER_PARTS:
        marker = (f"% === BEGIN ARCHIVED SOURCE chapters/{filename} "
                  f"SHA {sha} BYTES {size} ===\n").encode("utf-8")
        positions.append(data.index(marker))
        archived_endmatter(book, filename)
    assert positions == sorted(positions), "Bibliography/index order changed"
    master = (book / "main.tex").read_text(encoding="utf-8")
    assert master.count(r"\input{chapters/book-endmatter-combined.tex}") == 1
    assert r"\input{chapters/ch11_references.tex}" not in master
    assert r"\input{chapters/index_zh.tex}" not in master


def source_position(book: Path, filename: str) -> tuple[int, int, int]:
    master = (book / "main.tex").read_text(encoding="utf-8")
    if filename in {name for name, _, _ in BOOK_ENDMATTER_PARTS}:
        verify_endmatter_archive(book)
        needle = r"\input{chapters/book-endmatter-combined.tex}"
        return (master.index(needle), 0 if filename == "ch11_references.tex" else 1, 0)
    if filename in CHAPTER_PARTS:
        needle = r"\input{chapters/ch11.tex}"
        assert master.count(needle) == 1, filename
        return (master.index(needle), CHAPTER_PARTS.index(filename), 0)
    for physical, parts in CHAPTER_GROUPS.items():
        if filename in parts:
            needle = r"\input{chapters/" + physical + "}"
            assert master.count(needle) == 1, filename
            return (master.index(needle), parts.index(filename), 0)
    for merged, fragments in MERGED.items():
        if filename not in fragments:
            continue
        if merged in CHAPTER_PARTS:
            needle = r"\input{chapters/ch11.tex}"
            assert master.count(needle) == 1, filename
            return (master.index(needle), CHAPTER_PARTS.index(merged), fragments.index(filename))
        for physical, parts in CHAPTER_GROUPS.items():
            if merged in parts:
                needle = r"\input{chapters/" + physical + "}"
                assert master.count(needle) == 1, filename
                return (master.index(needle), parts.index(merged), fragments.index(filename))
        needle = r"\input{chapters/" + merged + "}"
        assert master.count(needle) == 1, filename
        return (master.index(needle), 0, fragments.index(filename))
    needle = r"\input{chapters/" + filename + "}"
    assert master.count(needle) == 1, filename
    return (master.index(needle), 0, 0)


def from_chapters(book: Path, filename: str) -> str:
    if filename in {name for name, _, _ in BOOK_ENDMATTER_PARTS}:
        return archived_endmatter(book, filename)
    # Even if a historical source is also the *new* physical filename
    # (e.g. ch3_1.tex), return its old exact logical slice to QA callers.
    if any(filename in parts for parts in CHAPTER_GROUPS.values()):
        return _source_part(book, filename)
    path = book / "chapters" / filename
    if path.is_file():
        return path.read_text(encoding="utf-8")
    if filename in CHAPTER_PARTS:
        return _source_part(book, filename)
    if filename.startswith("index_zh_") and filename.endswith(".tex"):
        text = archived_endmatter(book, "index_zh.tex")
        start = "% --- BEGIN ORIGINAL " + filename + " ---"
        end = "% --- END ORIGINAL " + filename + " ---"
        parts = re.findall(
            r"(?ms)^" + re.escape(start) + r"\n(.*?)^" + re.escape(end) + r"$",
            text,
        )
        assert len(parts) == 1, ("missing or duplicated subject-index part", filename)
        return parts[0]
    for merged, fragments in MERGED.items():
        if filename not in fragments:
            continue
        text = from_chapters(book, merged)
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
    text = ((book / "chapters" / bundle).read_text(encoding="utf-8")
            if bundle == "ch11.tex" or bundle in CHAPTER_GROUPS
            else from_chapters(book, bundle))
    if bundle == "ch11.tex" or bundle in CHAPTER_GROUPS:
        parts = CHAPTER_PARTS if bundle == "ch11.tex" else CHAPTER_GROUPS[bundle]
        starts = re.findall(r"(?m)^% --- BEGIN SOURCE ([^\n]+) ---$", text)
        ends = re.findall(r"(?m)^% --- END SOURCE ([^\n]+) ---$", text)
        assert starts == ends == parts, (bundle, starts, ends)
        for section in parts:
            old_section = _source_part(book, section)
            assert old_section.strip(), section
            if section in MERGED:
                original_parts = MERGED[section]
                internal_starts = re.findall(
                    r"(?m)^% --- BEGIN ORIGINAL ([^\n]+) ---$", old_section)
                internal_ends = re.findall(
                    r"(?m)^% --- END ORIGINAL ([^\n]+) ---$", old_section)
                assert internal_starts == internal_ends == original_parts, section
                for fragment in original_parts:
                    assert from_chapters(book, fragment).strip(), fragment
        return
    fragments = MERGED[bundle]
    starts = re.findall(r"(?m)^% --- BEGIN ORIGINAL ([^\n]+) ---$", text)
    ends = re.findall(r"(?m)^% --- END ORIGINAL ([^\n]+) ---$", text)
    assert starts == ends == fragments, (bundle, starts, ends)
    for fragment in fragments:
        assert from_chapters(book, fragment).strip(), fragment
