#!/usr/bin/env python3
"""Source-static editorial hygiene checks for Mathematical Tapas.

PASS does not certify full-book TeX compilation, mathematical correctness,
source copyright clearance or print-production acceptance.
"""
from __future__ import annotations
import re
import sys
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

def main() -> int:
    errors = []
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
    if len(boxed_sources) != 59:
        errors.append(f"layout: expected 59 framed input modules; got {len(boxed_sources)}")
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
        "volume2-problems-096-104.tex": "二星题",
        "volume2-problems-183-195.tex": "三星题",
        "volume2-problems-220-230.tex": "开放问题",
    }
    for name, title in chapter_breaks.items():
        s = reader_text(CHAPTERS / name)
        if not re.search(
            r"\\TapaCloseBox\s*\\chapter\{" + re.escape(title) + r"\}", s
        ):
            errors.append(f"layout: missing box closure before {title}")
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
    print(f"PASS: {len(chapter_files)} chapter files: no banned editorial "
          f"phrases or terminology variants; first volume 333 problems, "
          f"second volume 230 items; centered 45-degree watermark")
    print("Scope: static text/structure only; full mathematical, PDF, rights "
          "and print acceptance require separate examination.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
