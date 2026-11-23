#!/usr/bin/env python3
"""Static TeX preflight, not a TeX compiler and not a mathematical proof."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def strip_comments(source: str) -> str:
    # Ordinary LaTeX comments; escaped percent signs are preserved.
    return re.sub(r"(?<!\\)%[^\n]*", "", source)


def check_file(path: Path):
    source = strip_comments(path.read_text(encoding="utf-8"))
    brace = 0
    environments = []
    for i, ch in enumerate(source):
        if ch not in "{}":
            continue
        if i > 0 and source[i - 1] == "\\":
            continue
        brace += 1 if ch == "{" else -1
        if brace < 0:
            raise AssertionError(f"{path.name}: premature closing brace")
    assert brace == 0, (path.name, "brace balance", brace)

    for op, env in re.findall(r"\\(begin|end)\{([^{}]+)\}", source):
        if op == "begin":
            environments.append(env)
        else:
            assert environments, (path.name, "unexpected", env)
            before = environments.pop()
            assert before == env, (path.name, "mismatched", before, env)
    assert not environments, (path.name, "unclosed", environments)
    labels = re.findall(r"\\label\{([^{}]+)\}", source)
    refs = re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^{}]+)\}", source)
    return labels, refs


def main():
    source = (ROOT / "main.tex").read_text(encoding="utf-8")
    inputs = re.findall(r"\\input\{(chapters/[^{}]+)\}", strip_comments(source))
    assert len(inputs) == 55, ("expected chapters 19--73", len(inputs))
    all_files = [ROOT / "main.tex"]
    for number, rel in enumerate(inputs, start=19):
        assert re.match(rf"chapters/{number}_", rel), (number, rel)
        path = ROOT / (rel + ".tex")
        assert path.is_file(), rel
        all_files.append(path)

    label_owner = {}
    refs = []
    for path in all_files:
        labels, references = check_file(path)
        for label in labels:
            assert label not in label_owner, (
                "duplicate label", label, label_owner.get(label), path.name)
            label_owner[label] = path.name
        refs.extend((path.name, ref) for ref in references)

    missing = [(src, ref) for src, ref in refs if ref not in label_owner]
    assert not missing, ("unresolved references", missing)
    print(f"Static TeX checks passed: {len(inputs)} chapters, "
          f"{len(label_owner)} labels, {len(refs)} references.")
    print("This is not XeLaTeX compilation or proof verification.")


if __name__ == "__main__":
    main()
