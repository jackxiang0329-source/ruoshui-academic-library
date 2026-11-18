"""Validate the exercise, family, and hint mappings, and optionally both PDFs."""

import argparse
import csv
import re
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISE = re.compile(
    r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}"
    r"(?:% (\d\d-\d\d) n=(\d+))?\n(.*?)\n\\end\{\1\}",
    re.DOTALL,
)
PDF_NUMBER = re.compile(r"^[^\S\n]*第[^\S\n]*(\d+)[^\S\n]*题(?:\s|$)", re.MULTILINE)
CHAPTER = re.compile(r"\\topic\{([^{}]+)\}\{(\d+)\}\{(\d+)\}")
GUIDE = re.compile(r"\\guidechapter\{(\d+)\}\{([^{}]+)\}\{([^{}]+)\}")
HINT = re.compile(
    r"^\\guideitem\{([^{}]+)\}\{(证明|计算|构造|反例)\}\{([123])\}\{\n(.+?)\n\}",
    re.MULTILINE | re.DOTALL,
)


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(name):
    with (ROOT / "docs" / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))[1:]


def check_sources():
    expected_files = [f"{i:02}.tex" for i in range(1, 21)]
    for directory in ("chapters", "guide/chapters"):
        found = [p.name for p in sorted((ROOT / directory).glob("*.tex"))]
        ensure(found == expected_files, f"Expected exactly chapters 01–20 in {directory}.")
    contents = (ROOT / "contents.tex").read_text(encoding="utf-8")
    all_prompts = set()
    questions = []
    hint_groups = []
    topics = []
    family_rows = []
    times = {"1": "15–25 分钟", "2": "25–40 分钟", "3": "40 分钟以上"}

    for chapter, filename in enumerate(expected_files, start=1):
        source = (ROOT / "chapters" / filename).read_text(encoding="utf-8")
        guide = (ROOT / "guide" / "chapters" / filename).read_text(encoding="utf-8")
        heading = CHAPTER.match(source)
        start = 50 * (chapter - 1) + 1
        end = start + 49
        ensure(heading and heading.groups()[1:] == (str(start), str(end)), f"Wrong chapter header in {filename}.")
        title = heading[1]
        guide_heading = GUIDE.match(guide)
        ensure(guide_heading and guide_heading.groups()[:2] == (str(chapter), title), f"Wrong guide header in {filename}.")
        prerequisite = guide_heading[3]
        row = rf"\contentsrow{{{chapter:02}}}{{{title}}}{{{start}–{end}}}{{chap:{chapter}}}"
        ensure(row in contents, f"Missing or incorrect contents row for {filename}.")
        topics.append((title, start, end))
        exercises = EXERCISE.findall(source)
        hints = HINT.findall(guide)
        ensure(len(hints) == 20 and all(hint[3].strip() for hint in hints), f"Expected 20 complete hints in {filename}.")
        ensure([int(ex[1]) for ex in exercises] == list(range(start, end + 1)), f"Incorrect numbering in {filename}.")

        families = defaultdict(list)
        supplemental = []
        for offset, (kind, number, family, parameter, prompt) in enumerate(exercises):
            is_family = offset < 40
            slot = offset % 10 if is_family else offset - 30
            expected_kind = "bookexercise" if is_family else "supplementexercise"
            ensure(kind == expected_kind, f"Incorrect environment for {number}.")
            normalized = " ".join(prompt.split())
            ensure(normalized and normalized not in all_prompts and "@" not in prompt, f"Empty, repeated, or unresolved exercise {number}.")
            all_prompts.add(normalized)
            title_for_item, category, difficulty, _ = hints[slot]
            hint_id = f"{chapter:02}-{slot+1:02}"
            if is_family:
                ensure(family == hint_id and parameter, f"Incorrect family or parameter for {number}.")
                families[family].append((int(number), int(parameter)))
            else:
                ensure(not family and not parameter, f"Unexpected family for supplement {number}.")
                supplemental.append([int(number)])
            questions.append([number, f"{chapter:02}", title_for_item, category, difficulty,
                              times[difficulty], prerequisite, family, parameter, hint_id])

        for i, (family, entries) in enumerate(sorted(families.items())):
            numbers, params = map(list, zip(*entries))
            ensure(len(entries) == 4 and params == list(range(params[0], params[0] + 4)),
                   f"Expected four consecutive, increasing parameters in {family}.")
            hint_groups.append(numbers)
            family_rows.append([family, hints[i][0], ",".join(map(str, numbers)), ",".join(map(str, params))])
        hint_groups.extend(supplemental)

    ensure(questions == read_csv("exercises.csv"), "Question/guide index and the TeX sources disagree.")
    declared = read_csv("families.csv")
    ensure(family_rows == [r[:4] for r in declared] and all(r[4] for r in declared), "Family index and TeX sources disagree.")
    return topics, hint_groups


def extract(pdf):
    text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], encoding="utf-8")
    ensure(not re.search(r"[\x00-\x08\x0b\x0e-\x1f\ufffd]", text),
           f"Control characters or missing Unicode characters in extracted {pdf.name}.")
    log = pdf.with_suffix(".log").read_text(encoding="utf-8")
    ensure(not re.search(r"Missing character:|undefined references|multiply defined|Overfull \\[hv]box", log, re.IGNORECASE),
           f"Unresolved references, missing glyphs, or overfull boxes in {pdf.name}.")
    return text


def check_navigation(pdf_path, extracted, topics):
    import fitz

    with fitz.open(pdf_path) as pdf:
        directory = next(
            (i for i, text in enumerate(extracted.split("\f")) if text.lstrip().startswith("目录")),
            None,
        )
        ensure(directory is not None, f"Missing printed contents in {pdf_path.name}.")
        entries = {title.split("（")[0]: page for _, title, page in pdf.get_toc()}
        links = {link["page"] + 1 for link in pdf[directory].get_links() if link.get("page", -1) >= 0}
        for title, start, end in topics:
            part = f"{start}–{end}"
            row = next((ln for ln in extracted.split("\f")[directory].splitlines() if part in ln), "")
            page = entries.get(title)
            ensure(row and page and page in links, f"Missing contents or bookmark to {title} in {pdf_path.name}.")
            label = pdf[page - 1].get_label()
            ensure(label and row.split()[-1] == label, f"Printed page {row} does not match destination {label}.")
        return len(pdf)


def check_book(pdf, topics):
    text = extract(pdf)
    numbers = PDF_NUMBER.findall(text)
    ensure(list(map(int, numbers)) == list(range(1, 1001)), f"PDF numbering failed ({len(numbers)} labels found).")
    ensure("⪰" in text and "↦" in text and "7→" not in text, "Expected searchable inequality and mapping symbols.")
    ensure(text.count("公众号") == 1, "The imprint should appear exactly once.")
    pages = check_navigation(pdf, text, topics)
    check_index_links(pdf, text)
    return pages


def check_index_links(path, text):
    import fitz

    pages_by_number = {
        int(number): i
        for i, page in enumerate(text.split("\f"))
        for number in PDF_NUMBER.findall(page)
    }
    with fitz.open(path) as pdf:
        start = next((page-1 for _, title, page in pdf.get_toc() if title == "专题与符号索引"), None)
        ensure(start is not None, "Missing topic index bookmark.")
        named = pdf.resolve_names()
        for number, page in pages_by_number.items():
            ensure(named.get(f"bookexercise.{number}", {}).get("page") == page,
                   f"Exercise {number} has no anchor on its printed page.")
        link_count = sum(len(page.get_links()) for page in pdf[start:])
        ensure(link_count >= len(pages_by_number), "Some topic index exercise links are missing.")


def check_guide(pdf, topics, groups):
    text = extract(pdf)
    rows = re.findall(r"题号[^\S\n]*(\d+(?:[^\S\n]+\d+){0,3})[^\S\n]*$", text, re.MULTILINE)
    actual = [list(map(int, row.split())) for row in rows]
    ensure(actual == groups, f"PDF guide mapping failed ({len(actual)} entries found).")
    return check_navigation(pdf, text, topics)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="?", type=Path)
    parser.add_argument("hints", nargs="?", type=Path)
    args = parser.parse_args()
    topics, groups = check_sources()
    if args.pdf:
        print(f"Exercise volume: {check_book(args.pdf, topics)} pages.")
    if args.hints:
        print(f"Guide: {check_guide(args.hints, topics, groups)} pages.")
    print("Validated 1,000 exercises, 200 parameter families, 200 supplements, and 400 hint mappings.")


if __name__ == "__main__":
    main()
