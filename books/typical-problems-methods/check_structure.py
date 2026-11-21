#!/usr/bin/env python3
"""Check repository transcription structure; this does not certify proofs or OCR fidelity."""
import hashlib
import csv
import json
import io
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "qa" / "evidence"
# Archived source-page CSV and JSON reports are read in memory, not regenerated.
_EVIDENCE = json.loads((EVIDENCE / "BUNDLE.json").read_text(encoding="utf-8"))["files"]
assert len(_EVIDENCE) == 76, "expected 76 source-evidence artifacts"


def evidence_open(name):
    record = _EVIDENCE[name]
    payload = record["text"].encode("utf-8")
    sha = hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    ).hexdigest()
    assert len(payload) == record["bytes"] and sha == record["sha"], (
        name, "consolidated source evidence differs from original Git blob"
    )
    return io.StringIO(record["text"], newline="")


# Full bundle integrity, including source reports not used by current QA checks.
for _source_name in _EVIDENCE:
    evidence_open(_source_name).close()

errors = []
report = {"scope": "TeX structure and declared coverage, not mathematical certification", "chapters": []}
progress = (ROOT / "PROGRESS.md").read_text(encoding="utf-8")
expected = {}
for section, count, extra in re.findall(
    r"^\| (\d+\.\d+) \|[^\n]*?已录入 (\d+) 题(?:，另含正文题 (\d+) 道)?", progress, re.M
):
    expected[section] = (int(count), int(extra or 0))
seen_sections = set()
all_numbered = []
totals = Counter()

for chapter in range(1, 8):
    path = ROOT / f"ch{chapter:02d}.tex"
    raw = path.read_bytes()
    source = raw.decode("utf-8")
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    ids = re.findall(r"\\begin\{peiproblem\}\{([^}\n]+)\}", source)
    numbered = [item for item in ids if re.fullmatch(r"\d+\.\d+\.\d+", item)]
    all_numbered.extend(numbered)
    # Each complete problem must be followed by exactly one nonempty solution.
    units = re.split(r"(?=\\begin\{peiproblem\})", source)[1:]
    for index, unit in enumerate(units):
        problem_end = unit.find(r"\end{peiproblem}")
        solutions = re.findall(r"\\begin\{lecturesolution\}(.*?)\\end\{lecturesolution\}", unit, re.S)
        if problem_end < 0 or len(solutions) != 1 or not solutions[0].strip():
            errors.append(f"{path.name}: problem {index + 1} lacks one complete nonempty solution")
        if unit.find(r"\begin{lecturesolution}") < problem_end:
            errors.append(f"{path.name}: solution precedes problem end at item {index + 1}")
    # Nested environment pairs must agree, not merely have equal totals.
    stack = []
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", source):
        action, env = match.groups()
        if action == "begin":
            stack.append(env)
        elif not stack or stack.pop() != env:
            errors.append(f"{path.name}: mismatched environment ending {env}")
    if stack:
        errors.append(f"{path.name}: unclosed environments {stack}")
    if source.count(r"\[") != source.count(r"\]"):
        errors.append(f"{path.name}: unbalanced display math delimiters")
    if re.search(r"(?<!\\)\b(?:qquad|quad|varepsilon|infty)\b", source):
        errors.append(f"{path.name}: possible missing TeX command backslash")
    if re.search(r"TODO|FIXME|待补解析|证明略", source):
        errors.append(f"{path.name}: unresolved draft marker")
    sections = re.split(r"\\lecturesection\{(\d+\.\d+) [^}]+\}", source)
    for section, body in zip(sections[1::2], sections[2::2]):
        seen_sections.add(section)
        section_ids = re.findall(r"\\begin\{peiproblem\}\{([^}\n]+)\}", body)
        numbered_ids = [item for item in section_ids if re.fullmatch(r"\d+\.\d+\.\d+", item)]
        if section not in expected:
            errors.append(f"{path.name}: undeclared section {section}")
            continue
        count, extra = expected[section]
        wanted = [f"{section}.{n}" for n in range(1, count + 1)]
        if numbered_ids != wanted:
            errors.append(f"{path.name}: missing, reordered, or unexpected numbered problem in {section}")
        if len(section_ids) - len(numbered_ids) != extra:
            errors.append(f"{path.name}: body-problem count differs from PROGRESS in {section}")
    record = {"file": path.name, "sha256": hashlib.sha256(raw).hexdigest(),
              "numbered": len(numbered), "body": len(ids) - len(numbered), "total": len(ids)}
    report["chapters"].append(record)
    totals.update({key: record[key] for key in ("numbered", "body", "total")})

if seen_sections != set(expected):
    errors.append("chapter sections differ from the progress inventory")
if len(all_numbered) != len(set(all_numbered)):
    errors.append("duplicate numbered problem IDs")
declared_match = re.search(r"累计\s*(\d+)\s*道编号题及\s*(\d+)\s*道正文[^\n]*?共\s*(\d+)\s*道", progress)
if not declared_match:
    raise SystemExit("PROGRESS.md is missing its numbered/body/total inventory")
declared = dict(zip(("numbered", "body", "total"), map(int, declared_match.groups())))
if declared["numbered"] + declared["body"] != declared["total"]:
    errors.append("declared inventory total is not the sum of its parts")
if dict(totals) != declared:
    errors.append(f"inventory changed: expected {declared}, found {dict(totals)}")
chapter_six = (ROOT / "ch06.tex").read_text(encoding="utf-8")
def pdf_page(printed_page):
    # The source PDF inserts a divider after printed page 100.
    printed = int(printed_page)
    return printed + (19 if printed <= 100 else 20)


reviewed_scan_entries = 0
for section, count, filename in (("1.3", 26, "scan-audit-ch01-03.csv"),
                                  ("1.4", 9, "scan-audit-ch01-04.csv"),
                                  ("1.5", 27, "scan-audit-ch01-05.csv"),
                                  ("1.6", 10, "scan-audit-ch01-06.csv"),
                                  ("1.7", 1, "scan-audit-ch01-07.csv"),
                                  ("1.8", 5, "scan-audit-ch01-08.csv"),
                                  ("2.1", 29, "scan-audit-ch02-01.csv"),
                                  ("2.2", 26, "scan-audit-ch02-02.csv"),
                                  ("2.3", 2, "scan-audit-ch02-03.csv"),
                                  ("2.4", 12, "scan-audit-ch02-04.csv"),
                                  ("3.1", 22, "scan-audit-ch03-01.csv"),
                                  ("3.2", 36, "scan-audit-ch03-02.csv"),
                                  ("3.3", 11, "scan-audit-ch03-03.csv"),
                                  ("3.4", 23, "scan-audit-ch03-04.csv"),
                                  ("3.5", 13, "scan-audit-ch03-05.csv"),
                                  ("4.1", 11, "scan-audit-ch04-01.csv"),
                                  ("4.2", 7, "scan-audit-ch04-02.csv"),
                                  ("4.3", 33, "scan-audit-ch04-03.csv"),
                                  ("4.4", 13, "scan-audit-ch04-04.csv"),
                                  ("4.5", 18, "scan-audit-ch04-05.csv"),
                                  ("5.1", 32, "scan-audit-ch05-01.csv"),
                                  ("5.2", 30, "scan-audit-ch05-02.csv"),
                                  ("5.3", 15, "scan-audit-ch05-03.csv"),
                                  ("5.4", 18, "scan-audit-ch05-04.csv"),
                                  ("6.1", 23, "scan-audit-ch06-01.csv"),
                                  ("6.2", 24, "scan-audit-ch06-02.csv"),
                                  ("6.3", 37, "scan-audit-ch06-03.csv"),
                                  ("6.4", 25, "scan-audit-ch06-04.csv"),
                                  ("6.5", 5, "scan-audit-ch06-05.csv"),
                                  ("7.1", 35, "scan-audit-ch07-01.csv"),
                                  ("7.2", 32, "scan-audit-ch07-02.csv"),
                                  ("7.3", 22, "scan-audit-ch07-03.csv"),
                                  ("7.4", 25, "scan-audit-ch07-04.csv"),
                                  ("7.5", 12, "scan-audit-ch07-05.csv")):
    with evidence_open(filename) as stream:
        scan_rows = list(csv.DictReader(stream))
    if [row["题号"] for row in scan_rows] != [f"{section}.{n}" for n in range(1, count + 1)]:
        errors.append(f"section {section} scan crosswalk must cover exactly problems 1–{count} in order")
    scan_markers = re.findall(
        r"\\begin\{peiproblem\}\{(" + re.escape(section) +
        r"\.\d+)\}\s*\\peisourcepage\{(\d+)\}\{(\d+)\}",
        (ROOT / ("ch" + section.split(".")[0].zfill(2) + ".tex")).read_text(encoding="utf-8"))
    crosswalk = [(row["题号"], row["原书题头页"], row["整本PDF题头页"]) for row in scan_rows]
    if scan_markers != crosswalk:
        errors.append(f"section {section} TeX source-page markers differ from the scan crosswalk")
    if any(int(row["整本PDF题头页"]) != pdf_page(row["原书题头页"]) for row in scan_rows):
        errors.append(f"section {section} printed/PDF page offset is inconsistent")
    split_crosswalks = {
        "7.1": ("scan-audit-ch07-01-01-15.csv", "scan-audit-ch07-01-16-35.csv"),
        "7.2": ("scan-audit-ch07-02-01-15.csv", "scan-audit-ch07-02-16-32.csv"),
    }
    if section in split_crosswalks:
        chunks = []
        for chunk_name in split_crosswalks[section]:
            with evidence_open(chunk_name) as stream:
                chunks.extend(csv.DictReader(stream))
        if chunks != scan_rows:
            errors.append(f"section {section} canonical scan map differs from its two batch records")
    reviewed_scan_entries += len(scan_rows)
with evidence_open("scan-audit-ch06-05-body.csv") as stream:
    body_rows = list(csv.DictReader(stream))
for row in body_rows:
    marker = "\\begin{peiproblem}{" + row["题号"] + "}\n\\peisourcepage{" + row["原书题头页"] + "}{" + row["整本PDF题头页"] + "}"
    if marker not in chapter_six or int(row["整本PDF题头页"]) != pdf_page(row["原书题头页"]):
        errors.append("section 6.5 body crosswalk mismatch: " + row["题号"])
report["reviewed_body_scan_entries"] = len(body_rows)

chapter_one = (ROOT / "ch01.tex").read_text(encoding="utf-8")
chapter_two = (ROOT / "ch02.tex").read_text(encoding="utf-8")
chapter_three = (ROOT / "ch03.tex").read_text(encoding="utf-8")
chapter_four = (ROOT / "ch04.tex").read_text(encoding="utf-8")
chapter_five = (ROOT / "ch05.tex").read_text(encoding="utf-8")
chapter_seven = (ROOT / "ch07.tex").read_text(encoding="utf-8")
chapter_sections = re.split(
    r"\\lecturesection\{(\d+\.\d+) [^}]+\}", "\n".join((chapter_one, chapter_two, chapter_three, chapter_four, chapter_five, chapter_six, chapter_seven))
)
reviewed_sections = {"5.4", "6.1", "6.2", "6.3", "6.4", "7.1", "7.2", "7.3", "7.4", "7.5"}
reviewed_prefix_lengths = {"5.4": 17}
body_md_titles = []
for section, contents in zip(chapter_sections[1::2], chapter_sections[2::2]):
    if section not in reviewed_sections:
        continue
    titles = [
        title for title in re.findall(r"\\begin\{peiproblem\}\{([^}\n]+)\}", contents)
        if not re.fullmatch(r"\d+\.\d+\.\d+", title)
    ]
    body_md_titles.extend((section, title) for title in titles[:reviewed_prefix_lengths.get(section)])
body_md_rows = []
for filename in (
    "md-audit-ch05-04-body-01-16.csv",
    "md-audit-ch06-01-02-body.csv",
    "md-audit-ch06-03-04-body.csv",
    "md-audit-ch07-01-body.csv",
    "md-audit-ch07-02-03-body.csv",
    "md-audit-ch07-04-05-body.csv",
):
    with evidence_open(filename) as stream:
        body_md_rows.extend(csv.DictReader(stream))
if [(row["小节"], row["题号"]) for row in body_md_rows] != body_md_titles:
    errors.append("body Markdown crosswalk differs from the TeX inventory")
if any(not 1 <= int(row["OCR起始行"]) <= int(row["OCR结束行"]) for row in body_md_rows):
    errors.append("body Markdown crosswalk has an invalid line range")
report["reviewed_body_md_entries"] = len(body_md_rows)

for section, start, stop, filename in (
    ("1.3", 0, None, "scan-audit-ch01-03-body.csv"),
    ("1.4", 0, None, "scan-audit-ch01-04-body.csv"),
    ("1.5", 0, None, "scan-audit-ch01-05-body.csv"),
    ("1.6", 0, None, "scan-audit-ch01-06-body.csv"),
    ("1.7", 0, None, "scan-audit-ch01-07-body.csv"),
    ("1.8", 0, None, "scan-audit-ch01-08-body.csv"),
    ("2.1", 0, None, "scan-audit-ch02-01-body.csv"),
    ("2.2", 0, None, "scan-audit-ch02-02-body.csv"),
    ("2.3", 0, None, "scan-audit-ch02-03-body.csv"),
    ("2.4", 0, None, "scan-audit-ch02-04-body.csv"),
    ("3.1", 0, None, "scan-audit-ch03-01-body.csv"),
    ("3.2", 0, None, "scan-audit-ch03-02-body.csv"),
    ("3.3", 0, None, "scan-audit-ch03-03-body.csv"),
    ("3.4", 0, None, "scan-audit-ch03-04-body.csv"),
    ("3.5", 0, None, "scan-audit-ch03-05-body.csv"),
    ("4.1", 0, None, "scan-audit-ch04-01-body.csv"),
    ("4.2", 0, None, "scan-audit-ch04-02-body.csv"),
    ("4.3", 0, None, "scan-audit-ch04-03-body.csv"),
    ("4.4", 0, None, "scan-audit-ch04-04-body.csv"),
    ("4.5", 0, 27, "scan-audit-ch04-05-body-01-24.csv"),
    ("4.5", 27, None, "scan-audit-ch04-05-body-25-48.csv"),
    ("5.1", 0, 37, "scan-audit-ch05-01-body-01-26.csv"),
    ("5.1", 37, None, "scan-audit-ch05-01-body-27-57.csv"),
    ("5.2", 0, 15, "scan-audit-ch05-02-body-01-14.csv"),
    ("5.2", 15, 42, "scan-audit-ch05-02-body-15-36.csv"),
    ("5.2", 42, None, "scan-audit-ch05-02-body-37-58.csv"),
    ("5.3", 0, 16, "scan-audit-ch05-03-body-01-16.csv"),
    ("5.3", 16, 32, "scan-audit-ch05-03-body-17-29.csv"),
    ("5.3", 32, None, "scan-audit-ch05-03-body-30-46.csv"),
    ("5.4", reviewed_prefix_lengths["5.4"], None, "scan-audit-ch05-04-body-17-32.csv"),
):
    with evidence_open(filename) as stream:
        body_scan_rows = list(csv.DictReader(stream))
    contents = next(
        body for number, body in zip(chapter_sections[1::2], chapter_sections[2::2])
        if number == section
    )
    markers = re.findall(
        r"\\begin\{peiproblem\}\{(正文[^}\n]+)\}\n\\peisourcepage\{(\d+)\}\{(\d+)\}",
        contents,
    )
    crosswalk = [
        (row["题号"], row["原书题头页"], row["整本PDF题头页"]) for row in body_scan_rows
    ]
    original_example_count = {"1.3": 24, "1.4": 6, "1.5": 23, "1.6": 9, "1.7": 4, "1.8": 6, "2.1": 24, "2.2": 12, "2.4": 8, "3.1": 21, "3.2": 34}.get(section)
    if original_example_count is not None:
        example_pattern = r"^正文(?:例题[^（]*|补证)（例 " + re.escape(section) + r"\.(\d+)，"
        example_numbers = [
            int(number) for title, _, _ in markers for number in re.findall(example_pattern, title)
        ]
        if example_numbers != list(range(1, original_example_count + 1)):
            errors.append(f"section {section} must cover original examples 1–{original_example_count} in order")
    if crosswalk != markers[start:stop]:
        errors.append(f"section {section} body scan crosswalk differs from the TeX inventory")
    if any(
        int(row["整本PDF题头页"]) != pdf_page(row["原书题头页"])
        or int(row.get("原书结束页", row["原书题头页"])) < int(row["原书题头页"])
        for row in body_scan_rows
    ):
        errors.append(f"section {section} body scan crosswalk has an invalid page range")
    report["reviewed_body_scan_entries"] += len(body_scan_rows)

report.update({"reviewed_scan_entries": reviewed_scan_entries, "totals": dict(totals), "sections": len(seen_sections), "errors": errors,
               "status": "passed" if not errors else "failed"})
output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
if len(sys.argv) > 1:
    Path(sys.argv[1]).write_text(output, encoding="utf-8")
print(output, end="")
raise SystemExit(bool(errors))

