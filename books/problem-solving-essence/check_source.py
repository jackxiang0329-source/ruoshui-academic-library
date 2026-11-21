"""Verify numbered coverage, paired solutions, and the reviewed scan crosswalks."""
from pathlib import Path
import csv
import re
import io
import json
import hashlib

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "qa" / "evidence"
# All original CSV/JSON source maps are preserved verbatim in one SHA-indexed file.
# This is an in-memory reader; no temporary files or data edits are required.
_EVIDENCE = json.loads((EVIDENCE / "BUNDLE.json").read_text(encoding="utf-8"))["files"]
assert len(_EVIDENCE) == 57, "expected 57 consolidated source-evidence artifacts"


def evidence_open(name):
    item = _EVIDENCE[name]
    payload = item["text"].encode("utf-8")
    sha = hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    ).hexdigest()
    assert len(payload) == item["bytes"] and sha == item["sha"], (
        name, "source-evidence blob has changed during consolidation"
    )
    return io.StringIO(item["text"], newline="")


# Full bundle integrity, including source reports not used by current QA checks.
for _source_name in _EVIDENCE:
    evidence_open(_source_name).close()

PROBLEM_EVENTS = re.compile(
    r"^\\begin\{essence(?:scan)?problem\}\{([^}]+)\}|^\\begin\{(lecturesolution)\}",
    re.MULTILINE,
)
SCAN_LOCATORS = re.compile(r"\\begin\{essencescanproblem\}\{(\d+)\}\{(\d+)\}\{(\d+)\}")


def check_section(path):
    text = path.read_text(encoding="utf-8")
    events = PROBLEM_EVENTS.findall(text)
    assert len(events) % 2 == 0, f"Unpaired problem or solution in {path.name}"
    numbers = []
    for problem, solution in zip(events[::2], events[1::2]):
        number, problem_kind = problem
        assert number and not problem_kind and solution == ("", "lecturesolution"), (
            f"Expected each problem to have exactly one solution in {path.name}: "
            f"{problem!r} followed by {solution!r}"
        )
        numbers.append(number)

    stack = []
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
        kind, environment = match.groups()
        if kind == "begin":
            stack.append(environment)
        else:
            assert stack and stack.pop() == environment, (
                f"Environment mismatch in {path.name} at character {match.start()}"
            )
    assert not stack, f"Unclosed environments in {path.name}: {stack}"
    assert "\ufffd" not in text, f"Encoding replacement character in {path.name}"
    return text, numbers


def check_scan(counted, first, last, filename):
    locators = [row for row in counted if first <= row[0] <= last]
    assert [number for number, _, _ in locators] == list(range(first, last + 1))
    assert all(pdf_page == printed + 7 for _, printed, pdf_page in locators)
    printed_pages = [printed for _, printed, _ in locators]
    assert printed_pages == sorted(printed_pages)
    with evidence_open(filename) as file:
        rows = csv.DictReader(file)
        crosswalk = [
            (int(row["题号"]), int(row["原书题头页"]), int(row["整本PDF题头页"]))
            for row in rows
        ]
    assert crosswalk == locators, f"Scan crosswalk differs from TeX: {filename}"


body = []
scan = []
for chapter in range(1, 11):
    text, numbers = check_section(ROOT / f"ch{chapter:02}.tex")
    body.extend(map(int, numbers))
    scan.extend(tuple(map(int, row)) for row in SCAN_LOCATORS.findall(text))
assert body == list(range(1, 1056)), "Numbered body coverage or order changed"

appendix_text, appendix = check_section(ROOT / "appendix.tex")
assert appendix == [
    f"模拟{exam}第 {number} 题"
    for exam, total in (("一", 12), ("二", 13))
    for number in range(1, total + 1)
], "Appendix problem coverage or order changed"

appendix_locators = re.findall(
    r"\\begin\{essencescanproblem\}\{(模拟[^}]+)\}\{(\d+)\}\{(\d+)\}", appendix_text
)
assert [label for label, _, _ in appendix_locators] == appendix
assert all(int(pdf) == int(printed) + 7 for _, printed, pdf in appendix_locators)
appendix_solution_pages = []
for filename in (
    "scan-audit-appendix.csv",
    "scan-audit-appendix-second.csv",
    "scan-audit-appendix-third.csv",
):
    with evidence_open(filename) as stream:
        appendix_rows = list(csv.DictReader(stream))
    crosswalk = [(row["题号"], row["原书题头页"], row["整本PDF题头页"]) for row in appendix_rows]
    assert crosswalk == appendix_locators, f"Appendix scan crosswalk differs from TeX: {filename}"
    pages = [(int(row["原书解答起页"]), int(row["原书解答止页"])) for row in appendix_rows]
    assert all(536 <= start <= stop <= 541 for start, stop in pages)
    appendix_solution_pages.append(pages)
assert all(pages == appendix_solution_pages[0] for pages in appendix_solution_pages[1:]), "Appendix solution pages differ between audits"

check_scan(scan, 1, 30, "scan-audit-ch01-second-01-30.csv")
check_scan(scan, 31, 60, "scan-audit-ch01-ch02-second-31-60.csv")
check_scan(scan, 61, 90, "scan-audit-ch02-second-61-90.csv")
check_scan(scan, 91, 110, "scan-audit-ch02-second-91-110.csv")
check_scan(scan, 111, 122, "scan-audit-ch02-second-111-122.csv")
check_scan(scan, 123, 133, "scan-audit-ch02-second-123-133.csv")
check_scan(scan, 134, 144, "scan-audit-ch02-second-134-144.csv")
check_scan(scan, 145, 159, "scan-audit-ch02-second-145-159.csv")
check_scan(scan, 160, 173, "scan-audit-ch02-second-160-173.csv")
check_scan(scan, 174, 189, "scan-audit-ch02-second-174-189.csv")
check_scan(scan, 190, 200, "scan-audit-ch02-second-190-200.csv")
check_scan(scan, 201, 210, "scan-audit-ch02-second-201-210.csv")
check_scan(scan, 211, 223, "scan-audit-ch03-second-211-223.csv")
check_scan(scan, 224, 254, "scan-audit-ch03-second-224-254.csv")
check_scan(scan, 255, 278, "scan-audit-ch03-second-255-278.csv")
check_scan(scan, 279, 299, "scan-audit-ch03-second-279-299.csv")
check_scan(scan, 1, 210, "scan-audit-ch01-ch02-third-1-210.csv")
check_scan(scan, 211, 299, "scan-audit-ch03-third-211-299.csv")
check_scan(scan, 211, 299, "scan-audit-ch03.csv")
check_scan(scan, 300, 331, "scan-audit-ch04-second-300-331.csv")
check_scan(scan, 332, 368, "scan-audit-ch04-second-332-368.csv")
check_scan(scan, 369, 419, "scan-audit-ch04-second-369-419.csv")
check_scan(scan, 420, 484, "scan-audit-ch04-second-420-484.csv")
check_scan(scan, 300, 484, "scan-audit-ch04-third-300-484.csv")
check_scan(scan, 485, 577, "scan-audit-ch05-ch06-second-485-577.csv")
check_scan(scan, 578, 674, "scan-audit-ch06-ch07-second-578-674.csv")
check_scan(scan, 485, 648, "scan-audit-ch05-ch06-third-485-648.csv")
check_scan(scan, 675, 776, "scan-audit-ch07-second-675-776.csv")
check_scan(scan, 777, 893, "scan-audit-ch08-second-777-893.csv")
check_scan(scan, 649, 798, "scan-audit-ch07-ch08-third-649-798.csv")
check_scan(scan, 799, 998, "scan-audit-ch08-ch10-third-799-998.csv")
check_scan(scan, 999, 1055, "scan-audit-ch10-third-999-1055.csv")
check_scan(scan, 894, 1055, "scan-audit-ch09-ch10-second-894-1055.csv")
check_scan(scan, 300, 419, "scan-audit-ch04-300-419.csv")
check_scan(scan, 420, 508, "scan-audit-ch04-ch05-420-508.csv")
check_scan(scan, 509, 577, "scan-audit-ch06-509-577.csv")
check_scan(scan, 578, 648, "scan-audit-ch06-578-648.csv")
check_scan(scan, 649, 776, "scan-audit-ch07-649-776.csv")
check_scan(scan, 777, 798, "scan-audit-ch08-777-798.csv")
check_scan(scan, 799, 815, "scan-audit-ch08-799-815.csv")
check_scan(scan, 816, 835, "scan-audit-ch08-816-835.csv")
check_scan(scan, 836, 860, "scan-audit-ch08-836-860.csv")
check_scan(scan, 861, 880, "scan-audit-ch08-861-880.csv")
check_scan(scan, 881, 893, "scan-audit-ch08-881-893.csv")
check_scan(scan, 894, 913, "scan-audit-ch09-894-913.csv")
check_scan(scan, 914, 933, "scan-audit-ch09-914-933.csv")
check_scan(scan, 934, 966, "scan-audit-ch09-934-966.csv")
check_scan(scan, 967, 986, "scan-audit-ch09-ch10-967-986.csv")
check_scan(scan, 987, 1006, "scan-audit-ch10-987-1006.csv")
check_scan(scan, 1007, 1055, "scan-audit-ch10-1007-1055.csv")
assert [number for number, _, _ in scan] == list(range(1, 1056))
print("PASS: 1055 numbered problems and 25 appendix problems, each paired with a solution.")
print("PASS: 1080 third-pass entries (problems 1–1055 and 25 appendix problems).")
print("PASS: 1080 second-pass entries (problems 1–1055 and 25 appendix problems).")
print("PASS: 845 scan crosswalk entries (problems 211–1055) and 25 appendix crosswalk entries.")

