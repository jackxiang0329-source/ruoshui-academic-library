#!/usr/bin/env python3
"""Conservative static audit. TeX compilation is the authoritative syntax check."""
import collections
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parents[1]
def audit(entry):
    seen = set()
    missing = []
    repeats = []
    labels = collections.defaultdict(list)
    refs = collections.defaultdict(list)
    cites = collections.defaultdict(list)
    bib = set()
    chapters = 0
    def visit(path):
        nonlocal chapters
        path = path.resolve()
        if path in seen:
            repeats.append(str(path.relative_to(root)))
            return
        if not path.is_file():
            missing.append(str(path))
            return
        seen.add(path)
        rel = str(path.relative_to(root))
        for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = re.split(r"(?<!\\)%", raw, maxsplit=1)[0]
            loc = f"{rel}:{lineno}"
            chapters += len(re.findall(r"\\chapter\s*\{", line))
            for name in re.findall(r"\\label\s*\{([^{}]+)\}", line):
                labels[name].append(loc)
            for name in re.findall(r"\\(?:ref|eqref|pageref|autoref|nameref)\s*\{([^{}]+)\}", line):
                refs[name].append(loc)
            for names in re.findall(r"\\cite\s*\{([^{}]+)\}", line):
                for name in names.split(","):
                    cites[name.strip()].append(loc)
            bib.update(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^{}]+)\}", line))
            for name in re.findall(r"\\(?:input|include)\s*\{([^{}]+)\}", line):
                child = pathlib.Path(name)
                visit(root / (child if child.suffix else child.with_suffix(".tex")))
    visit(root / entry)
    return {"entry": entry, "files": len(seen), "numbered_chapter_commands": chapters,
            "missing_inputs": missing, "repeated_inputs": repeats,
            "duplicate_labels": {k:v for k,v in labels.items() if len(v)>1},
            "undefined_refs": {k:v for k,v in refs.items() if k not in labels},
            "undefined_cites": {k:v for k,v in cites.items() if k not in bib}}
results = [audit(entry) for entry in ("closure-main.tex", "main.tex")]
print(json.dumps(results, ensure_ascii=False, indent=2))
sys.exit(any(any(r[k] for k in ("missing_inputs","repeated_inputs","duplicate_labels",
                                "undefined_refs","undefined_cites")) for r in results))
