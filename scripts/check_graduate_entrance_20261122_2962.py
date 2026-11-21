#!/usr/bin/env python3
"""Source-major QA for a 28-problem Boshi Jiayuan university exam batch.

Base 2934; new 28 majors: WHU 2007 analysis 1-9, ZJU 2005 algebra
1-10 and ZJU 2007 algebra 1-9. Seven TeX files. Source: user's
938-page secondary exam/answer compilation pp392-397,468-469,483-484.

Check exact original-major label order, problem/solution pairing,
one-time ElegantBook inclusion, no collisions with any historical TeX
problem labels, latest 2962 ledger, other universities 854, and explicit
ERRATA/SOURCE_GAPS warnings. This script is not mathematical peer
review, official-exam authentication, or a successful PDF build.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-whu-2007-analysis-01-03.tex":
        [f"forum:whu:2007:analysis:{n}" for n in (1,2,3)],
    "forum-whu-2007-analysis-04-06.tex":
        [f"forum:whu:2007:analysis:{n}" for n in (4,5,6)],
    "forum-whu-2007-analysis-07-09.tex":
        [f"forum:whu:2007:analysis:{n}" for n in (7,8,9)],
    "forum-zju-2005-algebra-01-05.tex":
        [f"forum:zju:2005:algebra:{n}" for n in (1,2,3,4,5)],
    "forum-zju-2005-algebra-06-10.tex":
        [f"forum:zju:2005:algebra:{n}" for n in (6,7,8,9,10)],
    "forum-zju-2007-algebra-01-05.tex":
        [f"forum:zju:2007:algebra:{n}" for n in (1,2,3,4,5)],
    "forum-zju-2007-algebra-06-09.tex":
        [f"forum:zju:2007:algebra:{n}" for n in (6,7,8,9)],
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    errata = (BASE / "ERRATA.md").read_text(encoding="utf-8")
    gaps = (BASE / "SOURCE_GAPS.md").read_text(encoding="utf-8")

    assert "| **合计** | | **28** | **2962** | |" in ledger, "cumulative ledger"
    assert "| 28 | 854 |" in ledger, "other university category"
    assert "上批：2962" in readme and "2971" in readme, "README historic batch and current total"
    assert "浙江大学2007年高等代数第七题" in errata, "Smith erratum"
    assert "浙江2008高等代数" in gaps, "future source gap"

    seen = set()
    school_counts = {"whu2007":0, "zju2005":0, "zju2007":0}
    for name, expected in FILES.items():
        s = (BASE / name).read_text(encoding="utf-8")
        actual = PAT.findall(s)
        assert actual == expected, (name, "source numbering", actual)
        assert seen.isdisjoint(actual), (name, "batch ID overlap")
        seen.update(actual)
        key = ("whu2007" if name.startswith("forum-whu-") else
               "zju2005" if "2005-" in name else "zju2007")
        school_counts[key] += len(actual)

        for env in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + env + "}") == len(expected), (
                name, env, "wrong begin count")
            assert s.count(r"\end{" + env + "}") == len(expected), (
                name, env, "wrong end count")
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "one and only one master input")

    assert len(seen) == 28
    assert school_counts == {"whu2007":9, "zju2005":10, "zju2007":9}
    for p in BASE.glob("*.tex"):
        if p.name in FILES or p.name == "main.tex":
            continue
        historic = set(PAT.findall(p.read_text(encoding="utf-8")))
        assert seen.isdisjoint(historic), (p.name, "historical source label conflict")

    # One original question with many subparts is counted as ONE major.
    whu = (BASE / "forum-whu-2007-analysis-01-03.tex").read_text(encoding="utf-8")
    assert whu.count(r"\item") >= 6
    assert r"-\infty" in whu, "corrected sign must remain recorded"
    zju = (BASE / "forum-zju-2007-algebra-06-09.tex").read_text(encoding="utf-8")
    assert "Smith" in zju and r"\lambda(\lambda+1)" in zju
    assert "不可约" in zju and "g(x)-1" in zju
    print("PASS WHU2007 9 + ZJU2005 10 + ZJU2007 9 = 28 original major IDs")
    print("PASS 28 paired solutions, seven unique master includes, no historical ID collision")
    print("PASS current total 2962, other universities 854, secondary source gaps flagged")
    print("NOTE source wording, proof quality and XeLaTeX build remain independent gates")

if __name__ == "__main__":
    check()
