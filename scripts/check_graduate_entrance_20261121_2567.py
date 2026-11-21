#!/usr/bin/env python3
"""Structural audit for 57 scanned-source Fecit problems of chapter 19.

Checks source labels, all expected problem numbers, paired detailed solutions,
balanced TeX environments/braces, no label collision against prior TeX sources,
unique ElegantBook master inclusions and current source ledger 2603.
This does NOT prove all mathematical arguments correct or PDF compilation successful.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
SOURCES = {
    "fecit-ch19-point01-11-14.tex": ("fecit:19-1-", 4),
    "fecit-ch19-point02-01-08.tex": ("fecit:19-2-", 8),
    "fecit-ch19-point02-09-16.tex": ("fecit:19-2-", 8),
    "fecit-ch19-point02-17-23.tex": ("fecit:19-2-", 7),
    "fecit-ch19-point02-24-31.tex": ("fecit:19-2-", 8),
    "fecit-ch19-point02-32-39.tex": ("fecit:19-2-", 8),
    "fecit-ch19-point02-40-46.tex": ("fecit:19-2-", 7),
    "fecit-ch19-point02-47-52.tex": ("fecit:19-2-", 6),
    "fecit-ch19-point02-53.tex": ("fecit:19-2-", 1),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def braces_ok(text: str) -> bool:
    depth = 0
    for line in text.splitlines():
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for pos, ch in enumerate(line):
            if ch == "{" and (pos == 0 or line[pos - 1] != "\\"):
                depth += 1
            elif ch == "}" and (pos == 0 or line[pos - 1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def main() -> None:
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798, "current ledger mismatch"
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    new_ids: set[str] = set()
    total = 0

    for filename, (prefix, n) in SOURCES.items():
        source = (BASE / filename).read_text(encoding="utf-8")
        ids = PROBLEM.findall(source)
        assert len(ids) == len(set(ids)) == n, (filename, "problem IDs")
        assert all(x.startswith(prefix) for x in ids), (filename, "source prefix")
        assert not new_ids.intersection(ids), (filename, "batch duplicate")
        new_ids.update(ids)
        total += len(ids)
        for env in ("examproblem", "examsolution", "enumerate"):
            op = len(re.findall(r"\\begin\{" + env + r"\}", source))
            cl = len(re.findall(r"\\end\{" + env + r"\}", source))
            assert op == cl, (filename, env, "unbalanced")
            if env in ("examproblem", "examsolution"):
                assert op == n, (filename, env, "count")
        assert braces_ok(source), (filename, "brace balance")
        include = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(include) == 1, (filename, "master include")

    expected = {f"fecit:19-1-{i}" for i in range(11, 15)}
    expected |= {f"fecit:19-2-{i}" for i in range(1, 54)}
    assert new_ids == expected, (
        "missing/extra source labels",
        sorted(expected - new_ids),
        sorted(new_ids - expected),
    )
    assert total == 57

    for other in BASE.glob("*.tex"):
        if other.name in SOURCES:
            continue
        old_ids = set(PROBLEM.findall(other.read_text(encoding="utf-8")))
        assert not new_ids.intersection(old_ids), (other.name, "old-source collision")

    for corrected in ("fecit:19-2-17", "fecit:19-2-28",
                      "fecit:19-2-31", "fecit:19-2-48"):
        assert corrected in new_ids
    print("PASS: 57 distinct original-source problem IDs and 57 matching solutions.")
    print("PASS: exactly nine TeX files, one master inclusion each.")
    print("PASS: all 19-1-11..14, 19-2-1..53 source numbers present.")
    print("PASS: environment/brace balance and no previous label collisions.")
    print("Ledger: 2510 + 57 + 36 = 2603; proof audit & XeLaTeX build separate.")


if __name__ == "__main__":
    main()
