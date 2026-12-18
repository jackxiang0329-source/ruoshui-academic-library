#!/usr/bin/env python3
"""执行基础、历史修订和逐轮审校的全部数学检查；任何失败均使构建失败。"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
HISTORY = ROOT / "audit" / "history" / "checks"
CHECKS = ROOT / "audit" / "checks"
TOPIC_CHECK = (CHECKS / "check_topic_pipeline.py").relative_to(ROOT).as_posix()
BASELINE = tuple(CHECKS / name for name in ("verify_math.py", "verify_calculation.py", "verify_proof.py"))


def collect_scripts():
    revisions = sorted(
        (p for p in HISTORY.glob("verify_revision*") if re.fullmatch(r"verify_revision\d+\.(py|js)", p.name)),
        key=lambda p: (int(re.search(r"\d+", p.name).group()), p.suffix))
    rounds = sorted(
        (p for p in HISTORY.glob("verify_round*.py") if re.fullmatch(r"verify_round\d+\.py", p.name)),
        key=lambda p: int(re.search(r"\d+", p.name).group()))
    supplements = sorted(p for p in HISTORY.glob("verify_xz*.py")
                         if re.fullmatch(r"verify_xz\d+_\d+\.py", p.name))
    final_round2 = sorted(CHECKS.glob('verify_final_round2_*.py'))
    return [p.relative_to(ROOT).as_posix() for p in [*BASELINE, *revisions, *rounds, *supplements, *final_round2]]


def script_command(name):
    if ROOT / name in BASELINE:
        return [sys.executable, "-m", ".".join(Path(name).with_suffix("").parts)]
    return ["node" if name.endswith(".js") else sys.executable, name]


def run_isolated(name):
    return subprocess.run(script_command(name), cwd=ROOT, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, errors="replace", check=True)


def main(jobs=1):
    scripts = collect_scripts()
    if any(s.endswith(".js") for s in scripts) and not shutil.which("node"):
        raise SystemExit("数学历史抽检需要 Node.js；不得跳过 JavaScript 检查。")
    subprocess.run([sys.executable, TOPIC_CHECK], cwd=ROOT, check=True)
    if jobs == 1:
        for index, name in enumerate(scripts, 1):
            print(f"[{index}/{len(scripts)}] {name}", flush=True)
            subprocess.run(script_command(name), cwd=ROOT, check=True)
    else:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = [pool.submit(run_isolated, name) for name in scripts]
            try:
                for index, (name, future) in enumerate(zip(scripts, futures), 1):
                    print(f"[{index}/{len(scripts)}] {name}", flush=True)
                    try:
                        output = future.result().stdout
                    except subprocess.CalledProcessError as exc:
                        print(exc.stdout or "", end="", flush=True)
                        raise
                    print(output or "", end="", flush=True)
            finally:
                for future in futures:
                    future.cancel()
    print(f"全部 {len(scripts)} 个数学验证脚本通过。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1, help="独立数学脚本的并发进程数（1 至 8）；合稿门禁始终先跑")
    args = parser.parse_args()
    if not 1 <= args.jobs <= 8:
        parser.error("--jobs 必须为 1 至 8")
    main(args.jobs)
