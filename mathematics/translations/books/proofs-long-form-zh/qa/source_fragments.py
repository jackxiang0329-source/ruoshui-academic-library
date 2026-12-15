#!/usr/bin/env python3
"""Recover exact pre-merge TeX sections for page-level mathematics QA."""
from pathlib import Path
import re

BOOK = Path(__file__).resolve().parent.parent
SEGMENTS = {
    "ch09.tex": ["ch09-1.tex","ch09-2.tex","ch09-3.tex","ch09-exercises-1.tex","ch09-exercises-2.tex","ch09-group-1.tex","ch09-group-2.tex"],
    "ch03.tex": ["ch03-1.tex","ch03-2.tex","ch03-3.tex","ch03-exercises.tex"],
    "ch04.tex": ["ch04-1.tex","ch04-2.tex","ch04-3.tex","ch04-4.tex","ch04-tips.tex","ch04-exercises.tex"],
    "ch01.tex": ["ch01-1.tex", "ch01-exercises.tex"],
    "ch02.tex": ["ch02-1.tex", "ch02-3.tex", "ch02-exercises.tex"],
    "ch05.tex": ["ch05-1.tex", "ch05-2.tex", "ch05-3.tex",
                 "ch05-4.tex", "ch05-5.tex", "ch05-tips.tex",
                 "ch05-exercises-1.tex", "ch05-exercises-2.tex"],
    "ch06.tex": ["ch06-1.tex", "ch06-2.tex", "ch06-3.tex",
                 "ch06-tips.tex", "ch06-exercises.tex"],
    "ch07.tex": ["ch07-1.tex", "ch07-2.tex", "ch07-3.tex",
                 "ch07-4.tex", "ch07-5.tex", "ch07-tips.tex",
                 "ch07-exercises.tex", "ch07-game-1.tex", "ch07-game-2.tex"],
}


def original_text(name: str) -> str:
    """Read a legacy section without silently accepting wrong neighbours."""
    original = BOOK / "chapters" / name
    if original.is_file():
        return original.read_text(encoding="utf-8")
    for canonical, fragments in SEGMENTS.items():
        if name not in fragments:
            continue
        source = (BOOK / "chapters" / canonical).read_text(encoding="utf-8")
        markers = list(re.finditer(
            r"(?m)^% --- 原分节：(ch\d\d-[^\n]+[.]tex) ---$", source
        ))
        assert [m.group(1) for m in markers] == fragments, canonical
        for i, mark in enumerate(markers):
            if mark.group(1) == name:
                end = markers[i + 1].start() if i + 1 < len(markers) else len(source)
                return source[mark.end():end]
    raise FileNotFoundError(name)


def check_consolidated(chapter: int) -> None:
    canonical = f"ch{chapter:02d}.tex"
    fragments = SEGMENTS[canonical]
    assert (BOOK / "chapters" / canonical).is_file()
    content = (BOOK / "chapters" / canonical).read_text(encoding="utf-8")
    assert content.count(r"\chapter{") == 1
    for name in fragments:
        assert original_text(name).strip(), name
        assert not (BOOK / "chapters" / name).exists()
    main = (BOOK / "main.tex").read_text(encoding="utf-8")
    assert main.count(r"\input{chapters/" + canonical + "}") == 1
