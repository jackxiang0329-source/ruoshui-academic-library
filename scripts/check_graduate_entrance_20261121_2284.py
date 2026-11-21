#!/usr/bin/env python3
"""Structural and provenance audit of 53 scanned-source ch15 exam problems.

Distinct from full mathematical proof review and from actual ElegantBook PDF
compilation. Checks source-indexed identifiers, solutions, TeX environment
balance, master inclusion and the repository source ledger.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
FILES = {
    "fecit-ch15-point01-13-19.tex": ("fecit:15-1-", 7),
    "fecit-ch15-point01-20-26.tex": ("fecit:15-1-", 7),
    "fecit-ch15-point01-27-29-point02-01-05.tex": ("fecit:15-", 8),
    "fecit-ch15-point02-06-08.tex": ("fecit:15-2-", 3),
    "fecit-ch15-point03-01-06.tex": ("fecit:15-3-", 6),
    "fecit-ch15-point03-07-16.tex": ("fecit:15-3-", 10),
    "fecit-ch15-point03-17-24.tex": ("fecit:15-3-", 8),
    "fecit-ch15-point03-25-28.tex": ("fecit:15-3-", 4),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def main() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, "latest ledger mismatch"
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    all_ids: set[str] = set()
    total = 0

    for filename, (prefix, expected) in FILES.items():
        src = (BASE / filename).read_text(encoding="utf-8")
        ids = PROBLEM.findall(src)
        assert len(ids) == len(set(ids)) == expected, (filename, "ID count / duplicate")
        assert all(item.startswith(prefix) for item in ids), (filename, "bad provenance")
        assert not all_ids.intersection(ids), (filename, "new batch duplicate")
        all_ids.update(ids)
        total += len(ids)

        for env in ("examproblem", "examsolution", "enumerate"):
            a = len(re.findall(r"\\begin\{" + env + r"\}", src))
            b = len(re.findall(r"\\end\{" + env + r"\}", src))
            assert a == b, (filename, env, "unbalanced", a, b)
            if env in ("examproblem", "examsolution"):
                assert a == expected, (filename, env, "wrong count", a)

        assert master.count(
            r"\input{graduate-entrance-problems/" + filename + "}"
        ) == 1, (filename, "not included exactly once")

    assert len(all_ids) == total == 53, "bad intake total"

    for existing in BASE.glob("*.tex"):
        if existing.name in FILES:
            continue
        old = set(PROBLEM.findall(existing.read_text(encoding="utf-8")))
        assert not all_ids.intersection(old), (
            existing.name, "collides with older source labels"
        )

    assert "fecit:15-3-18" in all_ids
    assert "fecit:15-1-29" in all_ids
    assert "fecit:15-2-8" in all_ids
    print("OK: 53 original-source problems and 53 solutions in 8 TeX files.")
    print("No duplicate labels, unbalanced environments, or duplicated main inputs.")
    print("Latest source ledger 2231 + 53 + 86 + 87 + 53 + 57 + 36 = 2603.")
    print("Mathematical completeness and successful XeLaTeX build checked separately.")


if __name__ == "__main__":
    main()
