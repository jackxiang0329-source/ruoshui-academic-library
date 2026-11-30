#!/usr/bin/env python3
"""Recover and SHA-verify archived original TeX. Static source integrity only."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent
COMBINED = ROOT / "chapters/reader-backmatter-combined.tex"
PARTS = (
    ("chapters/errata_final6.tex", "622d0e780068c8c74b4c14283ed0d162d5a457b7", 2026),
    ("chapters/index_zh.tex", "e694e8c1e7d0471b776f049243f09fefd6fed24b", 2357),
)


def original_bytes(name: str) -> bytes:
    entries = {part[0]: part[1:] for part in PARTS}
    sha, byte_size = entries[name]
    whole = COMBINED.read_bytes()
    start_marker = (
        f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {byte_size} ===\\n"
    ).replace("\\n", "\n").encode("utf-8")
    end_marker = (f"% === END ARCHIVED SOURCE {name} ===\\n"
                  ).replace("\\n", "\n").encode("utf-8")
    assert whole.count(start_marker) == whole.count(end_marker) == 1, name
    start = whole.index(start_marker) + len(start_marker)
    ending = start + byte_size
    original = whole[start:ending]
    assert len(original) == byte_size and original.endswith(b"\n"), name
    assert whole[ending:ending + len(end_marker)] == end_marker, name
    actual = hashlib.sha1(
        b"blob " + str(byte_size).encode("ascii") + b"\0" + original
    ).hexdigest()
    assert actual == sha, ("original Git blob changed", name)
    assert not (ROOT / name).exists(), ("obsolete TeX path not removed", name)
    return original


def original_text(name: str) -> str:
    return original_bytes(name).decode("utf-8")


def verify() -> None:
    joined = COMBINED.read_bytes()
    cursors = []
    for name, sha, size in PARTS:
        begin = f"% === BEGIN ARCHIVED SOURCE {name} SHA {sha} BYTES {size} ===\n"
        cursors.append(joined.index(begin.encode("utf-8")))
        original_bytes(name)
    assert cursors == sorted(cursors), "TeX archive order changed"


CHAPTER_BUNDLES = (
    ("chapters-00-02.tex", (
        ("ch00_functions.tex", "e1ecd3c79db61d09e928743a681223d77437aedc", 11750),
        ("ch01_limits.tex", "5e7223e0156864bacf9a73f11e35416b76788850", 15953),
        ("ch02_infinity_continuity.tex", "9baa78554fb5ea8d47a3704c25c0cba51bd0bd35", 12630),
    )),
    ("chapters-03-05.tex", (
        ("ch03_derivatives.tex", "0072c10795330c570fd0c8c27ba69d5548893295", 12089),
        ("ch04_curve_sketching.tex", "7bf3af161f8fdad42a1059cad5facd3ef3fbeba9", 13263),
        ("ch05_product_quotient.tex", "72f2e66364749bf68f4a4d36ab16cf145e9ce17a", 6237),
    )),
    ("chapters-06-10.tex", (
        ("ch06_chain_rule.tex", "1dbb021bbd7addc74f89888a50dc1f50f6745bf7", 12690),
        ("ch07_trig_inverse.tex", "6d118f94d1e004d7ad752bac4a0eecf977ee2e90", 9743),
        ("ch08_applications_diff.tex", "07face9d0a9d545c6a3a622697dfc15da21e93aa", 19112),
        ("ch09_optimization.tex", "4dccb3cd9e9e7933a05f30f4b44cfb1dad03de7f", 13458),
        ("ch10_linear_approximation.tex", "eda49c5ca51fe9788224092cc88f29f86efdd077", 15492),
    )),
    ("chapters-11-15.tex", (
        ("ch11_antiderivatives.tex", "7a432930e72572b2777c2407c9e05d4db5c47ca7", 14178),
        ("ch12_integrals.tex", "d9d7cd9ffa737b19ff1920480d19bba983e0bc8b", 8590),
        ("ch13_ftc.tex", "d2727e2378a435d7365a19556dc1358e58d3cc11", 7609),
        ("ch14_techniques.tex", "e2fc1d9db48e35276237a1feebfb6e0f66a21970", 9874),
        ("ch15_applications.tex", "fba2603caa66b540a05cdf44db1a6125ce639d36", 8091),
    )),
)

def chapter_sources():
    """Validate all 16 original chapter bytes against independent manifest."""
    import re
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    physical = re.findall(r"(?m)^\\input\{chapters/(chapters-\d\d-\d\d)\}", main)
    assert physical == [name.removesuffix(".tex") for name, _ in CHAPTER_BUNDLES], physical
    chapters = ROOT / "chapters"
    sources = {}
    for name, parts in CHAPTER_BUNDLES:
        raw = (chapters / name).read_bytes()
        cursor = 0
        for original, sha, size in parts:
            begin = f"% === BEGIN ARCHIVED CHAPTER chapters/{original} SHA {sha} BYTES {size} ===\n".encode()
            end = f"% === END ARCHIVED CHAPTER chapters/{original} ===\n".encode()
            assert raw.count(begin) == raw.count(end) == 1, original
            start = raw.index(begin, cursor) + len(begin)
            body = raw[start:start + size]
            assert len(body) == size and body.endswith(b"\n"), original
            assert raw[start+size:start+size+len(end)] == end, original
            assert hashlib.sha1(b"blob " + str(size).encode() + b"\0" + body).hexdigest() == sha, original
            assert body.count(b"\\chapter{") == 1 and original not in sources, original
            assert not (chapters / original).exists(), original
            sources[original] = body
            cursor = start + size + len(end)
    assert [int(n[2:4]) for n in sources] == list(range(16))
    return sources


from contextlib import contextmanager
@contextmanager
def historical_checkout():
    """Read-only real tree; restore chapters only inside a private QA directory."""
    import shutil
    import tempfile
    sources = chapter_sources()
    with tempfile.TemporaryDirectory(prefix="mooculus-qa-") as tmp:
        book = Path(tmp) / "book"
        shutil.copytree(ROOT, book, ignore=shutil.ignore_patterns(".git", "build", "__pycache__", "*.aux", "*.log", "*.out", "*.toc"))
        main_path = book / "main.tex"
        text = main_path.read_text(encoding="utf-8")
        for name, parts in CHAPTER_BUNDLES:
            marker = r"\input{chapters/" + name.removesuffix(".tex") + "}"
            assert text.count(marker) == 1, name
            expanded = "\n".join(r"\input{chapters/" + part[0].removesuffix(".tex") + "}" for part in parts)
            text = text.replace(marker, expanded)
            (book / "chapters" / name).unlink()
        for name, body in sources.items():
            (book / "chapters" / name).write_bytes(body)
        main_path.write_text(text, encoding="utf-8")
        yield book


if __name__ == "__main__":
    chapter_sources()
    verify()
    print("PASS: Git SHA-1 and original UTF-8 bytes restored:", len(PARTS))
    print("LIMIT: not a mathematical proof or XeLaTeX/PDF test")
