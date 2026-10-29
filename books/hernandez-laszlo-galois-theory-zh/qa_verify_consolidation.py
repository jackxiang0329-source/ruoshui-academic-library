#!/usr/bin/env python3
"""Structure/provenance QA for Introduction to Galois Theory (source only).

Run without arguments to check the current source checkout.
Run with --compare-baseline and full Git history to compare every old
fragment against its byte-equivalent historical Git source (trailing
whitespace excluded at each old fragment boundary).
No access to the original copyrighted PDF is needed.
"""
from pathlib import Path
import argparse
import re
import hashlib
import subprocess
from qa_backmatter_archive import recover, verify as verify_book_endmatter

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
BASELINE = "395dacdce16b18332afe1a48007721f358bc5641"
SOURCE_PREFIX = "books/hernandez-laszlo-galois-theory-zh"

GROUPS = {
    "ch02.tex": ("ch02-a.tex", "ch02-b.tex"),
    "ch03.tex": ("ch03-a.tex", "ch03-b.tex", "ch03-c.tex"),
    "ch04.tex": ("ch04-a.tex", "ch04-b.tex", "ch04-c.tex"),
    "ch05.tex": ("ch05-a.tex", "ch05-b.tex", "ch05-c.tex", "ch05-d.tex"),
    "ch06.tex": ("ch06-a.tex", "ch06-b.tex"),
    "ch07.tex": ("ch07-a.tex", "ch07-b.tex"),
    "ch08.tex": ("ch08-a.tex", "ch08-b.tex", "ch08-c.tex"),
    "ch09.tex": ("ch09-a.tex", "ch09-b.tex", "ch09-c.tex", "ch09-d.tex"),
    "ch10.tex": ("ch10-a.tex", "ch10-b.tex", "ch10-c.tex"),
    "ch11.tex": ("ch11-a.tex", "ch11-b.tex", "ch11-c.tex", "ch11-d.tex", "ch11-e.tex"),
    "ch12.tex": ("ch12-a.tex", "ch12-b.tex", "ch12-c.tex", "ch12-d.tex", "ch12-e.tex"),
    "ch13.tex": ("ch13-a.tex", "ch13-b.tex", "ch13-c.tex", "ch13-d.tex", "ch13-e.tex", "ch13-f.tex"),

}
INDEX = {"index.tex": ("index-a.tex", "index-b.tex")}


def exact_slice(bundle_text: str, old_name: str) -> str:
    begin = f"% --- BEGIN ORIGINAL {old_name} ---\n"
    end = f"\n% --- END ORIGINAL {old_name} ---"
    assert bundle_text.count(begin) == bundle_text.count(end) == 1, old_name
    return bundle_text.split(begin, 1)[1].split(end, 1)[0]


def old_git_text(relative_file: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(REPO), "show",
         f"{BASELINE}:{SOURCE_PREFIX}/{relative_file}"],
        check=True, capture_output=True,
    )
    return result.stdout.decode("utf-8")


def audit(compare_baseline: bool = False) -> None:
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    active_inputs = re.findall(r"\\input\{([^}]+)\}", main)
    expected_inputs = [
        "publication-style.tex", "cover-design.tex",
        "frontmatter/frontmatter-combined.tex",
        *(f"chapters/ch{k:02}.tex" for k in range(1, 14)),
        "backmatter/book-endmatter-combined.tex",
    ]
    assert active_inputs == expected_inputs, (
        "Unexpected TeX module ordering", active_inputs
    )
    assert len(active_inputs) == len(set(active_inputs)) == 17
    for path in expected_inputs:
        assert (ROOT / path).is_file(), path

    assert len(GROUPS) == 12
    assert sum(len(parts) for parts in GROUPS.values()) == 42
    count = 0
    for dirname, groups in (("chapters", GROUPS), ("backmatter", INDEX)):
        for bundle, originals in groups.items():
            body = (recover("index.tex") if dirname == "backmatter" else
                    (ROOT / dirname / bundle).read_text(encoding="utf-8"))
            starts = re.findall(
                r"(?m)^% --- BEGIN ORIGINAL ([^\n]+) ---$", body
            )
            ends = re.findall(
                r"(?m)^% --- END ORIGINAL ([^\n]+) ---$", body
            )
            assert starts == ends == list(originals), bundle
            assert len(re.findall(r"\\chapter\*?\{", body)) == 1, bundle
            assert len(re.findall(r"\\begin\{", body)) == len(
                re.findall(r"\\end\{", body)
            ), bundle
            for old in originals:
                assert not (ROOT / dirname / old).exists(), old
                fragment = exact_slice(body, old)
                assert fragment.strip(), old
                assert r"\endinput" not in fragment, old
                if compare_baseline:
                    original = old_git_text(f"{dirname}/{old}")
                    assert fragment == original.rstrip(), (
                        "Text differs from pre-merge source", old
                    )
                count += 1

    verify_book_endmatter()
    archived = (
        ("publication.tex", "9b0f8f1da49637b36648165e524ef5145aa222bc"),
        ("preface.tex", "0d66040bb6113966c52b25b37f73e2e1edb90e85"),
        ("prologue.tex", "8340fa085f2e673acb1390a8c9f3e64ad19c8a66"),
    )
    frontmatter = (ROOT / "frontmatter" / "frontmatter-combined.tex").read_bytes()
    cursor = -1
    for name, sha in archived:
        begin = (f"% === BEGIN ARCHIVED SOURCE frontmatter/{name} SHA {sha} ===\n").encode()
        end = (f"% === END ARCHIVED SOURCE frontmatter/{name} ===\n").encode()
        assert frontmatter.count(begin) == frontmatter.count(end) == 1, name
        start = frontmatter.index(begin) + len(begin)
        stop = frontmatter.index(end, start)
        assert start > cursor and stop > start, name
        source = frontmatter[start:stop]
        digest = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
        assert digest == sha, ("frontmatter Git SHA differs", name)
        assert not (ROOT / "frontmatter" / name).exists(), name
        cursor = stop + len(end)

    assert count == 44, count
    assert (ROOT / "chapters/ch01.tex").is_file()
    if compare_baseline:
        # Chapter 1 and bibliography must be byte-identical to old Git.
        for relative in ("chapters/ch01.tex", "backmatter/references.tex"):
            content = (recover("references.tex") if relative == "backmatter/references.tex"
                       else (ROOT / relative).read_text(encoding="utf-8"))
            assert content == old_git_text(relative), relative
    print("PASS: 42 historical chapter fragments -> 12 chapters; "
          "2 original index files -> 1; 17 ordered main inputs")
    if compare_baseline:
        print("PASS: all 44 former text fragments match historical Git")
    print("NOTICE: static audit, not math, translation or PDF acceptance")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--compare-baseline", action="store_true")
    args = ap.parse_args()
    audit(args.compare_baseline)
