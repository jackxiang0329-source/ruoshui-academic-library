#!/usr/bin/env python3
"""使用原 ElegantBook 模板编译全书；兼容调整只发生在临时目录。"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import tempfile

project = Path(__file__).resolve().parent
root = project.parent.parent
template = root / "templates" / "elegantbook" / "elegantbook.cls"
diagnostics = project / "build-diagnostics"
diagnostics.mkdir(exist_ok=True)
inputs = [project / "main.tex", project / "book-style.tex", template]
old = "\\RequirePackage[\n  backend=\\ELEGANT@bibend,\n  citestyle=\\ELEGANT@citestyle,\n  bibstyle=\\ELEGANT@bibstyle]{biblatex}"

def git_blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

manifest = {
    "source_git_blobs": {str(p.relative_to(root)): git_blob_sha(p) for p in inputs},
    "engine": "xelatex",
    "passes": 3,
    "bibliography": "native LaTeX thebibliography; shared class unchanged",
}
(diagnostics / "source-manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
with tempfile.TemporaryDirectory(prefix="rh-equivalents-") as directory:
    build = Path(directory)
    cls = template.read_text(encoding="utf-8")
    if cls.count(old) != 1:
        raise RuntimeError("ElegantBook 的书目加载方式已变更，请重新核对兼容调整。")
    (build / "elegantbook.cls").write_text(
        cls.replace(old, "% Use the native LaTeX manual bibliography for this book."),
        encoding="utf-8"
    )
    for filename in ("main.tex", "book-style.tex"):
        shutil.copy2(project / filename, build / filename)
    try:
        for pass_number in range(1, 4):
            print(f"XeLaTeX 第 {pass_number}/3 轮", flush=True)
            with (diagnostics / f"xelatex-pass-{pass_number}.log").open("wb") as log:
                subprocess.run(
                    ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                     "-file-line-error", "main.tex"],
                    cwd=build, stdout=log, stderr=subprocess.STDOUT, check=True
                )
    finally:
        if (build / "main.log").is_file():
            shutil.copy2(build / "main.log", diagnostics / "main.log")
    pdf = build / "main.pdf"
    if not pdf.is_file() or pdf.stat().st_size == 0:
        raise RuntimeError("未生成有效的 PDF 文件。")
    shutil.copy2(pdf, project / "main.pdf")
    shutil.copy2(build / "main.log", project / "main.log")
    manifest["pdf_sha256"] = hashlib.sha256(pdf.read_bytes()).hexdigest()
    manifest["pdf_bytes"] = pdf.stat().st_size
    (diagnostics / "source-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("三轮编译完成：", project / "main.pdf", flush=True)
