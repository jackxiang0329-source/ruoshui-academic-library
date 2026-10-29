#!/usr/bin/env python3
"""Source-static editorial hygiene checks for Mathematical Tapas.

PASS does not certify full-book TeX compilation, mathematical correctness,
source copyright clearance or print-production acceptance.
"""
from __future__ import annotations
import re
import sys
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"
DRAFT = re.compile(
    r"TODO|FIXME|"
    r"草稿|初稿|占位(?:文本|符)|"
    r"待核验|待补(?:译|写|证|充)?|"
    r"旧质检|历史质检|质检误判|"
    r"质检记录|质检台账|"
    r"旧中文初译|中文初译|"
    r"本轮(?:质检|审校|检查)|"
    r"此(?:次|轮)补齐|"
    r"先前(?:译稿|质检)|"
    r"后续(?:再|补|修订)"
)
TERM_VARIANTS = re.compile(
    r"巴拿赫空间|希尔伯特空间|柯西列|"
    r"黑塞矩阵|傅里叶变换|正半定|"
    r"Banach空间|Hilbert空间|Cauchy列|"
    r"Hessian矩阵|Fourier变换|Frobenius内积"
)

def reader_text(path: Path) -> str:
    """Remove unescaped TeX comments; retain escaped percent characters."""
    lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = re.split(r"(?<!\\)%", raw, maxsplit=1)[0]
        lines.append(line)
    return "\n".join(lines)

def expanded_text(path: Path, ancestors: tuple[Path, ...] = ()) -> str:
    """Resolve nested TeX inputs to count all displayed problem macros."""
    if path in ancestors:
        raise ValueError(f"circular input: {path}")
    s = reader_text(path)
    return re.sub(
        r"\\(?:input|TapaInput)\{([^}]+)\}",
        lambda m: expanded_text(ROOT / m.group(1), ancestors + (path,)),
        s,
    )

def check_merged_source_shas(errors: list[str]) -> None:
    r"""Rebuild and hash every archived source segment inside merged TeX files.

    The seven proofs later inlined into Volume II are converted back to their
    original \input lines before hashing; their own original blob SHAs are
    checked independently by check_embedded_source_shas.
    """
    merged_files = {
        "volume1-problems-001-074.tex": 3,
        "volume1-problems-075-148.tex": 4,
        "volume1-problems-149-222.tex": 4,
        "volume1-problems-223-296.tex": 4,
        "volume1-problems-297-333.tex": 2,
        "volume1-original-hints-001-332.tex": 8,
        "volume1-original-answers-001-148.tex": 5,
        "volume1-original-answers-149-257.tex": 5,
        "volume1-original-answers-258-333.tex": 5,
        "volume2-problems-001-039.tex": 3,
        "volume2-problems-040-078.tex": 3,
        "volume2-problems-079-095.tex": 2,
        "volume2-problems-096-130.tex": 3,
        "volume2-problems-131-182.tex": 4,
        "volume2-problems-183-208.tex": 2,
    }
    start_re = re.compile(
        r"(?m)^% === MERGED SOURCE BEGIN: ([\w.-]+\.tex) "
        r"\| original git-blob ([a-f0-9]{40}) ===\n"
    )
    end_re = re.compile(
        r"(?m)^% === MERGED SOURCE END: ([\w.-]+\.tex) ===$"
    )
    inline_re = re.compile(
        r"(?ms)^% --- BEGIN EMBEDDED SOURCE ([\w.-]+\.tex) ---\n"
        r"% Legacy Git blob SHA: [a-f0-9]{40}\n"
        r".*?^% --- END EMBEDDED SOURCE \1 ---$"
    )
    seen = set()
    total = 0
    restored_inputs = 0
    for file_name, count in merged_files.items():
        source = (CHAPTERS / file_name).read_text(encoding="utf-8")
        starts = list(start_re.finditer(source))
        ends = list(end_re.finditer(source))
        if len(starts) != count or len(ends) != count:
            errors.append(
                f"{file_name}: merged boundaries {len(starts)}/{len(ends)}, "
                f"expected {count}/{count}"
            )
            continue
        outside = [source[:starts[0].start()]]
        for index, (begin, finish) in enumerate(zip(starts, ends)):
            old_name, expected_sha = begin.groups()
            if (old_name in seen or old_name != finish.group(1)
                    or finish.start() < begin.end()
                    or (index + 1 < count
                        and finish.end() >= starts[index + 1].start())):
                errors.append(f"{file_name}: mismatched/overlapping old source {old_name}")
                continue
            seen.add(old_name)
            segment = source[begin.end():finish.start()]
            original, replacements = inline_re.subn(
                lambda match: r"\input{chapters/" + match.group(1) + "}",
                segment,
            )
            if ("% --- BEGIN EMBEDDED SOURCE " in original
                    or "% --- END EMBEDDED SOURCE " in original):
                errors.append(f"{file_name}: unpaired embedded source inside {old_name}")
                continue
            restored_inputs += replacements
            data = original.encode("utf-8")
            actual_sha = hashlib.sha1(
                b"blob " + str(len(data)).encode("ascii") + b"\0" + data
            ).hexdigest()
            if actual_sha != expected_sha:
                errors.append(
                    f"{file_name}: archived Git blob {old_name} changed: "
                    f"expected {expected_sha}, got {actual_sha}"
                )
            if (CHAPTERS / old_name).exists():
                errors.append(f"{file_name}: obsolete split source remains: {old_name}")
            total += 1
            next_begin = starts[index + 1].start() if index + 1 < count else len(source)
            outside.append(source[finish.end():next_begin])
        for block in outside:
            for line in block.splitlines():
                if (line.strip() and not line.lstrip().startswith("%")
                        and line.strip() != r"\TapaCloseBox"):
                    errors.append(f"{file_name}: untracked TeX outside archived markers")
                    break
    if total != 57 or len(seen) != 57 or restored_inputs != 7:
        errors.append(
            f"archival coverage: {total}/57 segments, "
            f"{len(seen)}/57 unique names, {restored_inputs}/7 restored inputs"
        )


def check_embedded_source_shas(errors: list[str]) -> None:
    """Guard original TeX bytes, relative order and provenance after inlining.

    Original Git blobs are preserved by SHA and by per-source markers.
    The sha1 checksum follows Git's own blob hashing convention.
    """
    embedded = {
        "volume2-original-frontmatter.tex": [
            "volume2-original-imprint.tex",
            "volume2-original-foreword.tex",
            "volume2-original-notations.tex",
            "volume2-original-classification.tex",
        ],
        "volume2-problems-183-208.tex": [
            f"volume2-supplement-{i}.tex" for i in range(192, 199)
        ],
        "volume2-problems-209-219.tex": [
            "volume2-original-answer-210.tex",
            "volume2-original-answer-219.tex",
        ],
        "volume2-problems-220-230.tex": [
            f"volume2-original-answer-{i}.tex" for i in (220, 221, 222)
        ],
    }
    for parent, original_files in embedded.items():
        source = (CHAPTERS / parent).read_text(encoding="utf-8")
        starts = re.findall(
            r"(?m)^% --- BEGIN EMBEDDED SOURCE ([^\n]+) ---$", source)
        ends = re.findall(
            r"(?m)^% --- END EMBEDDED SOURCE ([^\n]+) ---$", source)
        if starts != ends or starts != original_files:
            errors.append(
                f"{parent}: embedded source marker sequence {starts}/{ends} "
                f"does not match {original_files}"
            )
            continue
        for old_name in original_files:
            pattern = (
                r"(?ms)^% --- BEGIN EMBEDDED SOURCE " + re.escape(old_name)
                + r" ---\n% Legacy Git blob SHA: ([a-f0-9]{40})\n(.*?)"
                + r"^% --- END EMBEDDED SOURCE " + re.escape(old_name)
                + r" ---$"
            )
            found = re.findall(pattern, source)
            if len(found) != 1:
                errors.append(f"{parent}: missing/duplicate original {old_name}")
                continue
            recorded, old_text = found[0]
            original_bytes = old_text.encode("utf-8")
            computed = hashlib.sha1(
                b"blob " + str(len(original_bytes)).encode("ascii")
                + b"\0" + original_bytes
            ).hexdigest()
            if computed != recorded:
                errors.append(
                    f"{parent}: old Git blob SHA mismatch for {old_name}: "
                    f"expected {recorded}, computed {computed}"
                )
            if (CHAPTERS / old_name).exists():
                errors.append(f"{parent}: stale standalone source {old_name}")
            if r"\input{chapters/" + old_name + "}" in source:
                errors.append(f"{parent}: stale nested input {old_name}")

    # The three still-independent proofs are used directly by TeX smoke tests.
    retained = (
        "volume2-supplement-202-strict.tex",
        "volume2-supplement-205-part5.tex",
        "volume2-supplement-207-cauchy.tex",
    )
    for name in retained:
        if not (CHAPTERS / name).is_file():
            errors.append(f"missing independent smoke-test proof: {name}")



def check_historical_markdown_archive(errors: list[str]) -> None:
    """Restore the historical Git blobs from the one Markdown QA archive."""
    path = ROOT / "qa" / "historical-qa-archives.md"
    if not path.is_file():
        errors.append("missing historical-qa-archives.md")
        return
    raw = path.read_bytes()
    sources = (
        ("coverage-audits.md", "771e54c3df0ac8a544c04a94f83cb69694534b55", 47097, 47157),
        ("round-audits.md", "f98d2f596506a73ff42c87d175daf7b1dd02db90", 102857, 102857),
        ("runner-audits.md", "97f24f2b20af9344dae93f4c5ca1014c9ec2b92c", 10171, 10171),
        ("errata-review-summary.md", "4ab9c12b715c928e62ef1714dd1ac861f2bb66b7", 1613, 1613),
    )
    if (raw.count(b"<!-- QA_ARCHIVE_BEGIN ") != len(sources)
            or raw.count(b"<!-- QA_ARCHIVE_END ") != len(sources)):
        errors.append("historical Markdown archive: wrong number of boundaries")
    cursor = 0
    for name, expected_sha, original_size, stored_size in sources:
        begin = (
            f"<!-- QA_ARCHIVE_BEGIN name={name} sha={expected_sha} "
            f"old_bytes={original_size} stored_bytes={stored_size} -->\n"
        ).encode("utf-8")
        i = raw.find(begin, cursor)
        if i == -1:
            errors.append(f"historical Markdown archive: missing or unordered {name}")
            continue
        j = i + len(begin)
        stored = raw[j:j + stored_size]
        end = f"\n<!-- QA_ARCHIVE_END name={name} -->".encode("utf-8")
        if raw[j + stored_size:j + stored_size + len(end)] != end:
            errors.append(f"historical Markdown archive: bad end marker for {name}")
            continue
        if name == "coverage-audits.md":
            newer = b"historical-qa-archives.md#answers-strict-qa-six-rounds"
            older = b"round-audits.md#answers-strict-qa-six-rounds"
            if stored.count(newer) != 6 or older in stored:
                errors.append(f"{name}: expected exactly six reversible link edits")
            restored = stored.replace(newer, older)
        else:
            restored = stored
        if len(restored) != original_size:
            errors.append(f"{name}: original byte count mismatch")
        sha = hashlib.sha1(
            b"blob " + str(len(restored)).encode("ascii") + b"\0" + restored
        ).hexdigest()
        if sha != expected_sha:
            errors.append(f"{name}: recovered Git blob SHA mismatch, got {sha}")
        if (ROOT / "qa" / name).exists():
            errors.append(f"{name}: obsolete physical Markdown file not removed")
        cursor = j + stored_size + len(end)

def main() -> int:
    errors = []
    check_merged_source_shas(errors)
    check_embedded_source_shas(errors)
    check_historical_markdown_archive(errors)
    main_tex = (ROOT / "main.tex").read_text(encoding="utf-8")
    cover_tex = (ROOT / "cover-design.tex").read_text(encoding="utf-8")
    if "公众号：三千弱水杂谈" not in main_tex:
        errors.append("main.tex: exact requested watermark is absent")
    if not re.search(r"\\rotatebox\s*\{\s*45\s*\}", main_tex):
        errors.append("main.tex: 45-degree rotation is absent")
    if "\\AtPageCenter" not in main_tex or "\\AddToShipoutPictureBG" not in main_tex:
        errors.append("main.tex: centered background watermark is not enabled")
    if "\\input{cover-design.tex}" not in main_tex:
        errors.append("main.tex: cover not included")
    if not re.search(r"\\begin\{titlepage\}", cover_tex):
        errors.append("cover-design.tex: no titlepage environment")

    body = main_tex.split(r"\begin{document}", 1)[-1]
    inputs = re.findall(r"\\(?:input|TapaInput)\{([^}]+)\}", body)
    boxed_sources = re.findall(r"\\TapaInput\{(chapters/[^}]+)\}", body)
    if len(boxed_sources) != 18:
        errors.append(f"layout: expected 18 framed input modules; got {len(boxed_sources)}")
    for macro in ("TapaBeginEntry", "TapaCloseBox", "TapaSectionLabel"):
        if "\\" + macro not in main_tex:
            errors.append(f"layout: missing {macro} macro")
    # Match the native ElegantBook 4.7 fancy theorem visual grammar.
    expected_elegant_frame = (
        "attach boxed title to top left",
        "varwidth boxed title",
        "boxrule=0.45pt",
        "breakable",
        "colbacktitle=#3",
        "colframe=#3!58",
    )
    for marker in expected_elegant_frame:
        if marker not in main_tex:
            errors.append(f"layout: ElegantBook-inspired box option missing: {marker}")
    if "frame hidden" in main_tex or "borderline west" in main_tex:
        errors.append("layout: obsolete open-rule style found; full gentle frames required")
    chapter_breaks = {
        "volume2-problems-096-130.tex": "二星题",
        "volume2-problems-183-208.tex": "三星题",
        "volume2-problems-220-230.tex": "开放问题",
    }
    for name, title in chapter_breaks.items():
        s = reader_text(CHAPTERS / name)
        if not re.search(
            r"\\TapaCloseBox\s*\\chapter\{" + re.escape(title) + r"\}", s
        ):
            errors.append(f"layout: missing box closure before {title}")
    # Regression gate for the six merged Volume-II files: check archival boundaries
    # and exact frame closure count, including the original star-chapter boundaries.
    second_volume_compacted = {
        "volume2-problems-001-039.tex": (3, 2),
        "volume2-problems-040-078.tex": (3, 2),
        "volume2-problems-079-095.tex": (2, 1),
        "volume2-problems-096-130.tex": (3, 3),
        "volume2-problems-131-182.tex": (4, 3),
        "volume2-problems-183-208.tex": (2, 2),
    }
    for name, (parts, expected_closures) in second_volume_compacted.items():
        source = (CHAPTERS / name).read_text(encoding="utf-8")
        starts = source.count("% === MERGED SOURCE BEGIN: ")
        ends = source.count("% === MERGED SOURCE END: ")
        closures = len(re.findall(r"(?m)^\\TapaCloseBox$", source))
        if (starts, ends, closures) != (parts, parts, expected_closures):
            errors.append(f"volume2: merged boundaries/closures wrong in {name}: "
                          f"{starts}/{ends}/{closures}, expected "
                          f"{parts}/{parts}/{expected_closures}")
    for path in inputs:
        if not (ROOT / path).is_file():
            errors.append(f"main.tex: missing input {path}")

    chapter_files = sorted(CHAPTERS.glob("*.tex"))
    for chapter in chapter_files:
        s = reader_text(chapter)
        for label, pattern in [("draft phrase", DRAFT), ("terminology", TERM_VARIANTS)]:
            for m in pattern.finditer(s):
                lineno = s.count("\n", 0, m.start()) + 1
                errors.append(f"{chapter.name}:{lineno}: {label} {m.group(0)!r}")

    for volume, upper in ((1, 333), (2, 230)):
        files = [ROOT / name for name in inputs
                 if re.fullmatch(fr"chapters/volume{volume}-problems-[0-9-]+\.tex", name)]
        numbers = []
        for file in files:
            numbers += [int(n) for n in re.findall(
                r"\\tapaproblem\{(\d+)", expanded_text(file))]
        missing = sorted(set(range(1, upper+1)) - set(numbers))
        doubled = sorted(n for n in set(numbers) if numbers.count(n) > 1)
        extra = sorted(set(numbers) - set(range(1, upper+1)))
        if missing or doubled or extra or len(numbers) != upper:
            errors.append(f"volume {volume}: count={len(numbers)}, "
                          f"missing={missing}, duplicate={doubled}, extra={extra}")

    if errors:
        print("\n".join("FAIL: " + issue for issue in errors))
        return 1
    print("PASS: 57/57 historical merged TeX Git blobs, 7/7 restored nested inputs")
    print(f"PASS: {len(chapter_files)} chapter files: no banned editorial "
          f"phrases or terminology variants; first volume 333 problems, "
          f"second volume 230 items; centered 45-degree watermark")
    print("Scope: static text/structure only; full mathematical, PDF, rights "
          "and print acceptance require separate examination.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
