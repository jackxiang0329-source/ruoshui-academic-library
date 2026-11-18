"""Check chapter sources and a compiled copy of the exercise book."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISE = re.compile(
    r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}\n(.*?)"
    r"\n\\end\{\1\}",
    re.DOTALL,
)
CHAPTER = re.compile(r"\\topic\{([^{}]+)\}\{(\d+)\}\{(\d+)\}")


def check_sources():
    chapters = sorted((ROOT / "chapters").glob("*.tex"))
    if [p.stem for p in chapters] != [f"{i:02}" for i in range(1, 21)]:
        raise ValueError("Expected chapters 01–20.")
    contents = (ROOT / "contents.tex").read_text(encoding="utf-8")
    all_prompts = set()
    for chapter, path in enumerate(chapters, start=1):
        source = path.read_text(encoding="utf-8")
        heading = CHAPTER.match(source)
        start = 50 * (chapter - 1) + 1
        end = start + 49
        if not heading or heading.groups()[1:] != (str(start), str(end)):
            raise ValueError(f"Wrong chapter header in {path.name}.")
        title = heading.group(1)
        row = rf"\contentsrow{{{chapter:02}}}{{{title}}}{{{start}–{end}}}{{chap:{chapter}}}"
        if row not in contents:
            raise ValueError(f"Missing or incorrect contents row for {path.name}.")
        exercises = EXERCISE.findall(source)
        numbers = [int(number) for _, number, _ in exercises]
        if numbers != list(range(start, end + 1)):
            raise ValueError(f"Incorrect numbering in {path.name}.")
        for kind, number, prompt in exercises:
            expected = "bookexercise" if int(number) < end - 9 else "supplementexercise"
            if kind != expected:
                raise ValueError(f"Incorrect exercise environment for exercise {number}.")
            normalized = " ".join(prompt.split())
            if not normalized or normalized in all_prompts or "@" in prompt:
                raise ValueError(f"Empty, repeated, or unresolved exercise {number}.")
            all_prompts.add(normalized)


def check_pdf(pdf):
    extracted = subprocess.check_output(
        ["pdftotext", "-layout", str(pdf), "-"], encoding="utf-8"
    )
    numbers = re.findall(r"^\s*第\s*(\d+)\s*题(?:\s|$)", extracted, re.MULTILINE)
    if list(map(int, numbers)) != list(range(1, 1001)):
        raise ValueError(f"PDF exercise numbering failed ({len(numbers)} labels found).")
    log = pdf.with_suffix(".log").read_text(encoding="utf-8")
    if re.search(
        r"Missing character:|undefined references|multiply defined|Overfull \\[hv]box",
        log,
        re.IGNORECASE,
    ):
        raise ValueError("The compilation log reports unresolved references or layout errors.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="?", type=Path)
    args = parser.parse_args()
    check_sources()
    if args.pdf is not None:
        check_pdf(args.pdf)
    print("Validated 20 chapters and 1,000 consecutively numbered exercises.")


if __name__ == "__main__":
    main()
