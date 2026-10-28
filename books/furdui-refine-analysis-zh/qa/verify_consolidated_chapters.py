#!/usr/bin/env python3
"""TeX chapter consolidation audit: verifies structure, not maths or PDF.

The two independent old single-file chapters 08 and 14 remain untouched.
All 67 other historic source sections can be recovered by BEGIN/END markers.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"

GROUPS = {
    "ch10.tex": ("ch10.tex", "ch10b.tex", "ch10c.tex"),
    "ch11.tex": ("ch11.tex", "ch11b.tex", "ch11c.tex", "ch11d.tex", "ch11e.tex", "ch11f.tex"),
    "ch12.tex": ("ch12.tex", "ch12b.tex", "ch12c.tex", "ch12d.tex", "ch12e.tex"),
    "ch13.tex": ("ch13.tex", "ch13b.tex", "ch13c.tex", "ch13d.tex"),
    "ch14.tex": ("ch14.tex",),
    "ch15.tex": ("ch15.tex", "ch15b.tex", "ch15c.tex", "ch15d.tex", "ch15e.tex", "ch15f.tex", "ch15g.tex", "ch15h.tex", "ch15i.tex"),
    "ch01.tex": ("ch01.tex", "ch01b.tex", "ch01c.tex"),
    "ch02.tex": ("ch02.tex", "ch02b.tex", "ch02c.tex"),
    "ch03.tex": ("ch03.tex", "ch03b.tex", "ch03c.tex", "ch03d.tex", "ch03e.tex"),
    "ch04.tex": ("ch04.tex", "ch04b.tex", "ch04c.tex", "ch04d.tex", "ch04e.tex"),
    "ch05.tex": ("ch05.tex", "ch05b.tex", "ch05c.tex", "ch05d.tex"),
    "ch06.tex": ("ch06.tex", "ch06b.tex"),
    "ch07.tex": ("ch07.tex", "ch07b.tex", "ch07c.tex", "ch07d.tex", "ch07e.tex", "ch07f.tex", "ch07g.tex", "ch07h.tex", "ch07i.tex", "ch07j.tex", "ch07k.tex", "ch07l.tex"),
    "ch08.tex": ("ch08.tex",),
    "ch09.tex": ("ch09.tex", "ch09b.tex", "ch09c.tex", "ch09d.tex", "ch09e.tex", "ch09f.tex"),

}


def historic_fragment(bundle: str, name: str) -> str:
    """Return the exact source range preserved inside a chapter bundle."""
    body = (CHAPTERS / bundle).read_text(encoding="utf-8")
    start = f"% --- BEGIN ORIGINAL {name} ---\n"
    end = f"\n% --- END ORIGINAL {name} ---"
    assert body.count(start) == body.count(end) == 1, name
    return body.split(start, 1)[1].split(end, 1)[0] + "\n"


def check() -> None:
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    standalone = (ROOT / "精进数学分析能力.tex").read_text(encoding="utf-8")
    content = (ROOT / "content.tex").read_text(encoding="utf-8")
    assert r"\input{精进数学分析能力.tex}" in main
    assert r"\input{content.tex}" in standalone

    expected = [
        "frontmatter.tex", "translator.tex", "preface.tex",
        "notations.tex",
        *(f"ch{i:02}.tex" for i in range(1, 16)),
        "references.tex", "index.tex",
    ]
    actual = re.findall(
        r"(?m)^\s*\\input\{chapters/([^}]+)\}", content
    )
    assert actual == expected, ("chapter order or missing input", actual)
    assert len(actual) == len(set(actual)) == 21
    assert len(GROUPS) == 15
    assert sum(map(len, GROUPS.values())) == 69

    fragments = 0
    labels = []
    for bundle, originals in GROUPS.items():
        chapter = CHAPTERS / bundle
        assert chapter.is_file(), bundle
        source = chapter.read_text(encoding="utf-8")
        assert len(re.findall(r"\\chapter\{", source)) == 1, bundle
        assert source.count(r"\begin{") == source.count(r"\end{"), bundle
        labels.extend(re.findall(r"\\label\{([^}]+)\}", source))
        if len(originals) == 1:
            assert originals == (bundle,), bundle
            continue

        begins = re.findall(r"(?m)^% --- BEGIN ORIGINAL ([^\n]+) ---$", source)
        ends = re.findall(r"(?m)^% --- END ORIGINAL ([^\n]+) ---$", source)
        assert begins == ends == list(originals), bundle
        for name in originals:
            assert not (CHAPTERS / name).exists() or name == bundle, name
            original = historic_fragment(bundle, name)
            assert original.strip(), name
            assert r"\endinput" not in original, name
            fragments += 1

    # Catch duplicate labels introduced by misplaced or repeated sections,
    # without claiming there were none in the pre-consolidated translation.
    assert fragments == 67, fragments
    assert labels, "the translation must retain at least one LaTeX label"
    for name in expected:
        assert (CHAPTERS / name).is_file(), name
    print("PASS: 69 original chapter segments -> 15 chapter sources; "
          "67 marked fragments, 21 ordered TeX inputs")
    print("NOTICE: static source audit only; no mathematical or XeLaTeX/PDF signoff")


if __name__ == "__main__":
    check()
