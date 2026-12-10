#!/usr/bin/env python3
"""最终TeX日志的出版级门禁；不代替逐页视觉审校。"""
import argparse
import json
import re
from pathlib import Path


def inspect(log):
    hard = []
    layout = []
    warnings = []
    fatal = re.compile(r"Undefined control sequence|Missing character:|There were undefined references|(?:Citation|Reference) .* undefined|There were multiply-defined labels|Label .* multiply defined|destination with the same identifier|duplicate destination|name\{[^}]+\} has been referenced but does not exist|Please \(re\)run Biber|Label\(s\) may have changed|Rerun to get cross-references right|Please rerun LaTeX|Please rerun latex|Emergency stop|Fatal error", re.I)
    overfull = re.compile(r"Overfull \\[hv]box \(([0-9.]+)pt too (?:wide|high)\)")
    for n, line in enumerate(log.splitlines(), 1):
        if fatal.search(line):
            hard.append({"line": n, "message": line})
        match = overfull.search(line)
        if match:
            layout.append({"line": n, "points": float(match.group(1)), "message": line})
        elif "Warning" in line or "Underfull" in line:
            warnings.append({"line": n, "message": line})
    if not re.search(r"(?m)^Output written on .+\.(?:pdf|xdv) \(\d+ pages?(?:, [0-9]+ bytes)?\)", log):
        hard.append({"line": None, "message": "最终日志缺少PDF或XDV生成记录"})
    return {"hard_errors": hard, "overfull_boxes": layout, "warnings": warnings,
            "status": "fail" if hard or layout else "pass"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    result = inspect(args.log.read_text(encoding="utf-8", errors="replace"))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"TeX终稿日志：{result['status']}；{len(result['hard_errors'])}项硬错误，{len(result['overfull_boxes'])}项溢出，{len(result['warnings'])}项其他警告")
    return int(result["status"] != "pass")


if __name__ == "__main__":
    raise SystemExit(main())
