#!/usr/bin/env python3
"""执行基础、历史修订和逐轮审校的全部数学检查；任何失败均使构建失败。"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
HISTORY = ROOT / "audit" / "history" / "checks"


def collect_scripts():
    basic = ["verify_math.py", "verify_calculation.py", "verify_proof.py"]
    revisions = sorted(
        (p for p in HISTORY.glob("verify_revision*") if re.fullmatch(r"verify_revision\d+\.(py|js)", p.name)),
        key=lambda p: (int(re.search(r"\d+", p.name).group()), p.suffix))
    rounds = sorted(
        (p for p in HISTORY.glob("verify_round*.py") if re.fullmatch(r"verify_round\d+\.py", p.name)),
        key=lambda p: int(re.search(r"\d+", p.name).group()))
    supplements = sorted(p for p in HISTORY.glob("verify_xz*.py")
                         if re.fullmatch(r"verify_xz\d+_\d+\.py", p.name))
    final_round2 = sorted((ROOT / 'audit' / 'checks').glob('verify_final_round2_*.py'))
    return basic + [p.relative_to(ROOT).as_posix() for p in revisions + rounds + supplements + final_round2]


def main():
    scripts = collect_scripts()
    for index, name in enumerate(scripts, 1):
        print(f"[{index}/{len(scripts)}] {name}", flush=True)
        subprocess.run(["node" if name.endswith(".js") else sys.executable, name],
                       cwd=ROOT, check=True)
    print(f"全部 {len(scripts)} 个数学验证脚本通过。")


if __name__ == "__main__":
    main()
