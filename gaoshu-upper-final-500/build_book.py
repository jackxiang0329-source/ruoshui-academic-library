#!/usr/bin/env python3
"""全书正式构建入口；兼容模式仅用于排版诊断。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LOG_ERRORS = {
    "missing_glyph": r"Missing character:",
    "undefined_command": r"Undefined control sequence",
    "latex_error": r"(?:LaTeX|Package [^\n]+) Error:",
    "overfull_box": r"Overfull \\[hv]box",
    "undefined_reference": r"(?:undefined references|Reference [^\n]+ undefined)",
    "rerun_required": r"(?:Label\(s\) may have changed|Rerun to get cross-references right|Rerun to get outlines right|rerunfilecheck Warning: File [^\n]+ has changed)",
    "bad_destination": r"(?:destination with the same identifier|destination [^\n]+ does not exist|duplicate destination)",
}


def run(args):
    print("+", " ".join(map(str, args)), flush=True)
    subprocess.run(args, cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compat", action="store_true", help="显式使用 ctexbook；不作为正式 ElegantBook 版本")
    parser.add_argument("--math", action="store_true", help="在编译前运行全部数学抽检脚本（需 SymPy）")
    args = parser.parse_args()
    mode = "compat" if args.compat else "elegantbook"
    cls = "ctexbook.cls" if args.compat else "elegantbook.cls"
    out = ROOT / "build" / mode
    out.mkdir(parents=True, exist_ok=True)
    # 移除上次残留的同名产物，防止失败后误读旧 PDF 或旧验收记录。
    for name in ("main.pdf", "main.log", "main.aux", "main.toc", "main.out", "build-result.json", "navigation.txt"):
        (out / name).unlink(missing_ok=True)
    for executable in ("xelatex", "kpsewhich"):
        if not shutil.which(executable):
            raise SystemExit("缺少编译工具：" + executable)
    lookup = subprocess.run(["kpsewhich", cls], cwd=ROOT, capture_output=True, text=True)
    if lookup.returncode or not lookup.stdout.strip():
        raise SystemExit("缺少文档类 " + cls + "；请安装所需文档类。正式构建不自动降级。")
    run([sys.executable, "assemble.py", "--check"])
    run([sys.executable, "verify_topics.py", "--check"])
    if args.math:
        for script in ("verify_math.py", "verify_calculation.py", "verify_proof.py", "verify_revision12.py", "verify_revision13.py", "verify_revision14.py", "verify_revision15.py", "verify_revision16.py", "verify_revision17.py", "verify_revision18.py", "verify_revision19.py", "verify_revision20.py", "verify_revision21.py", "verify_revision22.py", "verify_revision23.py", "verify_revision24.py", "verify_revision25.py", "verify_revision26.py", "verify_revision27.py", "verify_revision28.py", "verify_revision29.py", "verify_revision30.py", "verify_revision31.py"):
            run([sys.executable, script])
    source = "compat.tex" if args.compat else "main.tex"
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", "-jobname=main", "-output-directory=" + str(out), source]
    run(cmd)
    run(cmd)
    pdf, log = out / "main.pdf", out / "main.log"
    if not pdf.is_file() or not pdf.stat().st_size or not log.is_file():
        raise SystemExit("未取得本次有效 PDF 和编译日志")
    log_text = log.read_text(encoding="utf-8", errors="replace")
    issues = {key: len(re.findall(pattern, log_text, flags=re.I))
              for key, pattern in LOG_ERRORS.items()}
    actual_class = bool(re.search(r"Document Class:\s+" + re.escape(cls[:-4]) + r"\b", log_text))
    if not actual_class:
        raise SystemExit("编译日志未确认预期文档类：" + cls)
    inputs = ["main.tex", "cover.tex", "assemble.py", "01-fill.tex", "02-choice.tex",
              "03-judgment.tex", "04-calculation.tex", "05-proof.tex",
              "generated/questions.tex", "generated/answers.tex", "generated/index.tex",
              "verify_topics.py", "topic-register.tsv", "audit/topic-similarity-80.tsv"]
    if args.compat:
        inputs.append("compat.tex")
    elif (ROOT / "elegantbook.cls").is_file():
        inputs.append("elegantbook.cls")
    if args.math:
        inputs += ["verify_math.py", "verify_calculation.py", "verify_proof.py", "verify_revision12.py", "verify_revision13.py", "verify_revision14.py", "verify_revision15.py", "verify_revision16.py", "verify_revision17.py", "verify_revision18.py", "verify_revision19.py", "verify_revision20.py", "verify_revision21.py", "verify_revision22.py", "verify_revision23.py", "verify_revision24.py", "verify_revision25.py", "verify_revision26.py", "verify_revision27.py", "verify_revision28.py", "verify_revision29.py", "verify_revision30.py", "verify_revision31.py"]
    passed = not any(issues.values())
    result = {
        "mode": mode,
        "document_class": cls,
        "latex_passes": 2,
        "log_check_passed": passed,
        "issues": issues,
        "math_scripts_run": args.math,
        "visual_review_completed": False,
        "inputs_sha256": {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs},
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
    }
    (out / "build-result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not passed:
        raise SystemExit("编译生成 PDF，但日志质检未通过；不得标记为定稿。")
    print("编译和日志检查通过；仍须实际逐页视觉验收。")


if __name__ == "__main__":
    main()
