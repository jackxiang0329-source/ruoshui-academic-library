#!/usr/bin/env python3
"""Five-stage Slinko remediation, stage 1/5: formerly unfixed GAP examples.

Static source checks always execute; actual GAP code is exercised when the
GAP executable is available. Never claim a real GAP run when it is absent.
"""
from pathlib import Path
import shutil
import subprocess

BOOK = Path(__file__).resolve().parents[1]


def check_sources():
    field = (BOOK / "chapters/ch9_4_3.tex").read_text(encoding="utf8")
    letter = (BOOK / "chapters/ch9_2_3.tex").read_text(encoding="utf8")
    gap_path = BOOK / "gap/letter_number.g"
    assert gap_path.exists(), "GAP reader file not shipped with sources"
    gap_source = gap_path.read_text(encoding="utf8")

    # 'List' is a built-in read-only global, not a safe user variable.
    assert "gap> List:=Elements(F);" not in field
    assert "value[i]:=Int(List[i]);" not in field
    assert "gap> fieldElems:=Elements(F);" in field
    assert "value[i]:=Int(fieldElems[i]);" in field

    # The two historical external files are not shipped with the translation.
    assert 'Read("LettertoNumber");' not in letter
    assert 'Read("NumbertoLetter");' not in letter
    assert 'Read("gap/letter_number.g");' in letter
    assert "gap/letter\\_number.g" in letter

    required = ("LtoN", "NtoL", "LtoN1", "NtoL1", "CNtoL1")
    for name in required:
        assert f"{name} := function(" in gap_source
        assert f"{name}:=function(" in letter or name in ("LtoN", "NtoL", "LtoN1")
    assert "pair < 11 or pair > 36" in gap_source
    assert "pair < 11 or pair > 36" in letter
    assert "joel <= 0" in letter
    assert "n <= 0" in gap_source
    assert "IntChar(ch)" in gap_source
    assert "CharInt((n - 11) + 65)" in gap_source
    assert "gap> List:=" not in gap_source
    assert "CNtoL1(1112131415161718192021222324252627282930313233343536)" in gap_source

    # Check mathematical mapping independently of GAP runtime.
    for idx, char in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        assert ord(char) - 65 == idx
        assert chr(idx + 65) == char
        assert ord(char) - 65 + 11 == idx + 11
        assert chr((idx + 11) - 11 + 65) == char
    encoded = "".join(str(n) for n in range(11, 37))
    assert len(encoded) == 52
    assert " ".join(chr(int(encoded[i:i+2]) - 11 + 65)
                    for i in range(0, len(encoded), 2)) == \
           " ".join("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    print("PASS: source anchors, 26 one- and two-digit maps, 26-pair example")


def check_real_gap_if_installed():
    gap = shutil.which("gap")
    if gap is None:
        print("SKIP: real GAP runtime is not installed; source checks only")
        return
    command = (
        'Read("gap/letter_number.g");;\n'
        'if CNtoL1(1112131415161718192021222324252627282930313233343536)'
        ' <> "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"'
        ' then Error("bad GAP codec"); fi;\n'
        'Print("GAP-LETTER-CODEC-PASS\\n");\nQUIT;\n'
    )
    completed = subprocess.run(
        [gap, "-q"], cwd=BOOK, input=command,
        text=True, capture_output=True, timeout=40, check=False,
    )
    combined = completed.stdout + completed.stderr
    assert completed.returncode == 0, combined[-2000:]
    assert "GAP-LETTER-CODEC-PASS" in combined, combined[-2000:]
    assert "Error," not in combined, combined[-2000:]
    print("PASS: actual GAP interpreter loaded the helper and decoded example")


if __name__ == "__main__":
    check_sources()
    check_real_gap_if_installed()
