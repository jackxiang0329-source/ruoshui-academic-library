#!/usr/bin/env python3
"""统一历史符号复算入口：先核验原件 SHA，再在临时目录独立重跑。"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "docs/qa/MATH-REVIEW-ARCHIVE.json"

def load():
    obj = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    entries = obj["entries"]
    for path, entry in entries.items():
        data = entry["content"].encode("utf-8")
        sha = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
        if sha != entry["sha"] or len(data) != entry["bytes"]:
            raise ValueError("原件校验失败：" + path)
        if path.endswith(".py"):
            compile(entry["content"], path, "exec")
        elif path.endswith(".json"):
            json.loads(entry["content"])
    if len({p for pair in obj["pairs"] for p in pair}) != len(entries):
        raise ValueError("复算配对覆盖不全")
    return obj

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="仅核验原件与脚本语法")
    group.add_argument("--list", action="store_true", help="列出原脚本及报告")
    group.add_argument("--all", action="store_true", help="独立重跑全部历史复算")
    group.add_argument("--batch", help="原脚本文件名或原完整路径")
    group.add_argument("--extract", help="原完整路径；输出原文件字节到 stdout")
    args = parser.parse_args()
    obj = load()
    entries, pairs = obj["entries"], obj["pairs"]
    if args.check:
        print(f"PASS: {len(entries)}份原件 SHA、Python语法及JSON解析通过。仅档案检查。")
        return
    if args.list:
        for src, report in pairs:
            print(src, "->", report)
        return
    if args.extract:
        if args.extract not in entries:
            parser.error("不存在的原文件路径")
        sys.stdout.buffer.write(entries[args.extract]["content"].encode("utf-8"))
        return
    selected = pairs if args.all else [(s, r) for s, r in pairs if args.batch in (s, Path(s).name)]
    if not selected:
        parser.error("未找到批次；请使用 --list")
    for src, report in selected:
        with tempfile.TemporaryDirectory(prefix="math-review-") as tmp:
            work = Path(tmp)
            script = work / Path(src).name
            script.write_bytes(entries[src]["content"].encode("utf-8"))
            target = work / Path(report).name
            cmd = [sys.executable, str(script)]
            if src.startswith("scripts/"):
                cmd.append(str(target))
            subprocess.run(cmd, cwd=work, check=True)
            if not target.is_file():
                raise RuntimeError("未生成复算报告：" + report)
            actual = json.loads(target.read_text(encoding="utf-8"))
            expected = json.loads(entries[report]["content"])
            if actual != expected:
                raise RuntimeError("新旧复算结果不一致（可能为依赖版本差异）：" + report)
            print("PASS: 新旧报告JSON一致：" + report, flush=True)

if __name__ == "__main__":
    main()
