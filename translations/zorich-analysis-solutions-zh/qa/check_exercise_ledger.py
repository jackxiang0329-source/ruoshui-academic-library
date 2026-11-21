#!/usr/bin/env python3
"""Strictly structural Zorich exercise registry QA (NOT a mathematical proof checker)."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (("I", "zorich_solutions.tex", 346, 39), ("II", "zorich_solutions_ii.tex", 413, 56))
LEDGER = ROOT / "qa" / "exercise-review-ledger.csv"
MACRO_START = re.compile(r"\\Zorich(Section|Exercise)\{")
NUMBER = re.compile(r"(?:^|\s)习题\s*(\d+)\b")
FIELDS = ("卷", "章节", "题号", "题目标题", "逐问原著核验", "独立证明终验", "最近专项记录", "备注")
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")



def read_braced_argument(src: str, start: int, filename: str) -> str:
    """Extract a complete LaTeX argument with nested braces, preserving source text."""
    depth = 1
    pos = start
    output = []
    while pos < len(src):
        ch = src[pos]
        if ch == "\\" and pos + 1 < len(src):
            output.append(src[pos:pos + 2])
            pos += 2
            continue
        if ch == "{":
            depth += 1
            output.append(ch)
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return "".join(output)
            output.append(ch)
        else:
            output.append(ch)
        pos += 1
    raise ValueError(f"{filename}: unbalanced macro braces at {start}")


def parse_exercises() -> list[tuple[str, str, str, str]]:
    records = []
    for volume, filename, expected_count, expected_sections in SOURCE:
        src = (ROOT / filename).read_text(encoding="utf-8")
        control = CONTROL_CHARS.search(src)
        if control:
            raise ValueError(f"{filename}: forbidden control character U+{ord(control.group()):04X} at offset {control.start()}")
        # Ignore LaTeX row breaks such as \\[2pt]: the second backslash
        # must not be mistaken for the \[ display-math opening token.
        displays = re.finditer(r"(?<!\\)\\\[|(?<!\\)\\\]", src)
        display_depth = 0
        for mark in displays:
            if mark.group() == r"\[":
                if display_depth:
                    raise ValueError(f"{filename}: nested display opening at {mark.start()}")
                display_depth = 1
            else:
                if not display_depth:
                    raise ValueError(f"{filename}: display closing without opening at {mark.start()}")
                display_depth = 0
        if display_depth:
            raise ValueError(f"{filename}: unclosed display math")
        section = None
        section_names = set()
        index = 0
        count = 0
        for m in MACRO_START.finditer(src):
            name = read_braced_argument(src, m.end(), filename)
            if m.group(1) == "Section":
                if section is not None and index == 0:
                    raise ValueError(f"{filename}: empty exercise section: {section}")
                if not name or name in section_names:
                    raise ValueError(f"{filename}: empty or duplicate section: {name}")
                section_names.add(name)
                section = name
                index = 0
                continue
            title = name
            if section is None:
                raise ValueError(f"{filename}: exercise without section: {title}")
            number = NUMBER.search(title)
            if number is None:
                raise ValueError(f"{filename}: unnumbered exercise: {title}")
            index += 1
            actual = int(number.group(1))
            if actual != index:
                raise ValueError(f"{filename}: section {section!r}, expected {index}, got {actual}")
            records.append((volume, section, str(actual), title))
            count += 1
        if section is not None and index == 0:
            raise ValueError(f"{filename}: empty final exercise section: {section}")
        if len(section_names) != expected_sections:
            raise ValueError(f"{filename}: expected {expected_sections} sections, got {len(section_names)}")
        if count != expected_count:
            raise ValueError(f"{filename}: expected {expected_count}, got {count}")
    if len(records) != 759 or len(set(records)) != 759:
        raise ValueError("global number/uniqueness failure")
    return records


def check_build_entrypoints() -> None:
    """Verify the shared-frontmatter source graph after file consolidation."""
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    vol2 = (ROOT / "main-ii.tex").read_text(encoding="utf-8")
    front = (ROOT / "frontmatter.tex").read_text(encoding="utf-8")
    required = (
        (main, r"\providecommand{\ZorichFrontmatter}{frontmatter.tex}", "I frontmatter"),
        (main, r"\input{\ZorichFrontmatter}", "shared frontmatter include"),
        (main, r"\input{\ZorichExercises}", "shared exercise include"),
        (main, r"\providecommand{\ZorichExercises}{zorich_solutions.tex}", "I exercise source"),
        (vol2, r"\newcommand{\ZorichVolumeTwo}{}", "volume II selector"),
        (vol2, r"\newcommand{\ZorichExercises}{zorich_solutions_ii.tex}", "II exercise source"),
        (vol2, r"\input{main.tex}", "shared preamble"),
        (front, r"\ifdefined\ZorichVolumeTwo", "conditional frontmatter"),
        (front, "10.1007/978-3-662-48792-1", "I source DOI"),
        (front, "10.1007/978-3-662-48993-2", "II source DOI"),
        (front, r"\chapter*{数学符号速查}", "I symbol reference"),
    )
    for content, literal, description in required:
        if literal not in content:
            raise ValueError(f"broken shared-TeX dependency: {description}")
    if any("frontmatter-ii.tex" in content for content in (main, vol2, front)):
        raise ValueError("obsolete frontmatter-ii.tex is still referenced")
    if (front.count(r"\ifdefined\ZorichVolumeTwo"),
        front.count(r"\else"), front.count(r"\fi")) != (3, 3, 3):
        raise ValueError("shared frontmatter branches are not balanced")



def main() -> int:
    check_build_entrypoints()
    expected = parse_exercises()
    with LEDGER.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("ledger header was changed")
        actual = list(reader)
    for row_no, row in enumerate(actual, start=2):
        if any(CONTROL_CHARS.search(value or "") for value in row.values()):
            raise ValueError(f"ledger line {row_no}: forbidden control character")
    if len(actual) != len(expected):
        raise ValueError(f"ledger rows {len(actual)} != source exercises {len(expected)}")
    for row_no, (row, source_row) in enumerate(zip(actual, expected), start=2):
        key = tuple(row[k] for k in FIELDS[:4])
        if key != source_row:
            raise ValueError(f"ledger line {row_no}: {key!r} != {source_row!r}")
        if not row["逐问原著核验"] or not row["独立证明终验"]:
            raise ValueError(f"ledger line {row_no}: empty verification status")
    open_problem = [row for row in actual
                    if row["卷"] == "II" and row["章节"].startswith("10.7.1")
                    and row["题号"] == "8"]
    if len(open_problem) != 1 or "缺完整证明或反例" not in open_problem[0]["备注"]:
        raise ValueError("unresolved II §10.7.1 #8(c) must remain visible")
    print(f"STRUCTURE OK: {len(expected)} exercises (I:346 / 39 sections; II:413 / 56 sections); "
          "ledger matches sources; shared TeX entrypoints intact; no empty/duplicate sections or control chars. "
          "MATHEMATICAL PROOFS NOT CERTIFIED.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, csv.Error) as exc:
        print("STRUCTURE ERROR:", exc, file=sys.stderr)
        sys.exit(1)
