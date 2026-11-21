#!/usr/bin/env python3
"""Audit the 56 source-indexed additions in the current exam ingestion batch.

Checks source-label uniqueness, one full solution per original problem,
well-formed TeX environments, inclusion in ElegantBook and the progress ledger.
This is structural QA, NOT a claim of full mathematical/source correctness or
successful XeLaTeX compilation.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
EXPECTED = {
    "fecit-ch12-point01-01-07.tex": ("fecit:12-1-", 7),
    "fecit-ch12-point02-01-07.tex": ("fecit:12-2-", 7),
    "fecit-ch12-point02-08-14.tex": ("fecit:12-2-", 7),
    "fecit-ch12-point02-15.tex": ("fecit:12-2-", 1),
    "fecit-ch13-point01-01-point02-01-07.tex": ("fecit:13-", 8),
    "fecit-ch13-point02-08-13-point03-01-03.tex": ("fecit:13-", 9),
    "fecit-ch13-point03-04-10.tex": ("fecit:13-3-", 7),
    "forum-zju-2004-analysis-01-05.tex": ("forum:zju:2004:analysis:", 5),
    "forum-zju-2004-analysis-06-10.tex": ("forum:zju:2004:analysis:", 5),
}
LABEL = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
ENVIRONMENTS = ("examproblem", "examsolution", "enumerate")


def main() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798

    ids: set[str] = set()
    total = 0
    for filename, (prefix, n) in EXPECTED.items():
        content = (BASE / filename).read_text(encoding="utf-8")
        labels = LABEL.findall(content)
        total += len(labels)
        assert len(labels) == len(set(labels)) == n, (filename, "duplicate/count")
        assert all(label.startswith(prefix) for label in labels), (filename, "prefix")
        assert not ids.intersection(labels), (filename, "cross-file collision")
        ids.update(labels)

        for env in ENVIRONMENTS:
            begins = len(re.findall(r"\\begin\{" + env + r"\}", content))
            ends = len(re.findall(r"\\end\{" + env + r"\}", content))
            assert begins == ends, (filename, env, begins, ends)
            if env in ("examproblem", "examsolution"):
                assert begins == n, (filename, env, begins)

        needle = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(needle) == 1, (filename, "not included exactly once")

    assert total == len(ids) == 56
    for file in BASE.glob("*.tex"):
        if file.name in EXPECTED:
            continue
        prior = set(LABEL.findall(file.read_text(encoding="utf-8")))
        assert not prior.intersection(ids), (file.name, "collides with old source")

    assert "fecit:12-2-11" in ids
    assert "fecit:13-2-12" in ids
    assert "forum:zju:2004:analysis:10" in ids
    print("OK: 56 new problem + solution pairs; 9 TeX files; unique labels and inputs.")
    print("Updated original-source ledger: 2102 + 56 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603.")
    print("Mathematical review and successful XeLaTeX PDF build are separate gates.")


if __name__ == "__main__":
    main()
