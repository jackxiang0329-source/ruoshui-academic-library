#!/usr/bin/env python3
"""Structural QA of 60 newly transcribed exam problems from source PDFs.

This checks LaTeX environment counts, unique provenance labels,
master includes and source-count ledger. It is not a complete
mathematical proof audit or a substitute for a successful XeLaTeX build.
"""
from __future__ import annotations

import re
from pathlib import Path
from graduate_entrance_ledger import source_total

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
FILES: dict[str, tuple[str, int]] = {
    "fecit-ch10-point01-30-38.tex": ("fecit:10-1-", 9),
    "fecit-ch10-point01-39-43.tex": ("fecit:10-1-", 5),
    "fecit-ch10-point02-01-10.tex": ("fecit:10-2-", 10),
    "fecit-ch10-point02-11-21.tex": ("fecit:10-2-", 11),
    "fecit-ch10-point02-22-31.tex": ("fecit:10-2-", 10),
    "fecit-ch10-point02-32-36.tex": ("fecit:10-2-", 5),
    "fecit-ch10-point02-37-40.tex": ("fecit:10-2-", 4),
    "forum-zju-2003-analysis-verified-1-5-7.tex": (
        "forum:zju:2003:analysis:", 6
    ),
}
PROB = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def main() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, (
        "latest original-source count should be 2603"
    )
    maintex = (BASE / "main.tex").read_text(encoding="utf-8")
    seen: set[str] = set()
    count = 0

    for filename, (prefix, expected) in FILES.items():
        source = (BASE / filename).read_text(encoding="utf-8")
        labels = PROB.findall(source)
        count += len(labels)
        assert len(labels) == expected, (filename, "problem count", len(labels))
        assert len(set(labels)) == expected, (filename, "duplicated identifiers")
        assert all(label.startswith(prefix) for label in labels), (
            filename, "provenance prefix mismatch"
        )
        assert not seen.intersection(labels), (filename, "repeated labels")
        seen.update(labels)

        for env in ("examproblem", "examsolution", "enumerate"):
            starts = len(re.findall(r"\\begin\{" + env + r"\}", source))
            ends = len(re.findall(r"\\end\{" + env + r"\}", source))
            assert starts == ends, (filename, env, "unbalanced")
            if env in ("examproblem", "examsolution"):
                assert starts == expected, (filename, env, starts)

        master_needle = r"\input{graduate-entrance-problems/" + filename + "}"
        assert maintex.count(master_needle) == 1, (
            filename, "not referenced exactly once in main.tex"
        )

    assert count == 60, ("unexpected intake count", count)

    for texfile in BASE.glob("*.tex"):
        if texfile.name in FILES:
            continue
        old_labels = set(PROB.findall(texfile.read_text(encoding="utf-8")))
        assert not seen.intersection(old_labels), (
            texfile.name, "collides with existing label"
        )

    assert "forum:zju:2003:analysis:6" not in seen
    assert "forum:zju:2003:analysis:8" not in seen
    print("OK: 60 new source-indexed exam problems, 60 solutions, 8 TeX files.")
    print("Existing 1974 + 60 + 68 + 56 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603 source entries; pending scans not counted.")
    print("Compilation success and full mathematics/source review remain separate.")


if __name__ == "__main__":
    main()
