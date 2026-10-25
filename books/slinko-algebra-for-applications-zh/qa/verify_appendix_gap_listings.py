#!/usr/bin/env python3
"""Verify the five *printed* GAP codec functions in Appendix A, section 9.2.3.

The separately shipped gap/letter_number.g was checked before, but the printed
TeX examples still contained obsolete INT_CHAR/CHAR_INT names. This verifier
extracts what a reader would copy from the LaTeX verbatim listings and checks
those definitions, without silently substituting the auxiliary file.

Without GAP: strict static examination plus an explicit SKIP. With GAP: an
actual interpreter invocation over all five printed definitions and test data.
This is a local program-level check, NOT a complete publication or PDF QA.
"""
from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess

BOOK = Path(__file__).resolve().parents[1]
CHAPTER = BOOK / "chapters" / "ch9_2_3.tex"
NAMES = ("LtoN", "NtoL", "LtoN1", "NtoL1", "CNtoL1")


def read_printed_functions() -> dict[str, str]:
    source = CHAPTER.read_text(encoding="utf-8")
    blocks = re.findall(
        r"\\begin\{verbatim\}(.*?)\\end\{verbatim\}", source, re.S
    )
    found: dict[str, str] = {}
    for name in NAMES:
        definitions: list[str] = []
        expression = re.compile(
            rf"(?ms)^{name}:=function\([^\n]*\)\n.*?^end;;[ \t]*$"
        )
        for block in blocks:
            definitions.extend(m.group(0) for m in expression.finditer(block))
        assert len(definitions) == 1, (
            f"expected exactly one complete, printed {name} definition; "
            f"found {len(definitions)}"
        )
        found[name] = definitions[0]

    combined = "\n".join(found.values())
    assert "INT_CHAR" not in combined and "CHAR_INT" not in combined, (
        "printed GAP listings still contain nonstandard character functions"
    )
    for name in ("LtoN", "LtoN1"):
        assert "IsChar" in found[name] and "IntChar(" in found[name], name
    assert "IsInt" in found["NtoL"] and "CharInt(" in found["NtoL"]
    assert "IsInt" in found["NtoL1"] and "CharInt(" in found["NtoL1"]
    assert "IsInt" in found["CNtoL1"] and "QuoInt" in found["CNtoL1"]
    assert "pair < 11 or pair > 36" in found["CNtoL1"]
    assert "NtoL1(pair)" in found["CNtoL1"]
    return found


def run_real_gap(definitions: dict[str, str]) -> None:
    gap = shutil.which("gap")
    if not gap:
        print("SKIP: real GAP runtime is not installed; printed definitions static-only")
        return

    snippet = "\n\n".join(definitions[name] for name in NAMES)
    exercise = r"""
for i in [0..25] do
    if LtoN(CharInt(i+65)) <> i or NtoL(i) <> CharInt(i+65) then
        Error("printed GAP A=0 mappings are incorrect");
    fi;
    if LtoN1(CharInt(i+65)) <> i+11
        or NtoL1(i+11) <> CharInt(i+65) then
        Error("printed GAP A=11 mappings are incorrect");
    fi;
od;
if NtoL(-1) <> 'Z' or NtoL(26) <> 'A' then
    Error("printed GAP modular boundary mappings incorrect");
fi;
if CNtoL1(1112131415161718192021222324252627282930313233343536)
    <> "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z" then
    Error("printed GAP two-digit codec roundtrip incorrect");
fi;
Print("PRINTED-GAP-CODEC-PASS\n");
QUIT;
"""
    run = subprocess.run(
        [gap, "-q"], cwd=BOOK, input=snippet + "\n" + exercise,
        capture_output=True, text=True, timeout=45, check=False,
    )
    combined = run.stdout + "\n" + run.stderr
    assert run.returncode == 0, combined[-4000:]
    assert "PRINTED-GAP-CODEC-PASS" in combined, combined[-4000:]
    assert "Error," not in combined, combined[-4000:]
    print("PASS: actual GAP executed all five printed codec definitions")


def main() -> None:
    definitions = read_printed_functions()
    print("PASS: five complete printed GAP definitions; modern character interfaces")
    run_real_gap(definitions)


if __name__ == "__main__":
    main()
