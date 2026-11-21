#!/usr/bin/env python3
"""Static QA for linear algebra 1–1000 proof reconstruction.

This does NOT certify mathematical correctness, compile TeX, or inspect PDF pages.
Run from any directory: python3 tools/check_independent_proofs.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROOFS = [
    ROOT / "guide/independent-proofs-511-515.tex",
    ROOT / "guide/independent-proofs-516-520.tex",
    ROOT / "guide/independent-proofs-521-525.tex",
    ROOT / "guide/independent-proofs-526-530.tex",
    ROOT / "guide/independent-proofs-531-535.tex",
    ROOT / "guide/independent-proofs-536-540.tex",
    ROOT / "guide/independent-proofs-553-564.tex",
    ROOT / "guide/independent-proofs-603-614.tex",
    ROOT / "guide/independent-proofs-653-664.tex",
    ROOT / "guide/independent-proofs-703-714.tex",
    ROOT / "guide/independent-proofs-753-764.tex",
    ROOT / "guide/independent-proofs-803-807.tex",
    ROOT / "guide/independent-proofs-808-814.tex",
    ROOT / "guide/independent-proofs-cross-chapters-a.tex",
    ROOT / "guide/independent-proofs-cross-chapters-b.tex",
    ROOT / "guide/independent-proofs-cross-chapters-c.tex",
    ROOT / "guide/independent-proofs-cross-chapters-d.tex",
    ROOT / "guide/independent-proofs-cross-chapters-e.tex",
    ROOT / "guide/independent-proofs-cross-chapters-f.tex",
]
START = re.compile(r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}")
COMPLETE = re.compile(
    r"\\begin\{(bookexercise|supplementexercise)\}\{(\d+)\}"
    r"(?P<body>.*?)\\end\{\1\}", re.S
)
HEADING = re.compile(r"\\section\*\{第\s*(\d+)\s*题")
RECONSTRUCTED = set(range(511, 541)) | set(range(553, 561)) | {563, 564} | set(range(603, 611)) | {613, 614} | set(range(653, 661)) | {663, 664} | set(range(703, 711)) | {713, 714} | set(range(753, 761)) | {763, 764} | set(range(803, 808)) | set(range(808, 811)) | {813, 814}
for chapter in range(12, 21):
    first = (chapter - 1) * 50
    RECONSTRUCTED.update((first + 11, first + 12, first + 21, first + 22, first + 31, first + 32))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    questions: dict[int, str] = {}
    kinds: dict[int, str] = {}
    for chapter in range(1, 21):
        path = ROOT / f"chapters/{chapter:02d}.tex"
        src = path.read_text(encoding="utf-8")
        matches = list(COMPLETE.finditer(src))
        require(len(matches) == 50, f"{path}: {len(matches)} exercises, expected 50")
        actual = [int(m[2]) for m in matches]
        expected = list(range((chapter - 1) * 50 + 1, chapter * 50 + 1))
        require(actual == expected, f"{path}: numbering/order mismatch")
        for m in matches:
            number = int(m[2])
            questions[number] = m["body"]
            kinds[number] = m[1]
        require(len(START.findall(src)) == len(matches),
                f"{path}: unclosed or malformed exercise environment")
    require(set(questions) == set(range(1, 1001)), "missing or duplicated IDs")
    proof_ids: list[int] = []
    hints = (ROOT / "hints.tex").read_text(encoding="utf-8")
    for path in PROOFS:
        content = path.read_text(encoding="utf-8")
        ids = [int(x) for x in HEADING.findall(content)]
        proof_ids.extend(ids)
        include = "\\input{" + path.relative_to(ROOT).with_suffix("").as_posix() + "}"
        require(include in hints, f"hints.tex lacks {include}")
    require(len(proof_ids) == len(set(proof_ids)), "repeated proof headings")
    require(set(proof_ids) == RECONSTRUCTED,
            f"proof coverage mismatch: missing={sorted(RECONSTRUCTED - set(proof_ids))},"
            f" extra={sorted(set(proof_ids) - RECONSTRUCTED)}")
    with (ROOT / "docs/exercises.csv").open(encoding="utf-8-sig", newline="") as file:
        records = list(csv.DictReader(file))
    require(len(records) == 1000, "docs/exercises.csv does not have 1000 rows")
    indexed = {int(r["题号"]): r for r in records}
    require(set(indexed) == set(questions), "metadata IDs mismatch")
    for id_ in RECONSTRUCTED:
        r = indexed[id_]
        require(r["题族"] == "独立重构" and r["主要任务"] == "证明"
                and r["难度星级"] == "3",
                f"wrong independent-proof metadata: {id_}")
    with (ROOT / "docs/families.csv").open(encoding="utf-8-sig", newline="") as file:
        families = list(csv.DictReader(file))
    require(len(families) == 200, "expected 200 legacy proof families")
    family_numbers: list[int] = []
    for r in families:
        numbers = [int(s) for s in r["题号（按参数递增）"].split(",")]
        parameters = [s.strip() for s in r["基准参数 n"].split(",")]
        require(len(numbers) == len(parameters),
                f"Family {r['题族']}: {len(numbers)} exercise IDs but "
                f"{len(parameters)} parameter values")
        family_numbers.extend(numbers)
    require(len(family_numbers) == len(set(family_numbers)),
            "multiple family entries mention the same exercise")
    require(not (RECONSTRUCTED & set(family_numbers)),
            "independently rebuilt exercises still appear in legacy families")
    family_candidates = set()
    supplement_candidates = set()
    for chapter in range(20):
        family_candidates.update(range(chapter * 50 + 1, chapter * 50 + 41))
        supplement_candidates.update(range(chapter * 50 + 41, chapter * 50 + 51))
    require(set(family_numbers) == family_candidates - RECONSTRUCTED,
            "legacy family members are missing or outdated")
    require(len(family_numbers) == 656, "unexpected original-family count")
    require(all(kinds[i] == "supplementexercise" for i in supplement_candidates),
            "supplement environment changed")
    # This normalization is deliberately only a surface heuristic, not semantic QA.
    def text_norm(s: str) -> str:
        s = re.sub(r"\\(?:left|right|biggl|biggr|Bigl|Bigr)\b", "", s)
        s = re.sub(r"(?<![A-Za-z_])\d+(?:\.\d+)?", "#", s)
        s = re.sub(r"\s+", "", s)
        return s.translate(str.maketrans("", "", "。．，,；;（）()"))
    groups: dict[str, list[int]] = defaultdict(list)
    for id_, statement in questions.items():
        groups[text_norm(statement)].append(id_)
    repeated = [ids for ids in groups.values() if len(ids) > 1]
    require(all(len(ids) == 1 for key, ids in groups.items()
                if any(k in RECONSTRUCTED for k in ids)),
            "new independent proof shares a near-identical normalized statement")
    print(
        f"PASS: 1000 consecutive exercises, {len(RECONSTRUCTED)} independent "
        f"proofs, {len(family_numbers)} legacy-family tasks, 200 supplements; "
        f"{len(groups)} surface-normalized statements, "
        f"{sum(len(v)-1 for v in repeated)} possible redundant slots."
    )
    print("NOTE: This is a static structure check, not a proof correctness or PDF check.")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
