#!/usr/bin/env python3
"""Publication copy-edit quality gate for the *reachable* book source.

Checks reader-facing material, not historical unused fragments or LaTeX comments.
This does not assert mathematical correctness, licensing, or picture fidelity.
"""
from __future__ import annotations
import json
import pathlib
import re
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
INPUT = re.compile(r"\\(?:input|include)\{([^}]+)\}")
STAGING = [
    (re.compile(x), label)
    for x, label in [
        (r"草稿|初译|旧译|旧中文稿|旧稿|本轮|下一轮|待核对|待核验|待补绘|待绘制", "production-stage text"),
        (r"出版前须|后续必须补|仍待授权|待授权与|版式终校|编译失败", "unfinished production note"),
        (r"XeLaTeX|本译稿|本批译文|校订工作分支", "technical project note"),
        (r"将在.{0,18}翻译|另行翻译|图形按原书图号重新绘制", "reader-facing future-work language"),
    ]
]
TERMS = [
    (re.compile(r"三等边梯形"), "三边等长梯形"),
    (re.compile(r"布拉马古普塔"), "婆罗摩笈多（Brahmagupta标准译名）"),
    (re.compile(r"风筝形四边形|风筝形图形"), "筝形"),
    (re.compile(r"(?<!长)矩形数(?!学)"), "长方形数（只用于 oblong numbers，不涉及普通矩形）"),
]
files, seen = [], set()
def walk(p: pathlib.Path):
    p = p.resolve()
    if p in seen or not p.is_file():
        return
    seen.add(p)
    files.append(p)
    text = p.read_text(encoding="utf-8")
    for raw in text.splitlines():
        # Do not follow inputs hidden in a TeX comment.
        line = re.split(r"(?<!\\)%", raw, 1)[0]
        for m in INPUT.finditer(line):
            q = ROOT / (m.group(1) if m.group(1).endswith(".tex") else m.group(1)+".tex")
            walk(q)

walk(ROOT / "main.tex")
stage = []
term = []
for f in files:
    if f.suffix != ".tex":
        continue
    for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        line = re.split(r"(?<!\\)%", raw, 1)[0].strip()
        if not line:
            continue
        location = {"file": str(f.relative_to(ROOT)), "line": n, "text": line[:160]}
        for rx, label in STAGING:
            if rx.search(line):
                stage.append({**location, "category": label})
        for rx, preferred in TERMS:
            if rx.search(line):
                term.append({**location, "preferred": preferred})

# Unlike a superficial full-repo search, only actually compiled text is tested.
data = {
    "reachable_tex_files": len(files),
    "staging_hits": stage,
    "terminology_hits": term,
    "staging_count": len(stage),
    "terminology_count": len(term),
    "disclaimer": (
        "This mechanical lint does NOT certify translated-index page accuracy, "
        "mathematical correctness, original-image equivalence, or publication rights."
    ),
}
(ROOT / "qa-publication-lint.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(
    f"Publication editorial lint: {len(files)} reachable TeX files, "
    f"{len(stage)} draft-language hits, {len(term)} variant terminology hits."
)
for hit in (stage + term)[:35]:
    print(f"  {hit['file']}:{hit['line']}: {hit['text']}")
if stage or term:
    sys.exit(1)
