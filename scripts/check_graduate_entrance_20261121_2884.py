#!/usr/bin/env python3
"""Latest batch structural QA: 44 school/answer-compilation numbered math majors.

Secondary source is a user-provided 938-page Boshi Jiayuan compilation; some
Nankai 2004 and undated DLUT entries have reconstructed mathematical wording
and are NOT independently authenticated official examination questions.
Verifies source-number sequence, paired problem/solution environments, one
ElegantBook input per source, no old/new ID collisions and current 2884 ledger.
This script alone does not validate mathematics or certify a PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-zjnu-2005-analysis-01-07.tex":
        [f"forum:zjnu:2005:analysis:{i}" for i in range(1, 8)],
    "forum-nankai-2004-analysis-partial-01-02-03-04-06-08.tex":
        [f"forum:nankai:2004:analysis:{i}" for i in (1, 2, 3, 4, 6, 8)],
    "forum-dlut-undated-analysis-partial-01-05-07-09-13.tex":
        [f"forum:dlut:undated:analysis:{i}" for i in (1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13)],
    "forum-sjtu-2004-analysis-01-10.tex":
        [f"forum:sjtu:2004:analysis:{i}" for i in range(1, 11)],
    "forum-hust-2004-analysis-01-10.tex":
        [f"forum:hust:2004:analysis:{i}" for i in range(1, 11)],
}
LABELS = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def main() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2884, "latest cumulative total"
    assert other_university_count(ledger) >= 776, "other university category"
    assert "2884" in readme, "README current batch"
    seen = set()
    for name, expected in PARTS.items():
        src = (BASE / name).read_text(encoding="utf-8")
        actual = LABELS.findall(src)
        assert actual == expected, (name, "primary source item numbers", actual)
        assert seen.isdisjoint(actual), (name, "current batch ID collision")
        seen.update(actual)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (name, env, "open")
            assert src.count(r"\end{" + env + "}") == len(expected), (name, env, "close")
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "ElegantBook input must appear once")
    assert len(seen) == 44
    for path in BASE.glob("*.tex"):
        if path.name in PARTS or path.name == "main.tex":
            continue
        old_labels = set(LABELS.findall(path.read_text(encoding="utf-8")))
        assert seen.isdisjoint(old_labels), (path.name, "historical duplicate ID")
    assert "forum:dlut:undated:analysis:14" not in seen, "unreadable source included"
    assert "forum:nankai:2004:analysis:5" not in seen, "unreadable source included"
    print("PASS 44 majors: ZJNU 2005 seven, Nankai 2004 six, DLUT undated eleven,")
    print("                SJTU 2004 ten, HUST 2004 ten")
    print("PASS 44 paired solutions, unique source labels, five master inputs")
    print("PASS no historical ID collision, current total 2884, other schools 776")
    print("SOURCE WARNING: answer-only reconstructions not official-original validated")


if __name__ == "__main__":
    main()
