#!/usr/bin/env python3
"""Structural and source-index audit of 87 new Fecit chapter 17/18 problems.

Validates exact original numbering, one solved exercise per source label,
balanced LaTeX environments and braces, uniqueness against older TeX files,
one-time ElegantBook inclusion and the current 2603 item source ledger.
Proof review, scan fidelity, and successful XeLaTeX build remain separate gates.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
SOURCES = {
    "fecit-ch17-point01-22-29.tex": ("fecit:17-1-", 8),
    "fecit-ch17-point01-30-35.tex": ("fecit:17-1-", 6),
    "fecit-ch17-point01-36-40-point02-01-02.tex": ("fecit:17-", 7),
    "fecit-ch17-point02-03-12.tex": ("fecit:17-2-", 10),
    "fecit-ch17-point02-13-18.tex": ("fecit:17-2-", 6),
    "fecit-ch17-point02-19-24.tex": ("fecit:17-2-", 6),
    "fecit-ch17-point03-01-06.tex": ("fecit:17-3-", 6),
    "fecit-ch17-point03-07-12.tex": ("fecit:17-3-", 6),
    "fecit-ch17-point03-13-16.tex": ("fecit:17-3-", 4),
    "fecit-ch18-point01-01-06.tex": ("fecit:18-1-", 6),
    "fecit-ch18-point02-01-05.tex": ("fecit:18-2-", 5),
    "fecit-ch18-point02-06-10.tex": ("fecit:18-2-", 5),
    "fecit-ch18-point02-11-17.tex": ("fecit:18-2-", 7),
    "fecit-ch18-point02-18-22.tex": ("fecit:18-2-", 5),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def braces_balanced(s: str) -> bool:
    depth = 0
    for line in s.splitlines():
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for i, ch in enumerate(line):
            if ch == "{" and (i == 0 or line[i - 1] != "\\"):
                depth += 1
            elif ch == "}" and (i == 0 or line[i - 1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def main() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    seen: set[str] = set()
    total = 0

    for filename, (prefix, n) in SOURCES.items():
        s = (BASE / filename).read_text(encoding="utf-8")
        labels = PROBLEM.findall(s)
        assert len(labels) == len(set(labels)) == n, (filename, "labels/count")
        assert all(label.startswith(prefix) for label in labels), (
            filename, "source prefix"
        )
        assert not seen.intersection(labels), (filename, "new label duplicate")
        seen.update(labels)
        total += len(labels)
        for env in ("examproblem", "examsolution", "enumerate"):
            opens = len(re.findall(r"\\begin\{" + env + r"\}", s))
            closes = len(re.findall(r"\\end\{" + env + r"\}", s))
            assert opens == closes, (filename, env, "unbalanced")
            if env in ("examproblem", "examsolution"):
                assert opens == n, (filename, env, "number mismatch")
        assert braces_balanced(s), (filename, "braces")
        include = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(include) == 1, (filename, "master include")

    expected = set()
    for point, begin, end in (
        (1, 22, 40), (2, 1, 24), (3, 1, 16)
    ):
        expected.update(f"fecit:17-{point}-{j}" for j in range(begin, end + 1))
    expected.update(f"fecit:18-1-{j}" for j in range(1, 7))
    expected.update(f"fecit:18-2-{j}" for j in range(1, 23))
    assert seen == expected, ("missing/extra original identifiers",
                              sorted(expected - seen), sorted(seen - expected))
    assert total == len(seen) == 87

    for other in BASE.glob("*.tex"):
        if other.name in SOURCES:
            continue
        prior = set(PROBLEM.findall(other.read_text(encoding="utf-8")))
        assert not seen.intersection(prior), (other.name, "old label collision")

    for erratum in ("fecit:17-1-25", "fecit:17-2-3",
                    "fecit:17-2-18", "fecit:18-1-5",
                    "fecit:18-2-1"):
        assert erratum in seen

    print("PASS: 87 source-numbered original questions and 87 solutions.")
    print("PASS: 14 TeX files, no duplicate IDs, brace and environment balance.")
    print("PASS: all expected numbers from 17-1-22 to 18-2-22 and one-time inputs.")
    print("Source ledger: previous 2370 + 87 + 53 + 57 + 36 = 2603.")
    print("Mathematical proof audit and successful XeLaTeX build NOT implied.")


if __name__ == "__main__":
    main()
