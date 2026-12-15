#!/usr/bin/env python3
"""Non-destructive Chinese-page index preview for the compact quadrilateral book.

All 361 original-page entries and every original chapter TeX remain unchanged.
Only a build/index-preview shadow edition receives tentative first-mention
anchors. Its pages become meaningful only after a real XeLaTeX run, and even
then require human indexing, proof, figure, and copyright review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "build" / "index-preview"
INDEX = ROOT / "chapters" / "index.tex"
ENTRY_RE = re.compile(r"(?m)^\\qidx\{([^{}]+)\}\{([^{}]+)\}\{([^{}]*)\}[ \t]*$")
CHAPTER_INPUT_RE = re.compile(r"\\input\{(chapters/ch\d{2}\.tex)\}")
UNSAFE = (r"\begin{", r"\end{", r"\input{", r"\include{",
          r"\newcommand", r"\renewcommand", r"\label{", r"\ref{",
          r"\eqref{", r"\caption{", r"\[", r"\]", "&", "$$")
VISIBLE_HEADS = (r"\section{", r"\subsection{", r"\subsubsection{",
                 r"\paragraph{", r"\item", r"\noindent", r"\textbf{",
                 r"\emph{")
STAGING = re.compile(r"草稿|初译|旧译|旧中文稿|旧稿|本轮|下一轮|待核对|待核验|待补绘|待绘制|出版前须|后续必须补|仍待授权|待授权与|版式终校|编译失败")
TERMINOLOGY = {"三等边梯形": "三边等长梯形", "布拉马古普塔": "婆罗摩笈多", "风筝形四边形": "筝形"}


def bytes_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def visible(line: str) -> str:
    return re.split(r"(?<!\\)%", line, maxsplit=1)[0]


def safe_mention(line: str, term: str) -> bool:
    s = visible(line).strip()
    if not s or term not in s or any(token in s for token in UNSAFE):
        return False
    if s.startswith("\\") and not s.startswith(VISIBLE_HEADS):
        return False
    if s.count("{") != s.count("}"):
        return False
    if len(re.findall(r"(?<!\\)\$", s)) % 2:
        return False
    if re.search(r"(?<!\\)\\\\", s):
        return False
    return True


def sources(main: str) -> list[Path]:
    chapters = CHAPTER_INPUT_RE.findall(main)
    expected = [f"chapters/ch{i:02d}.tex" for i in range(1, 12)]
    if chapters != expected:
        raise ValueError(f"Chapter input graph changed: {chapters!r}")
    extra = ["chapters/solutions.tex", "chapters/appendix-glossary.tex"]
    for name in extra:
        if main.count(r"\input{" + name + "}") != 1:
            raise ValueError(f"Required indexed source not loaded: {name}")
    selected = [ROOT / p for p in chapters + extra]
    # Reject stale split-file inputs before making a preview; unlike a simple
    # driver-recovery check this also catches inline \input commands in prose.
    for source in selected:
        for lineno, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            visible_line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
            for match in re.finditer(r"\\input\{([^}]+)\}", visible_line):
                target = ROOT / match.group(1)
                if not target.suffix:
                    target = target.with_suffix(".tex")
                if not target.is_file():
                    raise ValueError(
                        f"Dangling TeX input {source.relative_to(ROOT)}:{lineno} -> {match.group(1)}"
                    )
    return selected


def analyze():
    index = INDEX.read_text(encoding="utf-8")
    entries = list(ENTRY_RE.finditer(index))
    if len(entries) != 361 or index.count(r"\qidx{") != 361:
        raise ValueError(f"Expected 361 source-page index entries, found {len(entries)}")
    paths = sources((ROOT / "main.tex").read_text(encoding="utf-8"))
    lines = {p: p.read_text(encoding="utf-8").splitlines(keepends=True) for p in paths}
    placements = defaultdict(list)
    terms = []
    for n, entry in enumerate(entries, 1):
        chinese, english, original = entry.groups()
        label = f"qidx-zh:{n:03d}"
        record = dict(n=n, chinese=chinese, english=english,
                      original_printed_pages=original,
                      status="original_pages_only", preview_label=None,
                      candidate_source=None, candidate_line=None)
        for path in paths:
            found = next((i for i, line in enumerate(lines[path])
                          if safe_mention(line, chinese)), None)
            if found is not None:
                placements[path].append((found, label))
                record.update(status="tentative_first_literal_mention",
                              preview_label=label,
                              candidate_source=str(path.relative_to(ROOT)),
                              candidate_line=found + 1)
                break
        terms.append(record)
    editorial = []
    for path, rows in lines.items():
        for lineno, line in enumerate(rows, 1):
            text = visible(line).strip()
            if not text:
                continue
            if STAGING.search(text):
                editorial.append(dict(source=str(path.relative_to(ROOT)),
                                      line=lineno, kind="draft_language",
                                      excerpt=text[:120]))
            for word, preferred in TERMINOLOGY.items():
                if word in text:
                    editorial.append(dict(source=str(path.relative_to(ROOT)),
                                          line=lineno, kind="terminology",
                                          found=word, preferred=preferred,
                                          excerpt=text[:120]))
    inputs = paths + [INDEX, ROOT / "main.tex",
                      ROOT / "qa_figure_merge_manifest.json"]
    hashes = {str(p.relative_to(ROOT)): bytes_sha(p) for p in inputs}
    return terms, placements, editorial, hashes


def prepare(terms, placements):
    if PREVIEW.exists():
        shutil.rmtree(PREVIEW)
    PREVIEW.mkdir(parents=True)
    for folder in ("chapters", "figures"):
        shutil.copytree(ROOT / folder, PREVIEW / folder)
    for path in ("main.tex", "elegantbook.cls"):
        shutil.copy2(ROOT / path, PREVIEW / path)
    for path, anchors in placements.items():
        target = PREVIEW / path.relative_to(ROOT)
        rows = target.read_text(encoding="utf-8").splitlines(keepends=True)
        positions = defaultdict(list)
        for lineno, label in anchors:
            positions[lineno].append(label)
        output = []
        for i, line in enumerate(rows):
            output.append(line)
            for label in positions.get(i, []):
                output.append(f"\\phantomsection\\label{{{label}}}% preview only\n")
        target.write_text("".join(output), encoding="utf-8")
    target = PREVIEW / "chapters/index.tex"
    index = target.read_text(encoding="utf-8")
    records = iter(terms)

    def replace(m):
        record = next(records)
        chinese, english, original = m.groups()
        assert chinese == record["chinese"] and english == record["english"]
        page = (r"\pageref{" + record["preview_label"] + "}"
                if record["preview_label"]
                else r"\textit{原书页 " + original + "}")
        return r"\qidx{" + chinese + "}{" + english + "}{" + page + "}"

    index = ENTRY_RE.sub(replace, index)
    index = index.replace(r"\chapter*{主题索引}",
                          r"\chapter*{主题索引（试排）}", 1)
    index = index.replace(r"\addcontentsline{toc}{chapter}{主题索引}",
                          r"\addcontentsline{toc}{chapter}{主题索引（试排）}", 1)
    original_intro = (r"\noindent\textit{本索引按英文原词字母顺序排列，并列出对应中文术语。"
                      r"所标页码为原著印刷页码，不是本译本的页码。}\par\medskip")
    preview_intro = (r"\noindent\textit{本索引为未经人工复核的试排预览：数字是中文版候选术语"
                     r"首次字面出现的试排页码；标注“原书页”的条目保留原著印刷页码。}"
                     r"\par\medskip")
    if index.count(original_intro) != 1:
        raise ValueError("Unexpected index introduction: refusing unsafe substitution")
    target.write_text(index.replace(original_intro, preview_intro), encoding="utf-8")


def write_report(terms, editorial, hashes, prepared, compiled=False):
    PREVIEW.mkdir(parents=True, exist_ok=True)
    matched = sum(t["preview_label"] is not None for t in terms)
    report = dict(mode="isolated_preview" if prepared else "read_only_audit",
                  original_index_count=len(terms),
                  tentative_candidate_count=matched,
                  unmatched_original_page_count=len(terms) - matched,
                  original_index_unchanged=True,
                  preview_compilation_succeeded=compiled,
                  warning="Tentative literal matches are not a verified scholarly index; pages need XeLaTeX and human review.",
                  original_sha256=hashes,
                  editorial_hit_count=len(editorial),
                  editorial_hits=editorial, entries=terms)
    (PREVIEW / "index-audit.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Index: {len(terms)} entries; {matched} tentative matches; "
          f"{len(terms)-matched} original-page fallbacks; "
          f"{len(editorial)} draft/terminology flags.")
    print("Report: build/index-preview/index-audit.json")


def compile_preview():
    for run in range(1, 4):
        with (PREVIEW / f"xelatex-pass-{run}.log").open("w", encoding="utf-8") as log:
            subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                            "-file-line-error", "main.tex"], cwd=PREVIEW,
                           stdout=log, stderr=subprocess.STDOUT, check=True)
    if not (PREVIEW / "main.pdf").is_file():
        raise RuntimeError("XeLaTeX finished without generating main.pdf")
    print("Preview compiled; tentative index references still need editorial QA.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true",
                      help="Generate isolated preview TeX, never change originals")
    mode.add_argument("--compile", action="store_true",
                      help="Generate preview and run three actual XeLaTeX passes")
    args = parser.parse_args()
    terms, placements, editorial, hashes = analyze()
    prepared = args.prepare or args.compile
    if prepared:
        prepare(terms, placements)
    for name, sha in hashes.items():
        if bytes_sha(ROOT / name) != sha:
            raise RuntimeError(f"Original TeX unexpectedly modified: {name}")
    write_report(terms, editorial, hashes, prepared=prepared)
    if args.compile:
        compile_preview()
        write_report(terms, editorial, hashes, prepared=True, compiled=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as e:
        print(f"Index audit failed: {e}", file=sys.stderr)
        sys.exit(1)
