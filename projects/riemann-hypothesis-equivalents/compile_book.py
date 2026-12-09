#!/usr/bin/env python3
"""Compile the book using the shared ElegantBook class with a local bibliography compatibility adjustment."""
from pathlib import Path
import shutil
import subprocess
import tempfile

project = Path(__file__).resolve().parent
root = project.parent.parent
template = root / "templates" / "elegantbook" / "elegantbook.cls"
old = "\\RequirePackage[\n  backend=\\ELEGANT@bibend,\n  citestyle=\\ELEGANT@citestyle,\n  bibstyle=\\ELEGANT@bibstyle]{biblatex}"
with tempfile.TemporaryDirectory(prefix="rh-equivalents-") as directory:
    build = Path(directory)
    cls = template.read_text(encoding="utf-8")
    if cls.count(old) != 1:
        raise RuntimeError("ElegantBook bibliography loading changed; review compatibility adjustment.")
    (build / "elegantbook.cls").write_text(cls.replace(old, "% Use the native LaTeX manual bibliography for this book."), encoding="utf-8")
    for filename in ("main.tex", "book-style.tex"):
        shutil.copy2(project / filename, build / filename)
    for _ in range(3):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "main.tex"], cwd=build, check=True)
    shutil.copy2(build / "main.pdf", project / "main.pdf")
    shutil.copy2(build / "main.log", project / "main.log")
