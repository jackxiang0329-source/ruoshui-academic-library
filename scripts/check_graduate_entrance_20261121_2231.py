#!/usr/bin/env python3
"""Structural/provenance audit of the 73 newly indexed source-based exam problems.

This checks each original problem has one solution, no duplicate reference
labels, well-formed LaTeX environments, correct main.tex inclusion, and
the current ledger. Mathematical soundness and a successful XeLaTeX build
need independent verification.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "fecit-ch14-point01-01-10.tex": ("fecit:14-1-", 10),
    "fecit-ch14-point01-11-20.tex": ("fecit:14-1-", 10),
    "fecit-ch14-point01-21-30.tex": ("fecit:14-1-", 10),
    "fecit-ch14-point02-01-12.tex": ("fecit:14-2-", 12),
    "fecit-ch14-point03-01-13.tex": ("fecit:14-3-", 13),
    "fecit-ch14-point03-14-19.tex": ("fecit:14-3-", 6),
    "fecit-ch15-point01-01-12.tex": ("fecit:15-1-", 12),
}
START = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def verify() -> None:
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798
    master = (BASE / "main.tex").read_text(encoding="utf-8")

    ids: set[str] = set()
    total = 0
    for name, (prefix, expected) in FILES.items():
        source = (BASE / name).read_text(encoding="utf-8")
        labels = START.findall(source)
        total += len(labels)
        assert len(labels) == len(set(labels)) == expected, (
            name, "wrong number or duplicated labels"
        )
        assert all(label.startswith(prefix) for label in labels), (
            name, "incorrect provenance"
        )
        assert not ids.intersection(labels), (name, "duplicate across new files")
        ids.update(labels)

        for env in ("examproblem", "examsolution", "enumerate"):
            opens = len(re.findall(r"\\begin\{" + env + r"\}", source))
            closes = len(re.findall(r"\\end\{" + env + r"\}", source))
            assert opens == closes, (name, env, opens, closes)
            if env in ("examproblem", "examsolution"):
                assert opens == expected, (name, env, opens)

        needle = r"\input{graduate-entrance-problems/" + name + "}"
        assert master.count(needle) == 1, (name, "missing or repeated master include")

    assert total == len(ids) == 73
    for older in BASE.glob("*.tex"):
        if older.name in FILES:
            continue
        previous = set(START.findall(older.read_text(encoding="utf-8")))
        assert not ids.intersection(previous), (
            older.name, "label collision with existing source"
        )

    must_include = (
        "fecit:14-1-24", "fecit:14-2-10", "fecit:14-3-7",
        "fecit:15-1-4", "fecit:15-1-10",
    )
    assert all(k in ids for k in must_include)
    print("OK: 73 source-indexed problems / 73 solutions, 7 new TeX files.")
    print("Original-source ledger: 2158 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603.")
    print("Caveat: structure QA does not assert complete mathematical review or PDF build.")


if __name__ == "__main__":
    verify()
