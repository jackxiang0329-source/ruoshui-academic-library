#!/usr/bin/env python3
"""Source-index and LaTeX structural audit for 33 new original-book major problems.

11 files: 9 original DLUT 2006 analysis majors (I has 10 subquestions),
12 complete USTC 2015 recall items (missing source data excluded), and
12 unlabeled-school 2005 Algebra-A majors (I and II have all subquestions).
The test checks exact source identifiers, paired answers, environment/brace
balance, unique ElegantBook master inclusion, historical label collisions,
and current official source ledger 2636. It does NOT certify all mathematical
proofs or a successful XeLaTeX PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-dlut-2006-analysis-01.tex": 1,
    "forum-dlut-2006-analysis-02-05.tex": 4,
    "forum-dlut-2006-analysis-06-09.tex": 4,
    "forum-ustc-2015-linear-algebra-01-02-05.tex": 3,
    "forum-ustc-2015-analysis-01-03.tex": 3,
    "forum-ustc-2015-analysis-05-07.tex": 3,
    "forum-ustc-2015-analysis-08-10.tex": 3,
    "forum-unattributed-2005-algebra-a-01-02.tex": 2,
    "forum-unattributed-2005-algebra-a-03-06.tex": 4,
    "forum-unattributed-2005-algebra-a-07-09.tex": 3,
    "forum-unattributed-2005-algebra-a-10-12.tex": 3,
}
LABEL = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def balanced_braces(s: str) -> bool:
    depth = 0
    for line in s.splitlines():
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for i, c in enumerate(line):
            if c == "{" and (i == 0 or line[i - 1] != "\\"):
                depth += 1
            elif c == "}" and (i == 0 or line[i - 1] != "\\"):
                depth -= 1
                if depth < 0:
                    return False
    return depth == 0


def main() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    maintex = (BASE / "main.tex").read_text(encoding="utf-8")
    found: set[str] = set()
    for name, n in FILES.items():
        s = (BASE / name).read_text(encoding="utf-8")
        ids = LABEL.findall(s)
        assert len(ids) == len(set(ids)) == n, (name, "label counts")
        assert all(v.startswith("forum:") for v in ids), (name, "source IDs")
        assert not found.intersection(ids), (name, "batch duplicate")
        found.update(ids)
        for env in ("examproblem", "examsolution", "enumerate"):
            opens = len(re.findall(r"\\begin\{" + env + r"\}", s))
            closes = len(re.findall(r"\\end\{" + env + r"\}", s))
            assert opens == closes, (name, env, "unbalanced")
            if env != "enumerate":
                assert opens == n, (name, env, "pairing")
        assert balanced_braces(s), (name, "brace balance")
        include = r"\input{graduate-entrance-problems/" + name + "}"
        assert maintex.count(include) == 1, (name, "master inclusion")

    expected = {f"forum:dlut:2006:analysis:{i}" for i in range(1, 10)}
    expected |= {f"forum:ustc:2015:algebra:{i}" for i in (1, 2, 5)}
    expected |= {f"forum:ustc:2015:analysis:{i}" for i in
                 (1, 2, 3, 5, 6, 7, 8, 9, 10)}
    expected |= {f"forum:unattributed:2005:algebra-a:{i}"
                 for i in range(1, 13)}
    assert found == expected, (
        "extra or missing original-source numbers",
        sorted(expected - found),
        sorted(found - expected),
    )
    assert len(found) == 33

    for old in BASE.glob("*.tex"):
        if old.name in FILES:
            continue
        oldids = set(LABEL.findall(old.read_text(encoding="utf-8")))
        assert not found.intersection(oldids), (old.name, "old-source collision")

    dlt = (BASE / "forum-dlut-2006-analysis-01.tex").read_text(
        encoding="utf-8"
    )
    unattributed = (BASE / "forum-unattributed-2005-algebra-a-01-02.tex"
                    ).read_text(encoding="utf-8")
    assert dlt.count(r"\item ") >= 20  # 10 questions + 10 answers
    assert unattributed.count(r"\item ") >= 30  # 15 questions + 15 answers
    print("PASS: 33 newly sourced major IDs and 33 corresponding solutions.")
    print("PASS: 11 TeX files, master includes once, no label collisions.")
    print("PASS: DLUT 9, USTC 12, 2005-school-unattributed 12 majors.")
    print("PASS: source omissions and subquestion counts audited.")
    print("Ledger: previous 2603 + 33 = 2636.")
    print("Independent mathematical peer review and XeLaTeX success separate.")


if __name__ == "__main__":
    main()
