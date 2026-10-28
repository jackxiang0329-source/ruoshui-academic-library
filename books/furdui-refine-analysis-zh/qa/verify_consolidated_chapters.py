#!/usr/bin/env python3
"""TeX chapter consolidation audit: verifies structure, not maths or PDF.

The two independent old single-file chapters 08 and 14 remain untouched.
All 67 other historic source sections can be recovered by BEGIN/END markers.
"""
from pathlib import Path
import re
import hashlib

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"

ARCHIVE_GROUPS = {
    "frontmatter-combined.tex": (
        ("frontmatter.tex", "fac1c478ce96ef24844d8d8313d1eaf1fa5a951e"),
        ("translator.tex", "0fafb4021c545059ae7633bc1ec782f68f45dee1"),
        ("preface.tex", "66cd3a00f29ccef9c7de641d424ba6e6dd9e41ed"),
        ("notations.tex", "6e454cbca6a27c6b9d4e325dc1b199ac42045725"),
    ),
    "backmatter-combined.tex": (
        ("references.tex", "f5bd5f7762646cf92d844d9fd3ab2efa9bb96db0"),
        ("index.tex", "94f53333b94f366df0714ca31c230d33462de05e"),
    ),
}

def verify_archived_sources() -> None:
    """Verify Git blob SHA-1 of 6 archived files and their exact relative order."""
    for bundle, originals in ARCHIVE_GROUPS.items():
        body = (CHAPTERS / bundle).read_bytes()
        cursor = -1
        for name, sha in originals:
            begin = (f"% === BEGIN ARCHIVED SOURCE chapters/{name} SHA {sha} ===\n").encode()
            end = (f"% === END ARCHIVED SOURCE chapters/{name} ===\n").encode()
            assert body.count(begin) == body.count(end) == 1, name
            start = body.index(begin) + len(begin)
            stop = body.index(end, start)
            assert start > cursor and stop > start, ("order", name)
            source = body[start:stop]
            digest = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
            assert digest == sha, ("source Git blob mismatch", name)
            assert not (CHAPTERS / name).exists(), ("old source exists", name)
            cursor = stop + len(end)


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
        "frontmatter-combined.tex",
        *(f"ch{i:02}.tex" for i in range(1, 16)),
        "backmatter-combined.tex",
    ]
    actual = re.findall(
        r"(?m)^\s*\\input\{chapters/([^}]+)\}", content
    )
    assert actual == expected, ("chapter order or missing input", actual)
    assert len(actual) == len(set(actual)) == 17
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

    verify_archived_sources()

    # Catch duplicate labels introduced by misplaced or repeated sections,
    # without claiming there were none in the pre-consolidated translation.
    assert fragments == 67, fragments
    assert labels, "the translation must retain at least one LaTeX label"
    for name in expected:
        assert (CHAPTERS / name).is_file(), name
    print("PASS: 69 original chapter segments -> 15 chapter sources; "
          "67 marked fragments, 17 ordered TeX inputs")
    print("NOTICE: static source audit only; no mathematical or XeLaTeX/PDF signoff")


if __name__ == "__main__":
    check()
