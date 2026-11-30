#!/usr/bin/env python3
"""Source-level integrity of merged MOOCULUS answers; not a proof or PDF test."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
m = json.loads((ROOT / "qa_answer_consolidation_manifest.json").read_text(encoding="utf-8"))
raw = (ROOT / m["new_source"]).read_bytes()
pattern = re.compile(
    rb"^% BEGIN ORIGINAL (answers_[A-Za-z0-9_]+\.tex) BLOB ([0-9a-f]{40})\r?\n"
    rb"(.*?)^% END ORIGINAL \1\r?\n", re.MULTILINE | re.DOTALL
)
found = list(pattern.finditer(raw))
assert len(found) == len(m["parts"]) == 5, "Missing historical answer segment"
for hit, item in zip(found, m["parts"]):
    name, old_sha, body = hit.group(1).decode(), hit.group(2).decode(), hit.group(3)
    assert name == Path(item["path"]).name and old_sha == item["sha"], name
    old = body[:item["size"]]
    assert len(old) == item["size"] and body[item["size"]:] in (b"", b"\n"), name
    calculated = hashlib.sha1(b"blob " + str(len(old)).encode() + b"\x00" + old).hexdigest()
    assert calculated == old_sha, ("changed mathematical text", name)
    assert not (ROOT / item["path"]).exists(), ("old fragment remains", name)
content = raw.decode("utf-8")
chapter_headers = re.findall(r"\\chapter\*\{第\s*(\d+)[—–]\s*(\d+)\s*章习题参考答案\}", content)
assert chapter_headers == [("0","2"),("3","5"),("6","8"),("9","11"),("12","15")], chapter_headers
assert len(re.findall(r"\\section\*\{第\s*\d+\.\d+\s*节", content)) == m["expected_sections"]
main = (ROOT / "main.tex").read_text(encoding="utf-8")
assert main.count(r"\input{chapters/answers_00_15}") == 1
for item in m["parts"]:
    assert r"\input{chapters/" + Path(item["path"]).stem + "}" not in main
active = re.findall(r"(?m)^\s*\\input\{chapters/([^}]+)\}", main)
assert len(active) == 6, (len(active), active)
for name in active:
    assert (ROOT / "chapters" / (name + ".tex")).is_file(), name
from qa_reader_backmatter_archive import chapter_sources
assert len(chapter_sources()) == 16
print("PASS: 5 original source blobs retained exactly, in order;")
print("      5 appendix headings, 41 answer sections, 6 valid chapter/backmatter TeX imports.")
print("LIMIT: 612-answer counting and XeLaTeX/PDF require separate QA.")
