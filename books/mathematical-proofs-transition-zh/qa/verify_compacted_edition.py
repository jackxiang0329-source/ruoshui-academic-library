#!/usr/bin/env python3
"""Audit lossless, ordered source consolidation, not mathematical correctness."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads(
    (ROOT / "qa/source-consolidation-manifest.json").read_text(encoding="utf-8")
)
groups = manifest["groups"]
expected_names = (
    "chapters/answers-odd-01-10.tex",
    "chapters/answers-odd-12-15.tex",
    "chapters/answers-odd-16-19.tex",
    "chapters/backmatter.tex",
)
assert tuple(groups) == expected_names, "Unexpected group ordering"
assert [len(groups[n]) for n in groups] == [10, 4, 4, 4]
verified = 0
for merged_path, originals in groups.items():
    merged = (ROOT / merged_path).read_bytes()
    cursor = 0
    for info in originals:
        old_name, old_sha, nbytes = info["path"], info["sha"], info["size"]
        assert re.fullmatch("[0-9a-f]{40}", old_sha)
        assert nbytes > 0
        start = f"% BEGIN ORIGINAL {old_name} BLOB {old_sha}\n".encode()
        marker_at = merged.find(start, cursor)
        assert marker_at >= cursor, ("Missing or reordered original", old_name)
        payload_at = marker_at + len(start)
        original = merged[payload_at:payload_at + nbytes]
        assert len(original) == nbytes, ("Truncated original", old_name)
        actual_sha = hashlib.sha1(
            b"blob " + str(nbytes).encode("ascii") + b"\0" + original
        ).hexdigest()
        assert actual_sha == old_sha, ("Changed original Git blob", old_name)
        ending = f"% END ORIGINAL {old_name}\n".encode()
        tail = merged.find(ending, payload_at + nbytes)
        assert tail >= 0, ("Missing END ORIGINAL", old_name)
        assert merged[payload_at + nbytes:tail] in (b"", b"\n"), old_name
        cursor = tail + len(ending)
        assert not (ROOT / old_name).exists(), ("Old file still tracked", old_name)
        verified += 1
    assert merged[cursor:].strip() == b"", ("Unexpected suffix", merged_path)

main = (ROOT / "main.tex").read_text(encoding="utf-8")
active = re.findall(r"(?m)^\s*\\input\{([^}]+)\}", main)
expected_inputs = (
    ["cover-design.tex", "chapters/preface-zh.tex", "chapters/ch00-communicating-mathematics.tex"]
    + [f"chapters/ch{n:02d}.tex" for n in range(1, 20)]
    + [expected_names[0], "answers/odd-answers-ch11.tex", *expected_names[1:]]
)
assert active == expected_inputs, ("Compile entrypoint changed", active)
for rel in active:
    assert (ROOT / rel).is_file(), ("Broken TeX input", rel)
assert verified == 22, verified
print("PASS: 22/22 original TeX Git blobs identical and in order;")
print("      all 27 direct TeX inputs resolve; book source is still editable.")
print("LIMIT: translation, mathematics, XeLaTeX, fonts and PDF are NOT certified.")
