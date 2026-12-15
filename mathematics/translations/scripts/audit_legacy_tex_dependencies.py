#!/usr/bin/env python3
"""Static, non-publishing dependency preflight for migrated LaTeX books.

Scans reachable TeX files from main.tex. This is a best-effort parser, not
TeX execution: conditionals, generated names, class-defined paths, and system
packages/fonts require real XeLaTeX validation later.

python3 scripts/audit_legacy_tex_dependencies.py --output legacy-tex-dependency-report.json
python3 scripts/audit_legacy_tex_dependencies.py --strict
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from verify_legacy_migration import load_manifest

ROOT = Path(__file__).resolve().parents[1]

REF = re.compile(
    r"\\(input|include|subfile|includegraphics|includepdf|bibliography|"
    r"addbibresource|lstinputlisting|logo|cover)\s*(?:\[[^\]]*\]\s*)?\{([^{}]*)\}"
)
DIR_PATTERN = {
    "input": (".tex",), "include": (".tex",), "subfile": (".tex",),
    "includegraphics": (".pdf", ".png", ".jpg", ".jpeg", ".eps", ".webp"),
    "includepdf": (".pdf",), "bibliography": (".bib",),
    "addbibresource": (".bib",), "lstinputlisting": ("",),
    "logo": (".pdf", ".png", ".jpg", ".jpeg"),
    "cover": (".pdf", ".png", ".jpg", ".jpeg"),
}
TEX_COMMANDS = {"input", "include", "subfile"}
ADVISORY_COMMANDS = {"logo", "cover"}
TEX_DIRS = re.compile(r"\\(?:graphicspath|(?:def|gdef)\s*\\input@path)\s*\{((?:\{[^{}]*\}\s*)+)\}")
PATH_FRAGMENT = re.compile(r"\{([^{}]*)\}")
CLASS = re.compile(r"\\documentclass(?:\[[^\]]*\])?\{([^{}]+)\}")
PACKAGES = re.compile(r"\\(?:usepackage|RequirePackage)(?:\[[^\]]*\])?\{([^{}]+)\}")
FONT = re.compile(r"\\(?:setmainfont|setsansfont|setmonofont|setCJKmainfont|setCJKsansfont|setCJKmonofont)\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}")
# \newfontfamily has a command argument BEFORE its family argument.
NEW_FONT = re.compile(r"\\newfontfamily\s*(?:\[[^\]]*\]\s*)?(?:\{\\[^{}]+\}|\\[A-Za-z@]+)\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}")
WINDOWS_FONT_NAMES = {
    "times new roman", "simsun", "simhei", "kaiti", "fangsong",
    "microsoft yahei", "microsoft jhenghei", "dengxian",
}
CUSTOM_PAPER = re.compile(r"\bpaper(?:width|height)\s*=")
A4_PAPER = re.compile(r"\ba4paper\b")



def uncomment(source: str) -> str:
    lines = []
    for line in source.splitlines():
        escaped = 0
        for i, char in enumerate(line):
            if char == "\\":
                escaped += 1
            else:
                if char == "%" and escaped % 2 == 0:
                    line = line[:i]
                    break
                escaped = 0
        lines.append(line)
    return "\n".join(lines)


def literal(value: str) -> bool:
    return bool(value.strip()) and not any(c in value for c in "\\#*?\n\r")


def directory_hints(text: str) -> list[str]:
    found: list[str] = []
    for m in TEX_DIRS.finditer(text):
        for raw in PATH_FRAGMENT.findall(m.group(1)):
            if literal(raw) and raw not in found:
                found.append(raw)
    return found


def resolve(project: Path, parent: Path, name: str, command: str,
            search_dirs: list[str]) -> Path | None:
    # TeX normally resolves relative to the compilation working directory.
    # Parent and explicitly configured search paths are also considered to
    # avoid reporting uncertain legacy-relative paths as definitely missing.
    suffixes = DIR_PATTERN[command]
    extensions = ("",) if Path(name).suffix.lower() in suffixes else ("", *suffixes)
    candidate_dirs = [project, parent]
    for hint in search_dirs:
        candidate_dirs.extend([project / hint, parent / hint])
    for directory in candidate_dirs:
        for extension in extensions:
            candidate = directory / (name + extension)
            try:
                resolved = candidate.resolve()
                if resolved.is_relative_to(project.resolve()) and resolved.is_file():
                    return resolved
            except (OSError, RuntimeError):
                continue
    return None


def audit_book(project: Path) -> dict:
    pending = project / ".migration-pending"
    result: dict = {
        "book_id": project.name, "publication_gate_present": pending.is_file(),
        "scanned_tex_files": 0, "resolved_refs": 0, "missing": [],
        "dynamic": [], "fonts": [], "packages": [], "classes": [],
        "portability_warnings": [], "page_format_hints": [],
    }
    if not pending.is_file():
        result["missing"].append({"file": ".migration-pending", "kind": "release-gate",
                                  "target": ".migration-pending", "line": 0})
    seen: set[Path] = set()
    stack = [project / "main.tex"]
    search_dirs: list[str] = []
    missing_keys: set[tuple] = set()
    while stack:
        source = stack.pop()
        try:
            source = source.resolve()
        except (OSError, RuntimeError):
            continue
        if source in seen:
            continue
        seen.add(source)
        if not source.is_file() or not source.is_relative_to(project.resolve()):
            key = ("main.tex", "input", str(source), 0)
            if key not in missing_keys:
                result["missing"].append({"file": "main.tex", "kind": "input",
                                          "target": str(source), "line": 0})
                missing_keys.add(key)
            continue
        if source.suffix.lower() != ".tex":
            continue
        result["scanned_tex_files"] += 1
        text = uncomment(source.read_text(encoding="utf-8", errors="replace"))
        for hint in directory_hints(text):
            if hint not in search_dirs:
                search_dirs.append(hint)
        fonts_before = set(result["fonts"])
        for regex, field in ((CLASS, "classes"), (PACKAGES, "packages"),
                             (FONT, "fonts"), (NEW_FONT, "fonts")):
            for match in regex.finditer(text):
                for value in match.group(1).split(",") if field == "packages" else [match.group(1)]:
                    value = value.strip()
                    if value and value not in result[field]:
                        result[field].append(value)
        display_path = str(source.relative_to(project))
        for font in sorted(set(result["fonts"]) - fonts_before):
            if font.lower().strip() in WINDOWS_FONT_NAMES:
                warning = {
                    "file": display_path, "kind": "font-availability",
                    "value": font, "message": "Font is not guaranteed on Linux runners; check fontconfig or use a reviewed fallback.",
                }
                if warning not in result["portability_warnings"]:
                    result["portability_warnings"].append(warning)
        for kind, regex in (("custom-paper", CUSTOM_PAPER), ("a4paper", A4_PAPER)):
            if regex.search(text) and kind not in result["page_format_hints"]:
                result["page_format_hints"].append(kind)
        for match in REF.finditer(text):
            command, target = match.groups()
            line = text.count("\n", 0, match.start()) + 1
            for filename in (target.split(",") if command == "bibliography" else [target]):
                filename = filename.strip()
                ref = {"file": display_path, "line": line, "kind": command,
                       "target": filename}
                if not literal(filename):
                    result["dynamic"].append(ref)
                    continue
                matched = resolve(project, source.parent, filename, command, search_dirs)
                if matched is None:
                    if command in ADVISORY_COMMANDS:
                        ref["advisory"] = True
                    key = (display_path, command, filename, line)
                    if key not in missing_keys:
                        result["missing"].append(ref)
                        missing_keys.add(key)
                else:
                    result["resolved_refs"] += 1
                    if command in TEX_COMMANDS:
                        stack.append(matched)
    result["missing_count"] = len(result["missing"])
    result["blocking_count"] = sum(not x.get("advisory", False)
                                   for x in result["missing"])
    return result


def audit(root: Path, inventory: dict) -> dict:
    books = []
    for item in inventory["books"]:
        project = (root / item["target"]).resolve()
        if not project.is_relative_to(root.resolve()) or not project.is_dir():
            raise ValueError("Invalid or absent book directory: " + item["target"])
        books.append(audit_book(project))
    return {
        "schema_version": 1,
        "scope": "draft-only static dependencies; NOT XeLaTeX/PDF or license approval",
        "books": books,
        "summary": {
            "books": len(books), "tex_files_scanned": sum(b["scanned_tex_files"] for b in books),
            "resolved_references": sum(b["resolved_refs"] for b in books),
            "blocking_missing": sum(b["blocking_count"] for b in books),
            "missing_including_advisory": sum(b["missing_count"] for b in books),
            "dynamic_references": sum(len(b["dynamic"]) for b in books),
            "books_with_release_gate": sum(b["publication_gate_present"] for b in books),
            "portability_warnings": sum(len(b["portability_warnings"]) for b in books),
            "books_with_custom_page_size": sum("custom-paper" in b["page_format_hints"] for b in books),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, help="Write audit JSON for CI artifact")
    parser.add_argument("--strict", action="store_true",
                        help="Fail on missing literal paths or absent release gates")
    args = parser.parse_args()
    try:
        inv = load_manifest("inventory")
        report = audit(args.root, inv)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf-8")
        print(json.dumps(report["summary"], ensure_ascii=False))
        for book in report["books"]:
            for entry in book["missing"]:
                print(f"{book['book_id']}/{entry['file']}:{entry['line']}: "
                      f"{entry['kind']} -> {entry['target']}"
                      f"{' [advisory]' if entry.get('advisory') else ''}",
                      file=sys.stderr)
        return 1 if args.strict and report["summary"]["blocking_missing"] else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Legacy TeX dependency audit failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
