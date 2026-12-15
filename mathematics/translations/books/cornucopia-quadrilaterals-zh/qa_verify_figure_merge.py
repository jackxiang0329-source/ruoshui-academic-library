#!/usr/bin/env python3
"""Check exact Git blob preservation and TeX input wiring after figure consolidation."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "qa_figure_merge_manifest.json"


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def verify() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    deleted = set()
    for group in manifest["groups"]:
        target = ROOT / group["target"]
        if not target.is_file():
            raise AssertionError(f"Missing consolidated TeX: {target}")
        data = target.read_bytes()
        cursor = 0
        for source in group["sources"]:
            name = source["path"]
            begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
            end = f"% END ORIGINAL: {name}\n".encode("utf-8")
            if data.count(begin) != 1 or data.count(end) != 1:
                raise AssertionError(f"Duplicate or missing provenance markers: {name}")
            first = data.find(begin, cursor)
            if first < cursor:
                raise AssertionError(f"Original source order changed: {name}")
            start = first + len(begin)
            stop = data.find(end, start)
            if stop < 0:
                raise AssertionError(f"No end marker: {name}")
            payload = data[start:stop]
            actual = git_blob_sha(payload)
            if actual != source["git_blob_sha"]:
                raise AssertionError(f"Original TeX changed: {name}: {actual}")
            cursor = stop + len(end)
            if name != group["target"]:
                if (ROOT / name).exists():
                    raise AssertionError(f"Redundant source still present: {name}")
                deleted.add(name)

    # Consolidated on-main Figure 1 definitions: verify the retired aggregate
    # itself, plus the two historical source blobs within it, remain byte-exact.
    for retired in manifest.get("retired_consolidated_sources", []):
        target = ROOT / retired["target"]
        data = target.read_bytes()
        begin = retired["begin"].encode("utf-8")
        end = retired["end"].encode("utf-8")
        if data.count(begin) != 1 or data.count(end) != 1:
            raise AssertionError(f"Missing aggregate provenance: {retired['path']}")
        start = data.index(begin) + len(begin)
        stop = data.index(end, start)
        if git_blob_sha(data[start:stop]) != retired["git_blob_sha"]:
            raise AssertionError(f"Retired aggregate changed: {retired['path']}")
        if (ROOT / retired["path"]).exists():
            raise AssertionError(f"Retired TeX still present: {retired['path']}")
        deleted.add(retired["path"])
    chapter1 = (ROOT / "chapters/ch01.tex").read_text(encoding="utf-8")
    chapter1_figure = (ROOT / "figures/ch01-diagrams.tex").read_text(encoding="utf-8")
    if r"\input{figures/ch01-details.tex}" in chapter1:
        raise AssertionError("Chapter 1 still loads the retired figure source")
    definitions = re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}",
                             chapter1_figure)
    used = set(re.findall(r"\\quad[A-Z][A-Za-z]+", chapter1))
    if len(definitions) != len(set(definitions)) or not used.issubset(set(definitions)):
        raise AssertionError("Chapter 1 duplicated or unresolved TikZ macros")

    for driver, expected in manifest["drivers"].items():
        text = (ROOT / driver).read_text(encoding="utf-8")
        active = re.findall(r"(?m)^[ \t]*\\input\s*\{([^}]+)\}", text)
        for target in expected:
            if active.count(target) != 1:
                raise AssertionError(f"{driver}: required input not unique: {target}")
        for old in deleted:
            if old in active:
                raise AssertionError(f"{driver}: dangling input to deleted TeX: {old}")

    # Verify recovered chapter fragments were inserted as 15 numbered challenges.
    chapter = (ROOT / "chapters/ch02.tex").read_text(encoding="utf-8")
    figures = (ROOT / "figures/ch02-diagrams.tex").read_text(encoding="utf-8")
    assert chapter.count(r"\section{旁切四边形与厄克特定理}") == 1
    assert chapter.count(r"\section{挑战题}") == 1
    assert chapter.count(r"\input{figures/ch02-diagrams.tex}") == 1
    counts = (("1-8", 8), ("9-13", 5), ("14", 1), ("15", 1))
    for suffix, expected in counts:
        name = f"chapters/ch02-s10-challenges-{suffix}.tex"
        start = chapter.split(f"% BEGIN ORIGINAL: {name}\n", 1)[1]
        body = start.split(f"% END ORIGINAL: {name}\n", 1)[0]
        assert len(re.findall(r"(?m)^\\item(?:\s|$)", body)) == expected, name
    for name in ("ExtangentialDiagram", "UrquhartDiagram",
                 "ChallengePentagonDiagram", "ChallengeHeptagonDiagram"):
        assert figures.count(r"\newcommand{\quad" + name + "}") == 1, name
    assert r"\ref{thm:bicentric-formulas}" in chapter
    labels = re.findall(r"\\label\{([^}]+)\}", chapter)
    assert len(labels) == len(set(labels)), "Duplicate Chapter 2 label"


    # Unwind every PR #5 Chapter 3 inline source to the original 23-input driver.
    chapter3_group = next(g for g in manifest["groups"]
                          if g["target"] == "chapters/ch03.tex")
    original_driver = (ROOT / "chapters/ch03.tex").read_bytes()
    chapter3 = original_driver.decode("utf-8")
    assert chapter3.count(r"\chapter{四边形的对角线}") == 1
    assert chapter3.count(r"\section{挑战题}") == 1
    assert len(re.findall(r"\\section\{", chapter3)) == 8
    assert not re.search(r"(?m)^\\input\{", chapter3)
    tags = re.findall(r"\\label\{([^}]+)\}", chapter3)
    assert len(tags) == len(set(tags)), "Chapter 3 duplicate label"
    for item in chapter3_group["sources"]:
        name = item["path"]
        begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
        end = f"% END ORIGINAL: {name}\n".encode("utf-8")
        start = original_driver.index(begin)
        stop = original_driver.index(end, start + len(begin)) + len(end)
        if name == chapter3_group["auxiliary_source"]:
            # This extra figure was loaded by PR #5 main.tex, outside the driver.
            replacement = b""
        else:
            replacement = f"\\input{{{name}}}\n".encode("utf-8")
        original_driver = original_driver[:start] + replacement + original_driver[stop:]
    # The PR #5 extra rhombic-solids figure must be defined, not just archived.
    defined = set(re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}", chapter3))
    used = set(re.findall(r"\\quad[A-Z][A-Za-z]+", chapter3))
    assert used.issubset(defined), ("Undefined Chapter 3 diagrams", used-defined)
    expected = chapter3_group["driver_git_blob_sha"]
    assert git_blob_sha(original_driver) == expected, "PR #5 driver changed"


    # Recover old PR #5 Chapter 4/5 drivers byte-exactly from nine inline pieces.
    restored_chapters = []
    for chapter_no, expected_sections in ((4, 8), (5, 6)):
        path = f"chapters/ch{chapter_no:02d}.tex"
        group = next(g for g in manifest["groups"] if g["target"] == path)
        payload = (ROOT / path).read_bytes()
        reader_text = payload.decode("utf-8")
        assert reader_text.count(r"\chapter{") == 1, path
        assert len(re.findall(r"\\section\{", reader_text)) == expected_sections, path
        assert not re.search(r"(?m)^\s*\\input\{", reader_text), path
        ids = re.findall(r"\\label\{([^}]+)\}", reader_text)
        assert len(ids) == len(set(ids)), (path, "duplicate labels")
        driver = payload
        for source in group["sources"]:
            name = source["path"]
            begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
            end = f"% END ORIGINAL: {name}\n".encode("utf-8")
            start = driver.index(begin)
            stop = driver.index(end, start+len(begin)) + len(end)
            driver = driver[:start] + f"\\input{{{name}}}\n".encode() + driver[stop:]
        assert git_blob_sha(driver) == group["driver_git_blob_sha"], path
        restored_chapters.append(reader_text)
    both = "\n".join(restored_chapters)
    used = set(re.findall(r"\\quad[A-Z][A-Za-z]+", both))
    defined = set(re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}", both))
    assert used.issubset(defined), ("Chapter 4/5 missing diagram definitions", used-defined)
    assert len(re.findall(r"\\chapter\{", both)) == 2


    # PR #5 Chapters 6/7 retain exactly one nested figure input per chapter.
    for chapter_no, nsections in ((6, 6), (7, 8)):
        path = f"chapters/ch{chapter_no:02d}.tex"
        group = next(g for g in manifest["groups"] if g["target"] == path)
        content = (ROOT / path).read_bytes()
        chapter_text = content.decode("utf-8")
        assert chapter_text.count(r"\chapter{") == 1, path
        assert len(re.findall(r"\\section\{", chapter_text)) == nsections, path
        labels = re.findall(r"\\label\{([^}]+)\}", chapter_text)
        assert len(labels) == len(set(labels)), (path, "duplicate labels")
        driver = content
        for source in group["sources"]:
            name = source["path"]
            begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
            end = f"% END ORIGINAL: {name}\n".encode("utf-8")
            first = driver.index(begin)
            last = driver.index(end, first+len(begin)) + len(end)
            driver = driver[:first] + f"\\input{{{name}}}\n".encode() + driver[last:]
        assert git_blob_sha(driver) == group["driver_git_blob_sha"], path
        dependencies = [x for x in manifest["standalone_source_dependencies"]
                        if x["required_by"] == path]
        assert len(dependencies) == 1, path
        dep = dependencies[0]
        figure = (ROOT / dep["path"]).read_bytes()
        assert git_blob_sha(figure) == dep["git_blob_sha"], dep["path"]
        assert chapter_text.count(r"\input{" + dep["path"] + "}") == 1, path
        definitions = set(re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}",
                                     chapter_text + figure.decode("utf-8")))
        uses = set(re.findall(r"\\quad[A-Z][A-Za-z]+", chapter_text))
        assert uses.issubset(definitions), (path, "missing figures", uses-definitions)



    # Regression: a past chapter-11 merge corrupted the four-column
    # polite-number table by inserting a deleted file input inside a math cell.
    ch11 = (ROOT / "chapters/ch11.tex").read_text(encoding="utf-8")
    assert r"\input{chapters/ch11-s4.tex}" not in ch11
    assert "15&7+8；4+5+6；$1+\\cdots+5    # Reversibly restore all four PR #5 Chapters 8–11 old input drivers.31&15+16\\\\" in ch11
    # All formerly split original sources must still match their Git SHA;
    # the common manifest loop above checks this independently of drivers.
    for path in [ROOT / "main.tex", *(ROOT / "chapters").glob("*.tex")]:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            visible = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
            for hit in re.finditer(r"\\input\{([^}]+)\}", visible):
                target = ROOT / hit.group(1)
                if not target.suffix:
                    target = target.with_suffix(".tex")
                assert target.is_file(), (str(path), lineno, hit.group(1))

    # Reversibly restore all four PR #5 Chapters 8–11 old input drivers.
    # Every original source blob is already independently checked above.
    for chapter_no, sections in ((8, 7), (9, 7), (10, 6), (11, 5)):
        name = f"chapters/ch{chapter_no:02d}.tex"
        group = next(g for g in manifest["groups"] if g["target"] == name)
        chapter = (ROOT / name).read_bytes()
        source = chapter.decode("utf-8")
        assert source.count(r"\chapter{") == 1, name
        assert len(re.findall(r"\\section\{", source)) == sections, name
        assert not re.search(r"(?m)^\s*\\input\{", source), name
        labels = re.findall(r"\\label\{([^}]+)\}", source)
        assert len(labels) == len(set(labels)), (name, "duplicate label")
        defs = re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}", source)
        assert len(defs) == len(set(defs)), (name, "duplicate figure macro")
        used = set(re.findall(r"\\quad[A-Z][A-Za-z]+", source))
        assert used.issubset(set(defs)), (name, "missing figure", used-set(defs))
        restored = chapter
        for item in group["sources"]:
            old_name = item["path"]
            first = f"% BEGIN ORIGINAL: {old_name}\n".encode("utf-8")
            last = f"% END ORIGINAL: {old_name}\n".encode("utf-8")
            start = restored.index(first)
            stop = restored.index(last, start+len(first)) + len(last)
            restored = (restored[:start] + f"\\input{{{old_name}}}\n".encode("utf-8")
                        + restored[stop:])
        assert git_blob_sha(restored) == group["driver_git_blob_sha"], name


    # Reconstruct the PR #5 bibliography and original-print-page index drivers.
    for name, count in (("chapters/bibliography.tex", 3),
                        ("chapters/index.tex", 4)):
        group = next(g for g in manifest["groups"] if g["target"] == name)
        assert len(group["sources"]) == count, name
        content = (ROOT / name).read_bytes()
        assert not re.search(rb"(?m)^\s*\\input\{", content), name
        restored = content
        for item in group["sources"]:
            old_name = item["path"]
            begin = f"% BEGIN ORIGINAL: {old_name}\n".encode("utf-8")
            end = f"% END ORIGINAL: {old_name}\n".encode("utf-8")
            first = restored.index(begin)
            last = restored.index(end, first+len(begin)) + len(end)
            restored = (restored[:first] + f"\\input{{{old_name}}}\n".encode()
                        + restored[last:])
        assert git_blob_sha(restored) == group["driver_git_blob_sha"], name
    for item in manifest["standalone_endmatter_sources"]:
        filename = item["path"]
        assert git_blob_sha((ROOT / filename).read_bytes()) == item["git_blob_sha"], filename
    entry = (ROOT / "main.tex").read_text(encoding="utf-8")
    assert entry.count(r"\usepackage{url,xurl}") == 1
    assert entry.find(r"\input{chapters/ch11.tex}") < entry.find(
        r"\input{chapters/appendix-glossary.tex}")
    assert entry.find(r"\input{chapters/credits-permissions.tex}") < entry.find(
        r"\input{chapters/bibliography.tex}") < entry.find(
        r"\input{chapters/index.tex}") < entry.find(
        r"\input{chapters/back-cover-note.tex}")


    # Restore all 27 PR #5 challenge-solution TeX fragments from one file.
    solutions_group = next(g for g in manifest["groups"]
                           if g["target"] == "chapters/solutions.tex")
    assert len(solutions_group["sources"]) == 27
    data = (ROOT / "chapters/solutions.tex").read_bytes()
    original = data.decode("utf-8")
    recovered = data
    for item in solutions_group["sources"]:
        name = item["path"]
        begin = f"% BEGIN ORIGINAL: {name}\n".encode("utf-8")
        end = f"% END ORIGINAL: {name}\n".encode("utf-8")
        start = recovered.index(begin)
        stop = recovered.index(end, start+len(begin)) + len(end)
        recovered = (recovered[:start]
                     + f"\\input{{{name}}}\n".encode("utf-8")
                     + recovered[stop:])
    assert git_blob_sha(recovered) == solutions_group["driver_git_blob_sha"]
    dep = next(item for item in manifest["standalone_source_dependencies"]
               if item["required_by"] == "chapters/solutions.tex")
    assert git_blob_sha((ROOT / dep["path"]).read_bytes()) == dep["git_blob_sha"]
    assert original.count(r"\input{" + dep["path"] + "}") == 1
    assert re.findall(r"(?m)^\s*\\input\{([^}]+)\}", original) == [dep["path"]]
    defined = re.findall(r"\\newcommand\{(\\quad[A-Z][A-Za-z]+)\}",
                         original + (ROOT / dep["path"]).read_text(encoding="utf-8"))
    used = set(re.findall(r"\\quad[A-Z][A-Za-z]+", original))
    assert len(defined) == len(set(defined)), "Duplicate solutions TikZ macro"
    assert used.issubset(set(defined)), ("Missing solution diagrams", used-set(defined))
    book_main = (ROOT / "main.tex").read_text(encoding="utf-8")
    assert book_main.find(r"\input{chapters/ch11.tex}") < book_main.find(
        r"\input{chapters/solutions.tex}") < book_main.find(
        r"\input{chapters/appendix-glossary.tex}")

    print(f"OK: {sum(len(g['sources']) for g in manifest['groups'])} original TeX blobs unchanged, "
          f"{len(deleted)} redundant sources absent, drivers rewired; 15 original Chapter 2 challenges checked, Ch4–7 old drivers recovered with standalone TikZ SHA checks.")


if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
