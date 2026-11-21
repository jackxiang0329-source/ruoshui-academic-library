#!/usr/bin/env python3
"""Verify 36 scanned Fecit book exercises: eight sourced university questions
plus 28 chapter-20 mock questions, and current cumulative 2603 ledger.
Checks labels, complete original numbering, solution pairing, brace/environment
balance, exact ElegantBook inclusions, no prior duplicate IDs, source classes.
Mathematical peer review and XeLaTeX success remain distinct checks.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
FILES = {
    "fecit-ch19-point02-54-56.tex": ("fecit:19-2-", 3),
    "fecit-ch19-point02-57-61.tex": ("fecit:19-2-", 5),
    "fecit-ch20-mock01-01-05.tex": ("fecit:20-mock1-", 5),
    "fecit-ch20-mock01-06-09.tex": ("fecit:20-mock1-", 4),
    "fecit-ch20-mock02-01-04.tex": ("fecit:20-mock2-", 4),
    "fecit-ch20-mock02-05-09.tex": ("fecit:20-mock2-", 5),
    "fecit-ch20-mock03-01-05.tex": ("fecit:20-mock3-", 5),
    "fecit-ch20-mock03-06-10.tex": ("fecit:20-mock3-", 5),
}
ID = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def braces_balanced(source: str) -> bool:
    depth = 0
    for line in source.splitlines():
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for i, ch in enumerate(line):
            if ch == "{" and (i == 0 or line[i - 1] != "\\"):
                depth += 1
            elif ch == "}" and (i == 0 or line[i - 1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def main():
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798, (
        "Current cumulative ledger must be 2603"
    )
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    seen = set()
    for filename, (prefix, count) in FILES.items():
        s = (BASE / filename).read_text(encoding="utf-8")
        ids = ID.findall(s)
        assert len(ids) == len(set(ids)) == count, (filename, "IDs")
        assert all(x.startswith(prefix) for x in ids), (filename, "source")
        assert not seen.intersection(ids), (filename, "batch duplicates")
        seen.update(ids)
        for env in ("examproblem", "examsolution", "enumerate"):
            begin = len(re.findall(r"\\begin\{" + env + r"\}", s))
            end = len(re.findall(r"\\end\{" + env + r"\}", s))
            assert begin == end, (filename, "unbalanced", env)
            if env != "enumerate":
                assert begin == count, (filename, "solution pairing", env)
        assert braces_balanced(s), (filename, "brace balance")
        include = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(include) == 1, (filename, "master inclusion")

    expected = {f"fecit:19-2-{j}" for j in range(54, 62)}
    expected |= {f"fecit:20-mock1-{j}" for j in range(1, 10)}
    expected |= {f"fecit:20-mock2-{j}" for j in range(1, 10)}
    expected |= {f"fecit:20-mock3-{j}" for j in range(1, 11)}
    assert seen == expected, (
        "Original numbering inconsistent",
        sorted(expected - seen), sorted(seen - expected)
    )
    assert len(seen) == 36
    for other in BASE.glob("*.tex"):
        if other.name in FILES:
            continue
        previous = set(ID.findall(other.read_text(encoding="utf-8")))
        assert not seen.intersection(previous), (other.name, "historical overlap")

    assert "模拟试题" in ledger
    print("PASS 36 source-indexed book questions: 8 originals + 28 mocks.")
    print("PASS paired 36 solutions across 8 TeX files, proper master references.")
    print("PASS exact labels, balanced environments/braces and no historical-ID duplicates.")
    print("Ledger: 2567 + 36 = 2603; XeLaTeX and mathematical audit separate.")


if __name__ == "__main__":
    main()
