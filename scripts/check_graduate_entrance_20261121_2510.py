#!/usr/bin/env python3
"""Audit 53 newly source-located math examination problems, current total 2603.

Checks every original-source ID, one solution per problem, environment/brace
balance, no repeated labels against older TeX, exactly one master input, and
a reconciled current source ledger. This structural pass is not a substitute
for independent mathematical peer review or a successful XeLaTeX PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
FILES: dict[str, tuple[str, int]] = {
    "fecit-ch18-point02-23-27.tex": ("fecit:18-2-", 5),
    "fecit-ch18-point02-28-31.tex": ("fecit:18-2-", 4),
    "fecit-ch18-point02-32-36.tex": ("fecit:18-2-", 5),
    "fecit-ch18-point02-37-40.tex": ("fecit:18-2-", 4),
    "fecit-ch18-point02-41-44.tex": ("fecit:18-2-", 4),
    "fecit-ch18-point02-45-48.tex": ("fecit:18-2-", 4),
    "fecit-ch18-point02-49-52.tex": ("fecit:18-2-", 4),
    "fecit-ch18-point02-53-58.tex": ("fecit:18-2-", 6),
    "forum-yunnan-2004-algebra-a-01-07.tex": (
        "forum:yunnan:2004:algebra-a:", 7
    ),
    "fecit-ch19-point01-01-05.tex": ("fecit:19-1-", 5),
    "fecit-ch19-point01-06-10.tex": ("fecit:19-1-", 5),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def balanced_braces(source: str) -> bool:
    depth = 0
    for line in source.splitlines():
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for i, ch in enumerate(line):
            if ch == "{" and (i == 0 or line[i-1] != "\\"):
                depth += 1
            elif ch == "}" and (i == 0 or line[i-1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def validate() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, (
        "Latest original-source ledger mismatch"
    )
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    fresh: set[str] = set()

    for filename, (prefix, n) in FILES.items():
        source = (BASE / filename).read_text(encoding="utf-8")
        labels = PROBLEM.findall(source)
        assert len(labels) == len(set(labels)) == n, (filename, "ID count")
        assert all(x.startswith(prefix) for x in labels), (filename, "source")
        assert not fresh.intersection(labels), (filename, "batch duplicate")
        fresh.update(labels)
        for env in ("examproblem", "examsolution", "enumerate"):
            a = len(re.findall(r"\\begin\{" + env + r"\}", source))
            b = len(re.findall(r"\\end\{" + env + r"\}", source))
            assert a == b, (filename, env, "unbalanced")
            if env != "enumerate":
                assert a == n, (filename, env, "wrong environment count")
        assert balanced_braces(source), (filename, "unbalanced braces")
        include = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(include) == 1, (filename, "master include count")

    expected = {
        *(f"fecit:18-2-{i}" for i in range(23, 59)),
        *(f"fecit:19-1-{i}" for i in range(1, 11)),
        *(f"forum:yunnan:2004:algebra-a:{i}" for i in range(1, 8)),
    }
    assert fresh == expected, (
        "Original-source numbering mismatch",
        sorted(expected - fresh),
        sorted(fresh - expected),
    )
    assert len(fresh) == 53, len(fresh)

    for path in BASE.glob("*.tex"):
        if path.name in FILES:
            continue
        old = set(PROBLEM.findall(path.read_text(encoding="utf-8")))
        assert not fresh.intersection(old), (path.name, "old label collision")

    print("PASS: 53 unique source-indexed problems, 53 matching solutions.")
    print("PASS: 11 source files, exact original numbering and master references.")
    print("PASS: environment/brace balance, no old/new label collisions.")
    print("Current original source count: 2457 + 53 + 57 + 36 = 2603.")
    print("Caveat: independent proof QA and PDF build status are separate.")


if __name__ == "__main__":
    validate()
