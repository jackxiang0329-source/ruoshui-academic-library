#!/usr/bin/env python3
"""全书正式构建入口；兼容模式仅用于排版诊断。"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

from assemble import DERIVED_OUTPUTS, QUESTION_IDS, SPECS
from verify_final_review import REVIEW_LEDGER, validate_review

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


VENDOR_TEMPLATE = Path("../../../vendor/elegantbook/4.7")
TEMPLATE_BLOBS = {
    "elegantbook.cls": "ad8bb9ce1d0669c8846cc90708901b823aedb72e",
    "LICENSE": "22443139013ab40db49fd63c293bd28363c3548b",
}


def verify_shared_template(resolved_class):
    """审校只使用仓库共享的固定版本；本入口不下载、不覆盖模板。"""
    folder = ROOT / VENDOR_TEMPLATE
    link = ROOT / "elegantbook.cls"
    expected = (folder / "elegantbook.cls").resolve()
    if not link.is_symlink() or link.resolve() != expected:
        raise SystemExit("审校需保留指向共享 ElegantBook 4.7 的项目符号链接。")
    if (ROOT / resolved_class).resolve() != expected:
        raise SystemExit("XeLaTeX 搜索到的 ElegantBook 不是仓库共享版本。")
    for name, digest in TEMPLATE_BLOBS.items():
        path = folder / name
        if not path.is_file():
            raise SystemExit(f"缺少共享模板文件：{name}；请检出完整仓库。")
        payload = path.read_bytes()
        actual = hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()
        if actual != digest:
            raise SystemExit(f"共享模板校验失败：{name}")
    print("共享 ElegantBook 4.7 类文件及许可证校验通过。", flush=True)


def run(args, report=None):
    print("+", " ".join(map(str, args)), flush=True)
    if report is None:
        subprocess.run(args, cwd=ROOT, check=True)
        return ""
    with report.open("wb") as stream:
        proc = subprocess.run(args, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
    body = report.read_text(encoding="utf-8", errors="replace")
    if proc.returncode:
        print(body, end="")
        proc.check_returncode()
    print(f"记录：{report.name}", flush=True)
    return body


def provenance(commit):
    if commit is None:
        return None
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("--source-commit 需要 40 位 Git SHA")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    change = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=no", "--", "."],
        cwd=ROOT, text=True)
    if head != commit or change.strip():
        raise SystemExit("提交号与当前干净工作树不一致，不能绑定产物。")
    return commit


def inspect_review_pdf(pdf, review):
    """仅在原版双次编译和严格日志通过后运行；不执行正式发布。"""
    from verify_pdf import check as check_navigation
    navigation = check_navigation(pdf, QUESTION_IDS)
    info = subprocess.check_output(["pdfinfo", str(pdf)], cwd=ROOT, text=True)
    metadata = {key.strip(): value.strip() for line in info.splitlines()
                for key, sep, value in [line.partition(":")] if sep}
    pages = metadata.get("Pages", "")
    if not re.fullmatch(r"[0-9]+", pages) or not 1 <= int(pages) <= 300:
        raise SystemExit("审校 PDF 须为 1 至 300 页。")
    if int(pages) != navigation["pages"]:
        raise SystemExit("Poppler 与 PyMuPDF 的 PDF 页数不一致。")
    blocked = review.blocked > 0
    return {"pages": int(pages), "pdf_info": metadata,
            "navigation_passed": True, "navigation": navigation, "release_gate_blocked": blocked}


REVIEW_EVIDENCE = ("main.log", "math-regression.txt", "final-review.txt")


def write_build_result(out, result, review=None):
    """把审校凭证及构建结果绑定在一份清单，最后原子写入候选标记。"""
    if review is not None:
        message = ("正式发布未通过；PDF 只供审校。\n" if review.blocked
                   else "台账门禁通过；仍须逐页视觉验收和显式发布。\n")
        (out / "final-review.txt").write_text(
            review.report(release=True) + message, encoding="utf-8")
        result["review_evidence_sha256"] = {
            name: hashlib.sha256((out / name).read_bytes()).hexdigest()
            for name in REVIEW_EVIDENCE
        }
    body = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    target = out / "build-result.json"
    pending = target.with_suffix(".json.tmp")
    pending.write_text(body, encoding="utf-8")
    pending.replace(target)
    print(body, end="", flush=True)


def verify_review_evidence(folder):
    """只核对已产出的候选包；不运行编译，不改动目录，也不判定正式发布。"""
    try:
        data = json.loads((folder / "build-result.json").read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("review_candidate") is not True:
            raise ValueError("清单不是成功审校的候选记录")
        proofs = data.get("review_evidence_sha256")
        if not isinstance(proofs, dict) or set(proofs) != set(REVIEW_EVIDENCE):
            raise ValueError("三份审校凭证清单不完整或有额外项")
        targets = {**proofs, "main.pdf": data.get("pdf_sha256")}
        for name, expected in targets.items():
            if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
                raise ValueError(f"SHA-256 格式无效：{name}")
            actual = hashlib.sha256((folder / name).read_bytes()).hexdigest()
            if actual != expected:
                raise ValueError(f"SHA-256 不一致：{name}")
    except (OSError, ValueError, UnicodeError) as exc:
        raise SystemExit(f"审校包核对失败：{exc}") from None
    print("审校包字节核对通过：PDF 与 3 份凭证；不代表正式发布。")
    return targets


def clean_output(out):
    """无论本次模式是否为完整审校，都不混留上一次的验收凭证。"""
    for name in ("main.pdf", "main.log", "main.aux", "main.toc", "main.out",
                 "build-result.json", "build-result.json.tmp", "navigation.txt", "final-review.txt",
                 "math-regression.txt", "pdfinfo.txt", "PDF-SHA256.txt",
                 "source-commit.txt", "release-gate.txt"):
        (out / name).unlink(missing_ok=True)



def prepare_inputs(args, math):
    """在开始检验和编译前固定输入清单；结果记录同一份输入。"""
    inputs = ["main.tex", "layout/cover.tex", "layout/standalone.tex", "layout/book-metadata.tex", "assemble.py",
              *(spec[0] for spec in SPECS), *(path.as_posix() for path in DERIVED_OUTPUTS),
              "verify_topics.py", "verify_final_review.py", REVIEW_LEDGER.as_posix(),
              "build_book.py"]
    if args.compat:
        inputs.append("layout/compat.tex")
    elif (ROOT / "elegantbook.cls").is_file():
        inputs.append("elegantbook.cls")
    scripts = []
    if math:
        from verify_all_math import TOPIC_CHECK, collect_scripts
        scripts = collect_scripts()
        inputs += ["verify_all_math.py", TOPIC_CHECK, *scripts]
    if args.review:
        inputs += ["verify_pdf.py", *((VENDOR_TEMPLATE / name).as_posix() for name in TEMPLATE_BLOBS)]
    return scripts, {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs}


def require_same_inputs(args, math, expected):
    try:
        same = prepare_inputs(args, math) == expected
    except OSError:
        same = False
    if not same:
        raise SystemExit("构建期间输入或数学脚本清单有变动；请重新构建，不复用本次产物。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compat", action="store_true", help="显式使用 ctexbook；不作为正式 ElegantBook 版本")
    parser.add_argument("--math", action="store_true", help="在编译前运行仓库中的历史数学抽检脚本（需 SymPy、Node.js）")
    parser.add_argument("--review", action="store_true", help="整套审校：数学、台账、原版实编、导航、页数及证据")
    parser.add_argument("--source-commit", help="审校时绑定已验证的干净 Git 工作树")
    parser.add_argument("--math-jobs", type=int, default=min(4, os.cpu_count() or 1),
                        help="数学脚本并发数（1 至 8）；用 1 串行复核")
    parser.add_argument("--verify-evidence", metavar="DIR", type=Path,
                        help="只读核对已有审校候选包中的 PDF、日志、回归和门禁")
    args = parser.parse_args()
    if args.verify_evidence is not None:
        if args.review or args.math or args.compat or args.source_commit:
            parser.error("--verify-evidence 与编译和回归模式互斥")
        verify_review_evidence(args.verify_evidence)
        return
    if not 1 <= args.math_jobs <= 8:
        parser.error("--math-jobs 必须为 1 至 8")
    if args.review and args.compat:
        parser.error("--review 不接受兼容模式")
    if args.source_commit and not args.review:
        parser.error("--source-commit 仅与 --review 连用")
    math = args.math or args.review
    mode = "compat" if args.compat else "elegantbook"
    cls = "ctexbook.cls" if args.compat else "elegantbook.cls"
    out = ROOT / "build" / mode
    out.mkdir(parents=True, exist_ok=True)
    clean_output(out)
    for executable in ("xelatex", "kpsewhich", *(("pdfinfo",) if args.review else ())):
        if not shutil.which(executable):
            raise SystemExit("缺少编译工具：" + executable)
    lookup = subprocess.run(["kpsewhich", cls], cwd=ROOT, capture_output=True, text=True)
    if lookup.returncode or not lookup.stdout.strip():
        raise SystemExit("缺少文档类 " + cls + "；请安装所需文档类。正式构建不自动降级。")
    if args.review:
        verify_shared_template(lookup.stdout.strip())
    bound_commit = provenance(args.source_commit) if args.review else None
    planned = prepare_inputs(args, math)
    math_scripts, inputs_sha256 = planned
    if not math:
        run([sys.executable, "assemble.py", "--check"])
    review = validate_review()
    if args.review:
        (out / "final-review.txt").write_text(
            review.report() + "本次编译和导航尚未验收，不得发布。\n", encoding="utf-8")
    else:
        print(review.report(), end="")
    math_elapsed = None
    if math:
        math_report = out / "math-regression.txt" if args.review else None
        started = time.monotonic()
        run([sys.executable, "verify_all_math.py", "--jobs", str(args.math_jobs)], math_report)
        math_elapsed = round(time.monotonic() - started, 3)
    require_same_inputs(args, math, planned)
    source = "layout/compat.tex" if args.compat else "main.tex"
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", "-jobname=main", "-output-directory=" + str(out), source]
    latex_seconds = []
    for _ in range(2):
        started = time.monotonic()
        run(cmd)
        latex_seconds.append(round(time.monotonic() - started, 3))
    pdf, log = out / "main.pdf", out / "main.log"
    if not pdf.is_file() or not pdf.stat().st_size or not log.is_file():
        raise SystemExit("未取得本次有效 PDF 和编译日志")
    log_text = log.read_text(encoding="utf-8", errors="replace")
    issues = {key: len(re.findall(pattern, log_text, flags=re.I))
              for key, pattern in LOG_ERRORS.items()}
    actual_class = bool(re.search(r"Document Class:\s+" + re.escape(cls[:-4]) + r"\b", log_text))
    if not actual_class:
        raise SystemExit("编译日志未确认预期文档类：" + cls)
    require_same_inputs(args, math, planned)
    passed = not any(issues.values())
    result = {
        "mode": mode,
        "document_class": cls,
        "latex_passes": len(latex_seconds),
        "latex_seconds": latex_seconds,
        "log_check_passed": passed,
        "issues": issues,
        "math_scripts_run": math,
        "math_jobs": args.math_jobs if math else None,
        "math_elapsed_seconds": math_elapsed,
        "math_script_files": math_scripts,
        "visual_review_completed": False,
        "inputs_sha256": inputs_sha256,
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
        "source_commit": bound_commit,
    }
    if not passed:
        write_build_result(out, result)
        raise SystemExit("编译生成 PDF，但日志质检未通过；不得标记为定稿。")
    if args.review:
        started = time.monotonic()
        result.update(inspect_review_pdf(pdf, review))
        result["pdf_review_seconds"] = round(time.monotonic() - started, 3)
        require_same_inputs(args, math, planned)
        result["review_candidate"] = True
    write_build_result(out, result, review if args.review else None)
    if args.review:
        print(f"审校候选 PDF：{result['pages']} 页，内部导航通过。未正式发布。")
    print("编译和日志检查通过；仍须实际逐页视觉验收。")


if __name__ == "__main__":
    main()
