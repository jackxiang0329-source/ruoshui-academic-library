#!/usr/bin/env python3
"""回归：考点表只维护初审依据，生成字段可重建，错误依据不能绕过门禁。"""
import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from assemble import DERIVED_OUTPUTS, REGISTER, REGISTER_FIELDS, SIMILARITY, SPECS, editorial_evidence  # noqa: E402

def main():
    # 先只读检查当前工程；下面的故障注入在独立临时副本中执行。
    subprocess.run([sys.executable, "assemble.py", "--check"], cwd=ROOT, check=True)
    assert SIMILARITY == Path("generated/topic-similarity.tsv")
    assert not (ROOT / "audit/topic-similarity-106.tsv").exists()
    baseline=(ROOT/REGISTER).read_bytes()
    official=editorial_evidence(ROOT/REGISTER)
    rows=list(csv.DictReader(baseline.decode().splitlines(),delimiter="\t"))
    projects=[f for f,*_ in SPECS]+["assemble.py","verify_topics.py"]
    with tempfile.TemporaryDirectory(prefix="gaoshu-topic-") as d:
        tmp=Path(d)
        for f in projects:
            shutil.copyfile(ROOT/f,tmp/f)
        def write(records):
            with (tmp/REGISTER).open("w",encoding="utf-8",newline="") as out:
                t=csv.DictWriter(out,REGISTER_FIELDS,delimiter="\t",lineterminator="\n")
                t.writeheader()
                t.writerows(records)
        def run(*args):
            return subprocess.run([sys.executable,"assemble.py",*args],cwd=tmp,capture_output=True,text=True)
        stale=[dict(row) for row in rows]
        stale[0]["主考点"]="人工误改派生字段"
        write(stale)
        assert run("--check").returncode!=0
        cmd=run(); assert cmd.returncode==0,cmd.stderr
        assert (tmp/REGISTER).read_bytes()==baseline
        assert editorial_evidence(tmp/REGISTER)==official
        assert run("--check").returncode==0
        # The legacy write entry point now regenerates all five outputs.
        derived = [tmp / path for path in DERIVED_OUTPUTS if path != REGISTER]
        generated = {f: f.read_bytes() for f in derived}
        for f in derived:
            f.unlink()
        write(stale)
        legacy = subprocess.run([sys.executable, "verify_topics.py"], cwd=tmp, capture_output=True, text=True)
        assert legacy.returncode == 0, legacy.stderr
        assert all(f.read_bytes() == content for f, content in generated.items())
        assert (tmp/REGISTER).read_bytes() == baseline
        assert run("--check").returncode == 0
        write(stale)
        stale_register = (tmp/REGISTER).read_bytes()
        legacy_check = subprocess.run([sys.executable, "verify_topics.py", "--check"],
                                      cwd=tmp, capture_output=True, text=True)
        assert legacy_check.returncode != 0 and "topic-register.tsv" in legacy_check.stderr
        assert (tmp/REGISTER).read_bytes() == stale_register
        write(rows)
        for target in derived:
            target.write_bytes(generated[target] + b"\n")
            before = target.read_bytes()
            checked = subprocess.run([sys.executable, "verify_topics.py", "--check"],
                                     cwd=tmp, capture_output=True, text=True)
            assert checked.returncode != 0 and target.name in checked.stderr
            assert target.read_bytes() == before
            target.write_bytes(generated[target])
        checked = subprocess.run([sys.executable, "verify_topics.py", "--check"],
                                 cwd=tmp, capture_output=True, text=True)
        assert checked.returncode == 0, checked.stderr
        assert checked.stdout == run("--check").stdout
        # This corrupts only a derived column after generated files exist.
        write(stale)
        bad=run("--check")
        assert bad.returncode!=0 and "topic-register.tsv" in (bad.stderr+bad.stdout)
        for change in ("duplicate","missing-evidence","wrong-level"):
            damage=[dict(row) for row in rows]
            have=next(row for row in damage if row["初审依据"])
            empty=next(row for row in damage if not row["初审依据"])
            if change=="duplicate":
                damage[-1]["题号"]=damage[0]["题号"]
            elif change=="missing-evidence":
                have["初审依据"]=""
            else:
                empty["初审依据"],have["初审依据"]=have["初审依据"],""
            write(damage)
            bad=run()
            assert bad.returncode!=0 and "初审依据" in (bad.stderr+bad.stdout) if change!="duplicate" else bad.returncode!=0
    print("考点生成回归通过：派生字段重建、证据保真、重复题号与错误证据拒绝。")

if __name__=="__main__":
    main()
