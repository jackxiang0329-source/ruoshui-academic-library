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

from assemble import GENERATED, QUESTION_IDS, SPECS
from verify_topics import REGISTER, SIMILARITY
from verify_final_review import validate_review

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


def run(args, report=None, *, append=False):
    print("+", " ".join(map(str, args)), flush=True)
    if report is None:
        subprocess.run(args, cwd=ROOT, check=True)
        return ""
    with report.open("ab" if append else "wb") as stream:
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


def record_review(out, pdf, review):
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
    gate = out / "final-review.txt"
    blocked = review.blocked > 0
    gate.write_text(review.report(release=True) +
                    ("正式发布未通过；PDF 只供审校。\n" if blocked
                     else "台账门禁通过；仍须逐页视觉验收和显式发布。\n"),
                    encoding="utf-8")
    return {"pages": int(pages), "pdf_info": metadata,
            "navigation_passed": True, "navigation": navigation, "release_gate_blocked": blocked}


def clean_output(out):
    """无论本次模式是否为完整审校，都不混留上一次的验收凭证。"""
    for name in ("main.pdf", "main.log", "main.aux", "main.toc", "main.out",
                 "build-result.json", "navigation.txt", "final-review.txt",
                 "math-regression.txt", "pdfinfo.txt", "PDF-SHA256.txt",
                 "source-commit.txt", "release-gate.txt"):
        (out / name).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compat", action="store_true", help="显式使用 ctexbook；不作为正式 ElegantBook 版本")
    parser.add_argument("--math", action="store_true", help="在编译前运行仓库中的历史数学抽检脚本（需 SymPy、Node.js）")
    parser.add_argument("--review", action="store_true", help="整套审校：数学、台账、原版实编、导航、页数及证据")
    parser.add_argument("--source-commit", help="审校时绑定已验证的干净 Git 工作树")
    args = parser.parse_args()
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
    run([sys.executable, "assemble.py", "--check"])
    ledger_paths = (ROOT / REGISTER, ROOT / "audit/final-review.tsv")
    ledger_snapshot = tuple(p.read_bytes() for p in ledger_paths)
    review = validate_review()
    if args.review:
        (out / "final-review.txt").write_text(
            review.report() + "本次编译和导航尚未验收，不得发布。\n", encoding="utf-8")
    else:
        print(review.report(), end="")
    math_scripts = []
    if math:
        math_report = out / "math-regression.txt" if args.review else None
        run([sys.executable, "audit/checks/check_topic_pipeline.py"], math_report)
        from verify_all_math import collect_scripts
        math_scripts = collect_scripts()
        if any(s.endswith(".js") for s in math_scripts) and not shutil.which("node"):
            raise SystemExit("数学历史抽检需要 Node.js；不得跳过 JavaScript 检查。")
        run([sys.executable, "verify_all_math.py"], math_report, append=True)
    source = "layout/compat.tex" if args.compat else "main.tex"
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
    inputs = ["main.tex", "layout/cover.tex", "assemble.py",
              *(spec[0] for spec in SPECS), *(path.as_posix() for path in GENERATED),
              "verify_topics.py", REGISTER.as_posix(), SIMILARITY.as_posix(),
              "verify_final_review.py", "audit/final-review.tsv"]
    if args.compat:
        inputs.append("layout/compat.tex")
    elif (ROOT / "elegantbook.cls").is_file():
        inputs.append("elegantbook.cls")
    if math:
        inputs += ["verify_all_math.py", "audit/checks/check_topic_pipeline.py"] + math_scripts
    if args.review:
        inputs += [(VENDOR_TEMPLATE / name).as_posix() for name in TEMPLATE_BLOBS]
    inputs.append("build_book.py")
    passed = not any(issues.values())
    result = {
        "mode": mode,
        "document_class": cls,
        "latex_passes": 2,
        "log_check_passed": passed,
        "issues": issues,
        "math_scripts_run": math,
        "math_script_files": math_scripts,
        "visual_review_completed": False,
        "inputs_sha256": {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs},
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
        "source_commit": bound_commit,
    }
    (out / "build-result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not passed:
        raise SystemExit("编译生成 PDF，但日志质检未通过；不得标记为定稿。")
    if args.review:
        if tuple(p.read_bytes() for p in ledger_paths) != ledger_snapshot:
            raise SystemExit("审校期间台账有变动；请重新构建，不复用旧判断。")
        result.update(record_review(out, pdf, review))
        result["review_candidate"] = True
        result["inputs_sha256"]["verify_pdf.py"] = hashlib.sha256((ROOT / "verify_pdf.py").read_bytes()).hexdigest()
        (out / "build-result.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"审校候选 PDF：{result['pages']} 页，内部导航通过。未正式发布。")
    print("编译和日志检查通过；仍须实际逐页视觉验收。")


if __name__ == "__main__":
    main()
