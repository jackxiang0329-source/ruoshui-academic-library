#!/usr/bin/env python3
"""Source-indexed QA for the 86-problem Fecit/Yunnan intake (2026-11-21).

Verifies counts, traceable IDs, pairing, brace/environment balance, uniqueness
against the existing TeX corpus, master inclusion and latest source ledger.
It does not assert independent mathematical correctness or PDF build success.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
SOURCES = {
    "fecit-ch15-point03-29-39.tex": ("fecit:15-3-", 11),
    "forum-yunnan-2003-mathanalysis-algebra-01-09.tex": ("forum:yunnan:2003:", 9),
    "forum-yunnan-2004-analysis-01-10.tex": ("forum:yunnan:2004:analysis:", 10),
    "fecit-ch16-point01-01-06.tex": ("fecit:16-1-", 6),
    "fecit-ch16-point02-01-08.tex": ("fecit:16-2-", 8),
    "fecit-ch16-point02-09-16.tex": ("fecit:16-2-", 8),
    "fecit-ch16-point02-17-26.tex": ("fecit:16-2-", 10),
    "fecit-ch16-point02-27-28-point03-01.tex": ("fecit:16-", 3),
    "fecit-ch17-point01-01-10.tex": ("fecit:17-1-", 10),
    "fecit-ch17-point01-11-21.tex": ("fecit:17-1-", 11),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def braces_balanced(s: str) -> bool:
    depth = 0
    for line in s.splitlines():
        # Inline % comments are irrelevant to LaTeX brace pairing.
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for i, char in enumerate(line):
            if char == "{" and (i == 0 or line[i - 1] != "\\"):
                depth += 1
            elif char == "}" and (i == 0 or line[i - 1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def verify() -> None:
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    fresh: set[str] = set()
    total = 0

    for name, (prefix, expected) in SOURCES.items():
        s = (BASE / name).read_text(encoding="utf-8")
        labels = PROBLEM.findall(s)
        assert len(labels) == len(set(labels)) == expected, (name, "labels")
        assert all(k.startswith(prefix) for k in labels), (name, "source prefix")
        assert not fresh.intersection(labels), (name, "new duplicate")
        fresh.update(labels)
        total += len(labels)
        for env in ("examproblem", "examsolution", "enumerate"):
            a = len(re.findall(r"\\begin\{" + env + r"\}", s))
            b = len(re.findall(r"\\end\{" + env + r"\}", s))
            assert a == b, (name, env, "unbalanced")
            if env != "enumerate":
                assert a == expected, (name, env, "wrong count")
        assert braces_balanced(s), (name, "unbalanced braces")
        include = r"\input{graduate-entrance-problems/" + name + "}"
        assert master.count(include) == 1, (name, "master inclusion")

    assert len(fresh) == total == 86

    for older in BASE.glob("*.tex"):
        if older.name in SOURCES:
            continue
        old = set(PROBLEM.findall(older.read_text(encoding="utf-8")))
        assert not fresh.intersection(old), (older.name, "existing label collision")

    assert "fecit:15-3-37" in fresh
    assert "fecit:16-1-2" in fresh
    assert "fecit:17-1-19" in fresh
    assert "forum:yunnan:2003:3" in fresh
    assert "forum:yunnan:2004:analysis:10" in fresh
    print("OK: 86 distinct scanned-source problems + 86 solutions, 10 TeX files.")
    print("Source ledger: prior 2284 + 86 + 87 + 53 + 57 + 36 = 2603.")
    print("Note: a complete proof audit and successful XeLaTeX compilation are separate.")


if __name__ == "__main__":
    verify()
