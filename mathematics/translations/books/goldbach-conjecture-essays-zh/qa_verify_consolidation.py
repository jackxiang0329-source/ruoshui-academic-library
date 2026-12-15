#!/usr/bin/env python3
"""Static integrity audit of the consolidated Goldbach chapter 4."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "qa_consolidation_manifest.json").read_text(encoding="utf-8"))
target = ROOT / data["merged"]["path"]
assert target.is_file(), target
raw = target.read_bytes()
pattern = re.compile(
    rb"(?m)^% BEGIN ORIGINAL (ch4[abc]\.tex) BLOB ([0-9a-f]{40})\r?\n"
    rb"(.*?)^% END ORIGINAL \1\r?\n", re.DOTALL | re.MULTILINE
)
matches = list(pattern.finditer(raw))
expected = data["merged"]["parts"]
assert len(matches) == len(expected) == 3, "Chapter 4 fragment count mismatch"
for match, item in zip(matches, expected):
    name = match.group(1).decode("ascii")
    digest = match.group(2).decode("ascii")
    part = match.group(3)
    original = part[:item["size"]]
    assert name == item["name"] and digest == item["sha"], name
    assert len(original) == item["size"] and part[item["size"]:] in (b"", b"\n"), name
    actual = hashlib.sha1(b"blob " + str(len(original)).encode() + b"\0" + original).hexdigest()
    assert actual == digest, f"Source drift: {name}"
    assert not (ROOT / name).exists(), name
driver = (ROOT / "content.tex").read_text(encoding="utf-8")
assert driver.count(r"\input{ch04}") == 1
for old in ("ch4a", "ch4b", "ch4c"):
    assert rf"\input{{{old}}}" not in driver
for name in ("ch04", "ch5", "app", "app_index"):
    assert (ROOT / f"{name}.tex").is_file(), name
print("PASS: Goldbach chapter 4 unchanged, 3 -> 1 TeX; source Git blob hashes verified.")
print("LIMIT: mathematical proof review and XeLaTeX/PDF verification not executed.")
