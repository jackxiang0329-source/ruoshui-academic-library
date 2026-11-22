#!/usr/bin/env python3
"""Boshi Jiayuan source QA, consolidated from 14 former independent scripts.

Run: python3 scripts/check_boshi_15pass_all.py --all
     python3 scripts/check_boshi_15pass_all.py --batch 08
Preserves the individual source-ID, page-ledger and math-specific assertions.
Does not certify full mathematical peer review or XeLaTeX compilation.
"""
import argparse

def _audit_segment(filename, encoding="utf-8"):
    """Read only the nominated batch from the combined audit."""
    from pathlib import Path
    report = Path(__file__).resolve().parents[1] / "docs" / "BOSHI_PAGE_AUDITS.md"
    text = report.read_text(encoding=encoding)
    start = f"<!-- BOSHI_AUDIT_START:{filename} -->"
    end = f"<!-- BOSHI_AUDIT_END:{filename} -->"
    assert text.count(start) == text.count(end) == 1, filename
    return text.split(start, 1)[1].split(end, 1)[0]


def check_batch01():
    # Previous file: scripts/check_boshi_15pass_batch01_20261122.py
    """Boshi Jiayuan PDF physical pages 1-63: source-major dedup audit.

    Checks the EXISTING 2000-2006 CAS exam source ID map.
    Source PDF: user-provided 938-page 2010 Boshi Jiayuan compilation.
    This checks structure only; it does not certify word-for-word page OCR
    or independent mathematical correctness of all original solutions.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    MASTER = (BASE / "main.tex").read_text(encoding="utf-8")
    PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    FILES = {
        "forum-cas-2000.tex": {"analysis": set(range(1, 7)), "algebra": set(range(1, 6))},
        "forum-cas-2001.tex": {"algebra": set(range(1, 7))},
        "forum-cas-2002.tex": {"algebra": set(range(1, 7))},
        "forum-cas-2003.tex": {"analysis": set(range(1, 10)), "algebra": set(range(1, 8))},
        "forum-cas-2004.tex": {"analysis": set(range(1, 11)), "algebra": set(range(1, 9))},
        "forum-cas-2005.tex": {"analysis": {1, 2, 4, 5, 6, 7, 8, 9, 10}, "algebra": set(range(1, 9))},
        "forum-cas-2006.tex": {"analysis": set(range(1, 11)), "algebra": set(range(1, 10))},
    }

    def check():
        seen = set()
        total = 0
        for fn, kinds in FILES.items():
            src = (BASE / fn).read_text(encoding="utf-8")
            old_ids = PAT.findall(src)
            expected = {
                f"forum:cas:{fn.split('-')[2].split('.')[0]}:{kind}:{num}"
                for kind, numbers in kinds.items() for num in numbers
            }
            assert len(old_ids) == len(expected), (fn, len(old_ids), len(expected))
            assert set(old_ids) == expected, (fn, sorted(expected - set(old_ids)))
            assert seen.isdisjoint(old_ids), "duplicate source-major IDs across source files"
            seen.update(old_ids)
            for env in ("examproblem", "examsolution"):
                assert src.count(r"\begin{" + env + "}") == len(expected), (fn, env)
                assert src.count(r"\end{" + env + "}") == len(expected), (fn, env)
            inc = r"\input{graduate-entrance-problems/" + fn + "}"
            assert MASTER.count(inc) == 1, (fn, "master duplicate/missing")
            total += len(expected)
        assert total == len(seen) == 93
        pdf_ledger = (ROOT / "docs" / "BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(
            encoding="utf-8"
        )
        assert "938" in pdf_ledger and "93" in pdf_ledger
        assert "2005" in pdf_ledger and "第3" in pdf_ledger
        print("PASS 93 existing source-major IDs, 7 historical CAS TeX files")
        print("PASS 93 paired question/solution blocks, unique ElegantBook imports")
        print("PASS source omission 2005 CAS analysis #3 not newly invented")
        print("NOTE added 0 original source IDs in physical PDF pages 1-63")

    check()


def check_batch02():
    # Previous file: scripts/check_boshi_15pass_batch02_20261122.py
    """15-pass source PDF audit, batch 02 (physical PDF pages 64–126).

    The 938-page Boshi Jiayuan scan contains 76 existing CAS/PKU first-level
    source numbers within these pages. Check by source IDs and examproblem/
    examsolution pairings, without creating duplicate questions for source gaps.
    This does not certify all prior mathematical proofs or PDF compilation.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

    EXPECTED = {
        "forum-cas-2007.tex": {
            "forum:cas:2007:analysis": set(range(1, 11)),
            "forum:cas:2007:algebra": {1,3,4,5,6,7,8,9},
        },
        "forum-cas-2008.tex": {
            "forum:cas:2008:analysis": {1,2,3,4,6,7},
        },
        "forum-cas-2009.tex": {
            "forum:cas:2009:algebra": {1,2},
        },
        "forum-cas-2010-algebra.tex": {
            "forum:cas:2010:algebra": set(range(1,9)),
        },
        "forum-cas-2010-analysis.tex": {
            "forum:cas:2010:analysis": set(range(1,11)),
        },
        "forum-cas-interview.tex": {
            "forum:cas:interview": set(range(1,5)),
        },
        "forum-cas-2015-algebra.tex": {
            "forum:cas:2015:algebra": set(range(1,9)),
        },
        "forum-pku-2001-algebra.tex": {
            "forum:pku:2001:algebra": set(range(1,8)),
        },
        "forum-pku-2002-algebra.tex": {
            "forum:pku:2002:algebra": {3,4,5,6,7},
        },
        "forum-pku-2005-algebra.tex": {
            "forum:pku:2005:algebra": set(range(1,7)),
        },
        "forum-pku-2005-analysis.tex": {
            "forum:pku:2005:analysis": set(range(1,7)),
        },
    }

    def check():
        seen = set()
        master = (BASE / "main.tex").read_text(encoding="utf-8")
        for file, groups in EXPECTED.items():
            text = (BASE / file).read_text(encoding="utf-8")
            labels = PAT.findall(text)
            full = {f"{prefix}:{i}" for prefix, ns in groups.items() for i in ns}
            assert set(labels) == full and len(labels) == len(full), (file, labels)
            assert seen.isdisjoint(full), (file, "duplicate source ID")
            seen.update(full)
            for env in ("examproblem", "examsolution"):
                assert text.count(r"\begin{" + env + "}") == len(full), (file, env, "begin")
                assert text.count(r"\end{" + env + "}") == len(full), (file, env, "end")
            imp = r"\input{graduate-entrance-problems/" + file + "}"
            assert master.count(imp) == 1, (file, "missing or duplicate master input")
        # PKU 2005 analysis extends beyond page126: only #1/#2 counted in batch02.
        pku = {f"forum:pku:2005:analysis:{j}" for j in (1,2)}
        assert pku.issubset(seen)
        assert len(seen) == 80, len(seen)  # includes four PKU analysis #3..#6 outside batch
        assert len(seen - {f"forum:pku:2005:analysis:{j}" for j in (3,4,5,6)}) == 76
        cas2007 = (BASE / "forum-cas-2007.tex").read_text(encoding="utf-8")
        cas2008 = (BASE / "forum-cas-2008.tex").read_text(encoding="utf-8")
        assert "forum:cas:2007:algebra:2" not in PAT.findall(cas2007)
        assert "forum:cas:2008:analysis:5" not in PAT.findall(cas2008)
        assert "实根总数恰为三个" in cas2008
        assert "原题要求证明" in cas2008
        audit = _audit_segment("BOSHI_BATCH02_064_126_PAGE_AUDIT.md",
            encoding="utf-8"
        )
        for p in range(64,127):
            assert re.search(rf"^\| {p} \|", audit, re.M), ("missing PDF physical page", p)
        assert "已有题号76" in audit and "新增0" in audit
        print("PASS PDF pages 64-126: 63 indexed physical pages")
        print("PASS 76 historic first-level source IDs, no duplicates or new labels")
        print("PASS 11 source TeX files and paired answers/master imports")
        print("PASS source gaps: CAS2007 algebra #2; CAS2008 analysis #5")
        print("PASS CAS2008 source claim of two roots is flagged as wrong (three roots)")
        print("NOTE source originals #1/#2 in PKU2002 are not present in the compilation")

    check()


def check_batch03():
    # Previous file: scripts/check_boshi_15pass_batch03_20261122.py
    """15-pass PDF batch03, physical pages 127-189: question-first dedup QA.

    Only validates the 105 historical first-level source IDs in the source range.
    Question statement completeness and rigorous mathematical peer review are
    independent gates. The 2008 PKU probability/statistics interview includes
    six incomplete recollection records and is not an authenticated full paper.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    LEDGER = ROOT / "docs" / "BOSHI_BATCH03_127_189_PAGE_AUDIT.md"
    PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

    # Each entry lists the first-level exam-problem labels already on GitHub.
    FULL_FILES = {
        "forum-pku-2005-analysis.tex": [f"forum:pku:2005:analysis:{i}" for i in range(1, 7)],
        "forum-pku-2006-algebra.tex": [f"forum:pku:2006:algebra:{i}" for i in range(1, 11)],
        "forum-pku-2006-analysis.tex": [f"forum:pku:2006:analysis:{i}" for i in range(1, 11)],
        "forum-pku-2007-analysis.tex": [f"forum:pku:2007:analysis:{i}" for i in range(1, 11)],
        "forum-pku-2007-algebra.tex": [f"forum:pku:2007:algebra:{i}" for i in range(1, 11)],
        "forum-pku-2008-analysis.tex": [f"forum:pku:2008:analysis:{i}" for i in range(1, 11)],
        "forum-pku-2008-algebra.tex": [f"forum:pku:2008:algebra:{i}" for i in range(1, 12)],
        "forum-pku-2008-probability-interview.tex": [
            "forum:pku:2008:interview:probability:1",
            "forum:pku:2008:interview:probability:2",
            "forum:pku:2008:interview:probability:5",
            "forum:pku:2008:interview:statistics:1",
            "forum:pku:2008:interview:statistics:2",
            "forum:pku:2008:interview:statistics:5",
        ],
        "forum-pku-2009-algebra.tex": [f"forum:pku:2009:algebra:{i}" for i in range(1, 13)],
        "forum-pku-2009-analysis.tex": [f"forum:pku:2009:analysis:{i}" for i in range(1, 11)],
        "forum-pku-2010-algebra.tex": [f"forum:pku:2010:algebra:{i}" for i in range(1, 13)],
    }

    def check():
        main = (BASE / "main.tex").read_text(encoding="utf-8")
        seen = set()
        expected_total = 0
        for file, expected in FULL_FILES.items():
            s = (BASE / file).read_text(encoding="utf-8")
            actual = PAT.findall(s)
            assert actual == expected, (file, actual, expected)
            assert seen.isdisjoint(actual), (file, "overlapping labels")
            seen.update(actual)
            for env in ("examproblem", "examsolution"):
                assert s.count(r"\begin{" + env + "}") == len(expected), (file, env, "begin")
                assert s.count(r"\end{" + env + "}") == len(expected), (file, env, "end")
            assert main.count(r"\input{graduate-entrance-problems/" + file + "}") == 1, file
            expected_total += len(expected)
        assert expected_total == len(seen) == 107  # 2005 file includes #1/#2 from batch02

        current_pass = seen - {
            "forum:pku:2005:analysis:1",
            "forum:pku:2005:analysis:2",
        }
        assert len(current_pass) == 105
        doc = _audit_segment("BOSHI_BATCH03_127_189_PAGE_AUDIT.md",encoding="utf-8")
        for page in range(127, 190):
            assert re.search(rf"^\| {page} \|", doc, re.M), (page, "missing page row")
        assert "105个既有来源一级题号" in doc and "本次新增0" in doc
        assert "2010高等代数与解析几何" in doc

        analysis06 = (BASE / "forum-pku-2006-analysis.tex").read_text(encoding="utf-8")
        algebra08 = (BASE / "forum-pku-2008-algebra.tex").read_text(encoding="utf-8")
        assert "-6y+2y" in analysis06 and "不能未经原卷佐证" in analysis06
        assert r"\beta\ne0" in algebra08 and "若允许" in algebra08
        print("PASS page rows 127-189 (63 PDF physical pages)")
        print("PASS 105 already-ingested first-level IDs in batch03, no duplicates")
        print("PASS 11 historic source TeX files, 107 paired problems and explanations")
        print("PASS exact original 2006 problem text and 2008 nonhomogeneous edge case")
        print("NOTE 2008 interview recollections are not complete official exam questions")

    check()


def check_batch04():
    # Previous file: scripts/check_boshi_15pass_batch04_20261122.py
    """Boshi PDF 15-pass batch 04 (physical pages 190-252).

    Check 106 historic source-major IDs in 13 original PKU/NJU TeX files.
    Scanned pages 241-246 are not empty: PDF text layer is unusable.
    This validates source numbering/paired environments/master references only,
    not official scan authentication or independent peer review of every proof.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    PATT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    EXPECTED = {
        "forum-pku-2010-analysis.tex": ("forum:pku:2010:analysis", range(1,11)),
        "forum-pku-2012-algebra.tex": ("forum:pku:2012:algebra", range(1,9)),
        "forum-pku-2015-analysis.tex": ("forum:pku:2015:analysis", range(1,11)),
        "forum-nju-2000-analysis.tex": ("forum:nju:2000:analysis", range(1,10)),
        "forum-nju-2001-analysis.tex": ("forum:nju:2001:analysis", range(1,8)),
        "forum-nju-2002-analysis.tex": ("forum:nju:2002:analysis", range(1,9)),
        "forum-nju-2003-analysis.tex": ("forum:nju:2003:analysis", range(1,8)),
        "forum-nju-2005-algebra.tex": ("forum:nju:2005:algebra", range(1,6)),
        "forum-nju-2007-algebra.tex": ("forum:nju:2007:algebra", range(1,9)),
        "forum-nju-2008-algebra.tex": ("forum:nju:2008:algebra", range(1,4)),
        "forum-nju-2008-analysis.tex": ("forum:nju:2008:analysis", range(1,14)),
        "forum-nju-2009-analysis.tex": ("forum:nju:2009:analysis", range(1,10)),
        "forum-nju-2010-analysis.tex": ("forum:nju:2010:analysis", range(1,10)),
    }

    def check():
        source_ids = set()
        main = (BASE / "main.tex").read_text(encoding="utf-8")
        for name, (prefix, ids) in EXPECTED.items():
            src = (BASE / name).read_text(encoding="utf-8")
            expected = [f"{prefix}:{i}" for i in ids]
            got = PATT.findall(src)
            assert got == expected, (name, "missing/reordered source IDs", got)
            assert source_ids.isdisjoint(got), (name, "duplicate source IDs")
            source_ids.update(got)
            for env in ("examproblem", "examsolution"):
                assert src.count(r"\begin{" + env + "}") == len(expected), (name, env)
                assert src.count(r"\end{" + env + "}") == len(expected), (name, env)
            assert main.count(r"\input{graduate-entrance-problems/" + name + "}") == 1
        assert len(source_ids) == 106, len(source_ids)
        doc = _audit_segment("BOSHI_BATCH04_190_252_PAGE_AUDIT.md",encoding="utf-8")
        for page in range(190,253):
            assert re.search(rf"^\| {page} \|", doc, re.M), ("missing physical page", page)
        assert "106" in doc and "本批新增0" in doc
        nju = (BASE / "forum-nju-2008-algebra.tex").read_text(encoding="utf-8")
        assert nju.count(r"\begin{examproblem}") == 3
        assert nju.count(r"\begin{examsolution}") == 3
        print("PASS batch04 PDF190-252: 63 indexed physical pages")
        print("PASS 106 previously archived original-major labels, 13 TeX sources")
        print("PASS matched Q/A environments and unique main.tex inclusions")
        print("NOTE 2008 NJU pages241-246 contain scans; their text layer is not authoritative")

    check()


def check_batch05():
    # Previous file: scripts/check_boshi_15pass_batch05_20261122.py
    """Boshi Jiayuan 15-pass source audit: WHU PDF physical pages 253..315.

    Count a source-major label only once. PDF314 duplicates the 2002 analysis
    exam already present on PDF255; PDF315 begins WHU2003 analysis #1..#3
    whose #4..#7 continue on physical page316 (next batch).
    Existing documents are not necessarily officially authenticated originals
    and this script does not mathematically certify their proofs.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    EXPECTED = {
        "forum-whu-2002-analysis.tex": ("forum:whu:2002:analysis", [1, 2, 3, 4, 5, 6, 7]),
        "forum-whu-2002-algebra.tex": ("forum:whu:2002:algebra", [1, 2, 3, 4, 5, 6, 7, 8]),
        "forum-whu-2003-algebra.tex": ("forum:whu:2003:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        "forum-whu-2004-analysis.tex": ("forum:whu:2004:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
        "forum-whu-2004-algebra.tex": ("forum:whu:2004:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        "forum-whu-2005-algebra.tex": ("forum:whu:2005:algebra", [1, 2, 3, 4, 5, 6, 7, 8]),
        "forum-whu-2005-analysis.tex": ("forum:whu:2005:analysis", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        "forum-whu-2006-analysis.tex": ("forum:whu:2006:analysis", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        "forum-whu-2007-interview.tex": ("forum:whu:2007:interview", [1, 2, 3, 4, 5, 6, "bonus"]),
        "forum-whu-2008-analysis.tex": ("forum:whu:2008:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
        "forum-whu-2008-algebra.tex": ("forum:whu:2008:algebra", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        "forum-whu-1992-analysis.tex": ("forum:whu:1992:analysis", [1, 2, 3, 4, 5, 6]),
        "forum-whu-1994-analysis.tex": ("forum:whu:1994:analysis", [1, 2, 3, 4, 5, 6]),
        "forum-whu-1995-analysis.tex": ("forum:whu:1995:analysis", [1, 2, 3, 4, 5, 6, 7, 8]),
        "forum-whu-1996-analysis.tex": ("forum:whu:1996:analysis", [1, 2, 3, 4, 5, "5b"]),
        "forum-whu-1997-analysis.tex": ("forum:whu:1997:analysis", [1, 2, 3, 4, 5, 6]),
        "forum-whu-1998-analysis.tex": ("forum:whu:1998:analysis", [1, 2, 3, 4, 5, 6, 7]),
        "forum-whu-1999-analysis.tex": ("forum:whu:1999:analysis", [1, 2, 3, 4, 5, 6, 7]),
        "forum-whu-2000-analysis.tex": ("forum:whu:2000:analysis", [1, 2, 3, 4, 5, 6, 7]),
        "forum-whu-2001-analysis.tex": ("forum:whu:2001:analysis", [1, 2, 3, 4, 5, 6, 7]),
        "forum-whu-2003-analysis.tex": ("forum:whu:2003:analysis", [1, 2, 3, 4, 5, 6, 7]),
    }

    def check():
        seen = set()
        master = (BASE / "main.tex").read_text(encoding="utf-8")
        for name, (prefix, ids) in EXPECTED.items():
            src = (BASE / name).read_text(encoding="utf-8")
            labels = PAT.findall(src)
            expected = [f"{prefix}:{i}" for i in ids]
            assert labels == expected, (name, "source order/IDs", labels)
            assert seen.isdisjoint(labels), (name, "duplicate labels")
            seen.update(labels)
            for env in ("examproblem", "examsolution"):
                assert src.count(r"\begin{" + env + "}") == len(labels), (name, env, "begin")
                assert src.count(r"\end{" + env + "}") == len(labels), (name, env, "end")
            assert master.count(r"\input{graduate-entrance-problems/" + name + "}") == 1, name

        all_existing_in_these_files = len(seen)
        assert all_existing_in_these_files == 161, all_existing_in_these_files
        # WHU2003 analysis source question 4-7 begins on next PDF physical page316.
        next_page_ids = {f"forum:whu:2003:analysis:{j}" for j in range(4,8)}
        assert next_page_ids.issubset(seen)
        audited = seen - next_page_ids
        assert len(audited) == 157, len(audited)
        assert "forum:whu:1996:analysis:5b" in audited
        assert "forum:whu:2007:interview:bonus" in audited
        ledger = _audit_segment("BOSHI_BATCH05_253_315_PAGE_AUDIT.md",
            encoding="utf-8")
        for p in range(253,316):
            assert re.search(rf"^\| {p} \|", ledger, re.M), ("unmapped PDF page",p)
        assert "157个此前已建立" in ledger and "本批新增0" in ledger
        assert "第314页2002数分原卷重印" in ledger
        assert "第316页" in ledger
        print("PASS 63 PDF physical pages, 253-315 individually indexed")
        print("PASS 157 existing source-major labels, with WHU2003 #4-#7 deferred")
        print("PASS 21 historic WHU TeX files and all 161 paired environments")
        print("PASS unique main.tex references and original-number exceptions")
        print("NOTE a source label is not proof of official original-paper authentication")

    check()


def check_batch06():
    # Previous file: scripts/check_boshi_15pass_batch06_20261122.py
    """WHU Boshi Jiayuan PDF physical pages 316-378: original-exam-ID audit.

    This verifies 103 visible first-level question numbers, 102 already archived
    and 1 newly transcribed source problem (WHU 2015 analysis #2, printed false).
    Does NOT certify malformed Q2 as true, mathematical proof completed or PDF built.
    PDF338-339 are corrupted in this source rendering and remain unverified.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    P = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    FILES = {
        "forum-whu-2003-analysis.tex": [f"forum:whu:2003:analysis:{i}" for i in range(1,8)],
        "forum-whu-2004-analysis.tex": [f"forum:whu:2004:analysis:{i}" for i in range(1,9)],
        "forum-whu-2005-analysis.tex": [f"forum:whu:2005:analysis:{i}" for i in range(1,10)],
        "forum-whu-2006-analysis.tex": [f"forum:whu:2006:analysis:{i}" for i in range(1,10)],
        "forum-whu-2007-analysis-01-03.tex": [f"forum:whu:2007:analysis:{i}" for i in range(1,4)],
        "forum-whu-2007-analysis-04-06.tex": [f"forum:whu:2007:analysis:{i}" for i in range(4,7)],
        "forum-whu-2007-analysis-07-09.tex": [f"forum:whu:2007:analysis:{i}" for i in range(7,10)],
        "forum-whu-2008-analysis.tex": [f"forum:whu:2008:analysis:{i}" for i in range(1,9)],
        "forum-whu-2009-analysis.tex": [f"forum:whu:2009:analysis:{i}" for i in range(1,10)],
        "forum-whu-2010-analysis.tex": [f"forum:whu:2010:analysis:{i}" for i in range(1,10)],
        "forum-whu-2011-analysis.tex": [f"forum:whu:2011:analysis:{i}" for i in range(1,9)],
        "forum-whu-2012-analysis.tex": [f"forum:whu:2012:analysis:{i}" for i in range(1,10)],
        "forum-whu-2014-analysis-01.tex": ["forum:whu:2014:analysis:1"],
        "forum-whu-2014-analysis-2-7.tex": [f"forum:whu:2014:analysis:{i}" for i in range(2,8)],
        "forum-whu-2015-analysis-verified-except-ii.tex": [
            f"forum:whu:2015:analysis:{i}" for i in (1,3,4,5,6)
        ],
        "forum-whu-2015-analysis-02-source-anomaly.tex": ["forum:whu:2015:analysis:2"],
        "forum-whu-2015-algebra.tex": [f"forum:whu:2015:algebra:{i}" for i in range(1,9)],
    }

    def check():
        master = (BASE / "main.tex").read_text(encoding="utf-8")
        seen = set()
        for fn, expected in FILES.items():
            s = (BASE / fn).read_text(encoding="utf-8")
            got = P.findall(s)
            assert got == expected, (fn, got, expected)
            assert seen.isdisjoint(got), ("repeated source-major IDs", fn)
            seen.update(got)
            for env in ("examproblem", "examsolution"):
                assert s.count(r"\begin{" + env + "}") == len(expected), (fn, env)
                assert s.count(r"\end{" + env + "}") == len(expected), (fn, env)
            assert master.count(r"\input{graduate-entrance-problems/" + fn + "}") == 1, fn
        assert len(seen) == 106  # WHU2003 math #1-3 appeared in prior batch
        batch_ids = seen - {f"forum:whu:2003:analysis:{n}" for n in (1,2,3)}
        assert len(batch_ids) == 103
        orig = (BASE / "forum-whu-2004-analysis.tex").read_text(encoding="utf-8")
        assert r"\arctan(1/k^2)" in orig
        assert r"\int_{x/y}^{x}y(x-yz)f(z)" in orig
        assert r"\operatorname{Arg}" in orig and "1.4247417784" in orig
        new = (BASE / "forum-whu-2015-analysis-02-source-anomaly.tex").read_text(
            encoding="utf-8"
        )
        assert "原印命题失实" in new and "反例" in new
        assert "x+9y-8" in new
        assert "forum:whu:2015:analysis:2" in batch_ids
        audit = _audit_segment("BOSHI_BATCH06_316_378_PAGE_AUDIT.md",
            encoding="utf-8"
        )
        for num in range(316,379):
            assert re.search(rf"^\| {num} \|", audit, re.M), num
        assert "新增1" in audit and "已收录、新增1个" in audit
        assert "338–339" in audit
        print("PASS batch06 63 physical PDF page rows, 316–378")
        print("PASS 103 source majors on verifiable exam pages; 102 old, 1 source-anomaly entry")
        print("PASS all 106 pairs in 17 source TeX files, unique master inclusion")
        print("PASS original WHU2004 two source mismatches fixed, WHU2015 false problem flagged")
        print("NOT CERTIFIED: black PDF338/339, false WHU2015 Q2, complete mathematics/PDF build")

    check()


def check_batch07():
    # Previous file: scripts/check_boshi_15pass_batch07_20261122.py
    """Batch07 PDF379-441: crosswalk 94 previously archived source-major IDs.

    These pages are chiefly solution compilations, not 94 newly sourced originals.
    Do not infer that source answers are correct or that 2013 Q5 has complete text.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    P = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    GROUPS = {
        "forum-whu-2004-analysis.tex": ("forum:whu:2004:analysis",range(1,9)),
        "forum-whu-2005-analysis.tex": ("forum:whu:2005:analysis",range(1,10)),
        "forum-whu-2006-analysis.tex": ("forum:whu:2006:analysis",range(1,10)),
        "forum-whu-2007-analysis-01-03.tex": ("forum:whu:2007:analysis",range(1,4)),
        "forum-whu-2007-analysis-04-06.tex": ("forum:whu:2007:analysis",range(4,7)),
        "forum-whu-2007-analysis-07-09.tex": ("forum:whu:2007:analysis",range(7,10)),
        "forum-whu-2008-analysis.tex": ("forum:whu:2008:analysis",range(1,9)),
        "forum-whu-2009-analysis.tex": ("forum:whu:2009:analysis",range(1,10)),
        "forum-whu-2010-analysis.tex": ("forum:whu:2010:analysis",range(1,10)),
        "forum-whu-2011-analysis.tex": ("forum:whu:2011:analysis",range(1,9)),
        "forum-whu-2012-analysis.tex": ("forum:whu:2012:analysis",range(1,10)),
        "forum-whu-2013-analysis-01-03.tex": ("forum:whu:2013:analysis",range(1,4)),
        "forum-whu-2013-analysis-04-06.tex": ("forum:whu:2013:analysis",range(4,7)),
        "forum-whu-2013-analysis-07-09.tex": ("forum:whu:2013:analysis",range(7,10)),
        "forum-whu-2014-analysis-01.tex": ("forum:whu:2014:analysis",[1]),
        "forum-whu-2014-analysis-2-7.tex": ("forum:whu:2014:analysis",range(2,8))
    }

    def check():
        main = (BASE/"main.tex").read_text(encoding="utf-8")
        all_ids = set()
        for fn,(prefix,nums) in GROUPS.items():
            content = (BASE/fn).read_text(encoding="utf-8")
            actual = P.findall(content)
            expected = [f"{prefix}:{num}" for num in nums]
            assert actual == expected, (fn,actual,expected)
            assert all_ids.isdisjoint(actual), fn
            all_ids.update(actual)
            for env in ("examproblem","examsolution"):
                assert content.count(r"\begin{"+env+"}") == len(expected), (fn,env)
                assert content.count(r"\end{"+env+"}") == len(expected), (fn,env)
            assert main.count(r"\input{graduate-entrance-problems/"+fn+"}") == 1, fn
        assert len(all_ids) == 94
        src = (BASE/"forum-whu-2004-analysis.tex").read_text(encoding="utf-8")
        assert "1.4247417784" in src and r"\int_{x/y}^{x}y(x-yz)f(z)" in src
        report=_audit_segment("BOSHI_BATCH07_379_441_PAGE_AUDIT.md",encoding="utf-8")
        for p in range(379,442):
            assert re.search(rf"^\| {p} \|",report,re.M),p
        assert "新增0" in report and "94个历史来源题号" in report
        print("PASS 63 physical pages, 379–441")
        print("PASS 94 historic original-major IDs in 16 unique TeX source files")
        print("PASS WHU2004 exam-vs-answer correction persists; no duplicate new IDs")
        print("NOTE 2013 source question #5 remains partly unverified from solution notes")

    check()


def check_batch08():
    # Previous file: scripts/check_boshi_15pass_batch08_20261122.py
    """Boshi batch08 PDF physical pages442–504: original-ID and statement checks.

    15 new sourced majors: ZJU2005 math analysis 1–10 and ZJU2010 1–5.
    Historical 49 source IDs in other ZJU files are deduplicated.
    This does not certify the third-party 2007 analysis scan or missing
    ZJU2008 high-algebra original, and does not prove PDF compilation succeeded.
    """
    from pathlib import Path
    import re

    ROOT=Path(__file__).resolve().parents[1]
    BASE=ROOT/"exams"/"graduate-entrance-problems"
    P=re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    NEW={
     "forum-zju-2005-analysis-01-05.tex":
      [f"forum:zju:2005:analysis:{i}" for i in range(1,6)],
     "forum-zju-2005-analysis-06-10.tex":
      [f"forum:zju:2005:analysis:{i}" for i in range(6,11)],
     "forum-zju-2010-analysis-01-05.tex":
      [f"forum:zju:2010:analysis:{i}" for i in range(1,6)]
    }
    OLD={
     "forum-zju-1999-algebra-01-08.tex":8,
     "forum-zju-2002-analysis-01-04.tex":4,
     "forum-zju-2003-analysis-verified-1-5-7.tex":6,
     "forum-zju-2003-analysis-6-8-reviewed.tex":2,
     "forum-zju-2004-analysis-01-05.tex":5,
     "forum-zju-2004-analysis-06-10.tex":5,
     "forum-zju-2005-algebra-01-05.tex":5,
     "forum-zju-2005-algebra-06-10.tex":5,
     "forum-zju-2007-algebra-01-05.tex":5,
     "forum-zju-2007-algebra-06-09.tex":4
    }
    def check():
        main=(BASE/"main.tex").read_text(encoding="utf-8")
        seen=set()
        for name, ids in NEW.items():
            content=(BASE/name).read_text(encoding="utf-8")
            got=P.findall(content)
            assert got==ids,(name,got)
            assert seen.isdisjoint(got),(name,"source ID duplicated")
            seen.update(got)
            for env in ("examproblem","examsolution"):
                assert content.count(r"\begin{"+env+"}")==len(ids),(name,env)
                assert content.count(r"\end{"+env+"}")==len(ids),(name,env)
            assert main.count(r"\input{graduate-entrance-problems/"+name+"}")==1,(name,"master input")
        assert len(seen)==15
        old_seen=set()
        for name, n in OLD.items():
            content=(BASE/name).read_text(encoding="utf-8")
            got=P.findall(content)
            assert len(got)==n,(name,len(got),n)
            assert old_seen.isdisjoint(got),(name,"historical duplicate")
            old_seen.update(got)
        assert len(old_seen)==49 and seen.isdisjoint(old_seen)
        q2005=(BASE/"forum-zju-2005-analysis-06-10.tex").read_text(encoding="utf-8")
        assert r"\int_{-\infty}^{+\infty}|f(x)|" in q2005
        assert "M_1" in q2005 and r"\sqrt{M_0M_2}" in q2005
        q2010=(BASE/"forum-zju-2010-analysis-01-05.tex").read_text(encoding="utf-8")
        assert r"\frac16" in q2010 and "原整理稿PDF第500页" in q2010
        assert q2010.count(r"\item")==6  # 2010 math analysis first major has 6 subitems
        audit=_audit_segment("BOSHI_BATCH08_442_504_PAGE_AUDIT.md",encoding="utf-8")
        for p in range(442,505):
            assert re.search(rf"^\| {p} \|",audit,re.M),("missing physical page",p)
        assert "新增15" in audit and "49" in audit and "PDF475–482" in audit
        print("PASS 63 physical pages 442–504 and 49 existing ZJU source IDs")
        print("PASS 15 new original-major IDs, 3 new Q/A source files, unique master includes")
        print("PASS original ZJU2005 absolute integrability and ZJU2010 sphere integral 1/6")
        print("NOT CERTIFIED: 2007 math analysis third-party scan and 2008 high-algebra original")

    check()


def check_batch09():
    # Previous file: scripts/check_boshi_15pass_batch09_20261122.py
    """Pass09 PDF505-567, 8 new Zhejiang source-major IDs, 104 historic IDs.

    Checks unique examproblem/examsolution pairs and master input once.
    Not a proof of official-scan authenticity, correctness of all old solutions,
    or completed PDF compilation.
    """
    from pathlib import Path
    import re
    ROOT=Path(__file__).resolve().parents[1]
    BASE=ROOT/"exams"/"graduate-entrance-problems"
    PAT=re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
    NEW={
     "forum-zju-2009-analysis-01-04.tex":[f"forum:zju:2009:analysis:{i}" for i in range(1,5)],
     "forum-zju-2009-analysis-05-07.tex":[f"forum:zju:2009:analysis:{i}" for i in range(5,8)],
     "forum-zju-2010-analysis-06.tex":["forum:zju:2010:analysis:6"],
    }
    OLD={
     "forum-zju-2015-algebra-01-05.tex":5,
     "forum-zju-2015-algebra-06-09.tex":4,
     "forum-ccnu-2002-analysis-01-08.tex":8,
     "forum-ccnu-2003-analysis-01-05.tex":5,
     "forum-ccnu-2004-analysis-01-08.tex":8,
     "forum-ccnu-2005-analysis-01-09.tex":9,
     "forum-ccnu-2006-analysis-01-09.tex":9,
     "forum-ccnu-2007-analysis-01-08.tex":8,
     "forum-ccnu-2008-analysis-01-08.tex":8,
     "forum-ccnu-2009-analysis-01-08.tex":8,
     "forum-ccnu-2010-analysis-01-08.tex":8,
     "forum-ccnu-2011-analysis-01-08.tex":8,
     "forum-ccnu-2012-analysis-01-08.tex":8,
     "forum-ccnu-2013-analysis-01-08.tex":8,
    }
    def check():
        main=(BASE/"main.tex").read_text(encoding="utf-8")
        newids=set()
        for name,expected in NEW.items():
            data=(BASE/name).read_text(encoding="utf-8")
            ids=PAT.findall(data)
            assert ids==expected,(name,ids,expected)
            assert newids.isdisjoint(ids),name
            newids.update(ids)
            for env in ("examproblem","examsolution"):
                assert data.count(r"\begin{"+env+"}")==len(ids),(name,env)
                assert data.count(r"\end{"+env+"}")==len(ids),(name,env)
            assert main.count(r"\input{graduate-entrance-problems/"+name+"}")==1,name
        assert len(newids)==8
        olds=set()
        for name,n in OLD.items():
            ids=PAT.findall((BASE/name).read_text(encoding="utf-8"))
            assert len(ids)==n,(name,len(ids),n)
            assert olds.isdisjoint(ids),("duplicate old ID",name)
            olds.update(ids)
        assert len(olds)==104
        assert olds.isdisjoint(newids)
        paper=(BASE/"forum-zju-2009-analysis-01-04.tex").read_text(encoding="utf-8")
        assert r"-1/60" in paper and r"\frac{4\pi abc}{3}" in paper
        audit=_audit_segment("BOSHI_BATCH09_505_567_PAGE_AUDIT.md",encoding="utf-8")
        for page in range(505,568):
            assert re.search(rf"^\| {page} \|",audit,re.M),page
        assert "历史104＋本次8" in audit and "本科课程期末考试" in audit
        print("PASS 63 physical PDF pages505–567")
        print("PASS 8 new ZJU original-major IDs, 104 historic ZJU/CCNU IDs")
        print("PASS three new Q/A files each included once in ElegantBook")
        print("PASS ZJU2009 corrected -1/60 and ellipsoid integral formula")
        print("NOT CERTIFIED: final PDF compile or all original source text")

    check()


def check_batch10():
    # Previous file: scripts/check_boshi_15pass_batch10_20261122.py
    """Boshi PDF568–630 63-page, 98 existing source-major labels.

    Scope: page locations, source-number dedup, old Q/A environment and main
    inclusions. Does not certify all proof arguments nor missing Nankai originals.
    """
    from pathlib import Path
    import re

    ROOT=Path(__file__).resolve().parents[1]
    BASE=ROOT/"exams/graduate-entrance-problems"
    EXPECT={
        "forum-ccnu-2006-analysis-01-09.tex": ("forum:ccnu:2006:analysis",9),
        "forum-ccnu-2007-analysis-01-08.tex": ("forum:ccnu:2007:analysis",8),
        "forum-ccnu-2008-analysis-01-08.tex": ("forum:ccnu:2008:analysis",8),
        "forum-ccnu-2009-analysis-01-08.tex": ("forum:ccnu:2009:analysis",8),
        "forum-ccnu-2010-analysis-01-08.tex": ("forum:ccnu:2010:analysis",8),
        "forum-ccnu-2011-analysis-01-08.tex": ("forum:ccnu:2011:analysis",8),
        "forum-ccnu-2012-analysis-01-08.tex": ("forum:ccnu:2012:analysis",8),
        "forum-ccnu-2013-analysis-01-08.tex": ("forum:ccnu:2013:analysis",8),
        "forum-nankai-2003-analysis-01-08.tex": ("forum:nankai:2003:analysis",8),
        "forum-nankai-2004-analysis-partial-01-02-03-04-06-08.tex": ("forum:nankai:2004:analysis",6),
        "forum-nankai-2004-analysis-supplement-05-07.tex": ("forum:nankai:2004:analysis",2),
        "forum-nankai-2004-analysis-major09-partial-01.tex": ("forum:nankai:2004:analysis",1),
        "forum-nankai-2005-analysis-partial-02-08.tex": ("forum:nankai:2005:analysis",7),
        "forum-cas-2003.tex": ("forum:cas:2003:analysis",9),
    }
    def run():
        main=(BASE/"main.tex").read_text(encoding="utf8")
        seen=set()
        total=0
        for file,(prefix,n) in EXPECT.items():
            s=(BASE/file).read_text(encoding="utf8")
            ids=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",s)
            part=[v for v in ids if v.startswith(prefix+":")]
            assert len(part)==n,(file,part,n)
            assert seen.isdisjoint(part),file
            seen.update(part)
            for env in ("examproblem","examsolution"):
                assert s.count(r"\begin{"+env+"}")==len(ids),(file,env)
                assert s.count(r"\end{"+env+"}")==len(ids),(file,env)
            assert main.count(r"\input{graduate-entrance-problems/"+file+"}")==1,file
            total+=n
        assert total==len(seen)==98,total
        doc=_audit_segment("BOSHI_BATCH10_568_630_PAGE_AUDIT.md",encoding="utf8")
        for p in range(568,631):
            assert re.search(rf"^\| {p} \|",doc,re.M),p
        assert "98" in doc and "新增0" in doc
        print("PASS Boshi batch10 PDF568–630: 63 physical page records, 98 old original-major IDs")
        print("PASS all historic source Q/A pairs and unique master input")
        print("SOURCE WARNING: Nankai 2004–2005 partial statement records are not original-paper authenticated")

    run()


def check_final():
    # Previous file: scripts/check_boshi_15pass_final_20261122.py
    """Final 15-pass source-page ledger QA for user-provided 938-page PDF.

    Scope: physical-page indexing, unique first-level TeX IDs, project master
    inclusions, resolved source/anonymous distinctions. This cannot certify
    math proofs, unseen original scans or a successful XeLaTeX compilation.
    """
    from pathlib import Path
    import re
    ROOT=Path(__file__).resolve().parents[1]
    DOCS=ROOT/"docs"
    BASE=ROOT/"exams/graduate-entrance-problems"
    BATCHES=[
     (2,64,126),(3,127,189),(4,190,252),(5,253,315),
     (6,316,378),(7,379,441),(8,442,504),(9,505,567),
     (10,568,630),(11,631,693),(12,694,756),
     (13,757,819),(14,820,882),(15,883,938)
    ]
    def run():
        ledger=(DOCS/"BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(encoding="utf8")
        assert "| 1/15 | 1–63 |" in ledger
        for num,start,end in BATCHES:
            filename=f"BOSHI_BATCH{num:02d}_{start:03d}_{end:03d}_PAGE_AUDIT.md"
            doc=_audit_segment(filename,encoding="utf8")
            for page in range(start,end+1):
                assert re.search(rf"^\| {page} \|",doc,re.M),(filename,page)
            assert f"| {num}/15 | {start}–{end} |" in ledger,filename
        assert sum(end-start+1 for _,start,end in BATCHES)+63==938
        assert "总项目3003" in ledger or "3003个" in ledger
        assert "博士家园1044" in ledger
        zju=(DOCS/"BOSHI_ZJU2007_ANALYSIS_IMAGE_RECOVERY_475_482.md").read_text(
            encoding="utf8")
        assert "第一至第八" not in zju or "2007" in zju
        main=(BASE/"main.tex").read_text(encoding="utf8")
        found=[]
        for file,nums in [
           ("forum-zju-2007-analysis-01-04.tex",range(1,5)),
           ("forum-zju-2007-analysis-05-08.tex",range(5,9))]:
            c=(BASE/file).read_text(encoding="utf8")
            ids=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",c)
            assert ids==[f"forum:zju:2007:analysis:{i}" for i in nums],file
            assert c.count(r"\begin{examsolution}")==4,file
            assert main.count(r"\input{graduate-entrance-problems/"+file+"}")==1,file
            found.extend(ids)
        assert len(found)==len(set(found))==8
        d12=_audit_segment("BOSHI_BATCH12_694_756_PAGE_AUDIT.md",encoding="utf8")
        assert "至少174个" in d12 and "北京大学2005数学分析" in d12
        d15=_audit_segment("BOSHI_BATCH15_883_938_PAGE_AUDIT.md",encoding="utf8")
        assert "2013" in d15 and "8、10、11" in d15
        print("PASS all 938 physical pages accounted for in 15 disjoint scheduled ranges")
        print("PASS 14 per-page audit tables, source ledger rows 1–15")
        print("PASS eight new original-numbered ZJU2007 source majors, Q/A and master includes")
        print("PASS old PKU2005 audit correction and USTC2013 final-five-page source attribution")
        print("WARN 79 anonymous source exercises not claimed as official school exam originals")
        print("WARN cannot certify all math arguments or compilation from this script alone")

    run()


def check_zju2007():
    # Preserved from scripts/check_boshi_zju2007_image_recovery_20261122.py
    """Source-fidelity checks for ZJU 2007 mathematics analysis third-party PDF image.

    Original PDF physical pages 475-482 contain exactly major labels 1..8;
    these are 8 first-level majors, not 13 individually numbered subproblems.
    This verifies TeX ID structure and source note, not an official exam stamp.
    """
    from pathlib import Path
    import re
    ROOT=Path(__file__).resolve().parents[1]
    BASE=ROOT/"exams/graduate-entrance-problems"
    ITEMS=[
     ("forum-zju-2007-analysis-01-04.tex",range(1,5)),
     ("forum-zju-2007-analysis-05-08.tex",range(5,9))
    ]
    def run():
        main=(BASE/"main.tex").read_text(encoding="utf-8")
        labels=[]
        for fn,nums in ITEMS:
            text=(BASE/fn).read_text(encoding="utf-8")
            found=re.findall(r"\\begin\{examproblem\}\{([^}]+)\}",text)
            expected=[f"forum:zju:2007:analysis:{j}" for j in nums]
            assert found==expected,(fn,found,expected)
            assert text.count(r"\begin{examproblem}")==4,fn
            assert text.count(r"\end{examproblem}")==4,fn
            assert text.count(r"\begin{examsolution}")==4,fn
            assert text.count(r"\end{examsolution}")==4,fn
            assert main.count(r"\input{graduate-entrance-problems/"+fn+"}")==1,fn
            assert "第三方" in text or "非官方" in text
            labels.extend(found)
        assert len(labels)==len(set(labels))==8
        f1=(BASE/ITEMS[0][0]).read_text(encoding="utf-8")
        f2=(BASE/ITEMS[1][0]).read_text(encoding="utf-8")
        assert r"\sup S=\frac32" in f1 and r"\inf S=-\frac32" in f1
        assert r"f'_+(-1)" in f2 and r"\lim_{x\to1^-}f'(x)" in f2
        assert r"\frac{n+1}{(b-a)^{n+1}}" in f2
        print("PASS ZJU2007 PDF images475–482: 8 verified source-major IDs and Q/A pairs")
        print("PASS master inclusion exactly once for both source TeX files")
        print("SOURCE STATUS: third-party written solutions, not authenticated university paper")

    run()


def check_zju2015():
    # Preserved from scripts/check_boshi_zju_2015_9source.py
    """ZJU 2015 algebra source-page audit: 9 original major numbers from PDF 518-519.

    Checks source-major IDs 1-9, pairings, one-time ElegantBook inclusions,
    and explicit warning of the malformed original #2/#5 and incomplete #10.
    This is structural QA, not official-paper authentication or PDF build proof.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    FILES = {
        "forum-zju-2015-algebra-01-05.tex": list(range(1, 6)),
        "forum-zju-2015-algebra-06-09.tex": list(range(6, 10)),
    }
    PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

    def check():
        all_ids = []
        main = (BASE / "main.tex").read_text(encoding="utf-8")
        for fn, numbers in FILES.items():
            src = (BASE / fn).read_text(encoding="utf-8")
            expected = [f"forum:zju:2015:algebra:{i}" for i in numbers]
            actual = PAT.findall(src)
            assert actual == expected, (fn, actual)
            for env in ("examproblem", "examsolution"):
                assert src.count(r"\begin{" + env + "}") == len(expected), (fn, env)
                assert src.count(r"\end{" + env + "}") == len(expected), (fn, env)
            assert main.count(r"\input{graduate-entrance-problems/" + fn + "}") == 1
            all_ids.extend(actual)
        assert len(set(all_ids)) == len(all_ids) == 9
        for path in BASE.glob("*.tex"):
            if path.name in FILES or path.name == "main.tex":
                continue
            assert set(PAT.findall(path.read_text(encoding="utf-8"))).isdisjoint(all_ids), path
        first = (BASE / "forum-zju-2015-algebra-01-05.tex").read_text(encoding="utf-8")
        second = (BASE / "forum-zju-2015-algebra-06-09.tex").read_text(encoding="utf-8")
        assert "反例" in first and "缺失前提" in first
        assert "第10题" in second and "暂不计数" in second
        ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
        assert "2971" in ledger and "1012" in ledger and "863" in ledger
        assert "2015" in (BASE / "SOURCE_GAPS.md").read_text(encoding="utf-8")
        print("PASS ZJU2015 9 sourced original-major numbers, 9 independent solution environments")
        print("PASS 2 unique main inputs, no historical ID collisions")
        print("PASS malformed #2/#5 marked, incomplete #10 not counted")
        print("NOTE source is a third-party PDF page, not authenticated official paper")

    check()


def check_nju2008():
    # Preserved from scripts/check_graduate_entrance_20261122_nju2008_layout.py
    """Prevent regression of 2008 Nanjing Univ. algebra multi-part question layout.

    The original examproblem environment must hold *all* subquestions.
    Answers must begin only in examsolution; a misplaced subquestion can
    otherwise print inside the answer box and make the book unusable as an exam.
    This structural test does NOT authenticate the source PDF or prove solutions.
    """
    from pathlib import Path
    import re

    ROOT = Path(__file__).resolve().parents[1]
    BASE = ROOT / "exams" / "graduate-entrance-problems"
    SOURCE = BASE / "forum-nju-2008-algebra.tex"
    MAIN = BASE / "main.tex"
    PAIR = re.compile(
        r"\\begin\{examproblem\}\{(?P<id>[^}]+)\}"
        r"(?P<question>.*?)\\end\{examproblem\}\s*"
        r"\\begin\{examsolution\}(?P<answer>.*?)\\end\{examsolution\}",
        re.S,
    )

    def check():
        data = SOURCE.read_text(encoding="utf-8")
        matches = list(PAIR.finditer(data))
        assert len(matches) == 3, "three original first-level exam problems expected"
        assert data.count(r"\begin{examproblem}") == 3
        assert data.count(r"\begin{examsolution}") == 3
        for n, match in enumerate(matches, start=1):
            assert match.group("id") == f"forum:nju:2008:algebra:{n}"
        for match in matches[1:]:
            question, answer = match.group("question"), match.group("answer")
            assert answer.strip().startswith("（1）"), "answer must start at part (1)"
            for part in range(1, 7):
                label = f"（{part}）"
                assert question.count(label) == 1, ("missing/misplaced question", part)
                assert answer.count(label) == 1, ("missing/misplaced answer", part)
            assert question.index("（6）") < len(question)
            assert answer.index("（6）") < len(answer)
        entry = r"\input{graduate-entrance-problems/forum-nju-2008-algebra.tex}"
        assert MAIN.read_text(encoding="utf-8").count(entry) == 1
        print("PASS NJU2008 algebra 3 first-level questions and 3 answers")
        print("PASS Q2/Q3 six complete subquestions each reside in question box")
        print("PASS one ElegantBook input; no source ID or count was added")

    check()


CHECKS = {
    "01": check_batch01,
    "02": check_batch02,
    "03": check_batch03,
    "04": check_batch04,
    "05": check_batch05,
    "06": check_batch06,
    "07": check_batch07,
    "08": check_batch08,
    "09": check_batch09,
    "10": check_batch10,
    "final": check_final,
    "zju2007": check_zju2007,
    "zju2015": check_zju2015,
    "nju2008": check_nju2008,
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true")
    group.add_argument("--batch", choices=sorted(CHECKS))
    args = parser.parse_args()
    selected = sorted(CHECKS) if args.all else [args.batch]
    for key in selected:
        print(f"--- Boshi QA {key} ---")
        CHECKS[key]()
    print(f"PASS: {len(selected)} Boshi archived source checks.")

if __name__ == "__main__":
    main()
