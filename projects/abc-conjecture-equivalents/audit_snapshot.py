#!/usr/bin/env python3
"""核对便携版嵌入原件、Git blob 标记及实际主稿。"""
from pathlib import Path
import hashlib
import re


def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def verify(root):
    raw = (root / "portable/abc-portable.tex").read_bytes()
    main = (root / "main.tex").read_bytes()
    bib = (root / "references.bib").read_bytes()
    cls = (root / "../../templates/elegantbook/elegantbook.cls").read_bytes()
    marker = re.search(rb"^% .*?blob: main=([0-9a-f]{40}); bib=([0-9a-f]{40}); class=([0-9a-f]{40})\r?$", raw, re.M)
    if marker is None:
        raise ValueError("便携版缺少完整源码标记")
    expected = [git_blob(x).encode("ascii") for x in (main, bib, cls)]
    if list(marker.groups()) != expected:
        raise ValueError("便携版来源 Git blob 与实际原件不符")
    end = b"\\end{filecontents*}\n"
    after = 0
    for filename, original in ((b"elegantbook.cls", cls), (b"references.bib", bib)):
        start = b"\\begin{filecontents*}{" + filename + b"}\n"
        i = raw.index(start, after) + len(start)
        j = raw.index(end, i)
        # 内嵌文件允许封装时补齐末尾换行，不能掩盖内部差异。
        if raw[i:j].rstrip(b"\r\n") != original.rstrip(b"\r\n"):
            raise ValueError(f"内嵌 {filename.decode()} 与原件不符")
        after = j + len(end)
    body = re.sub(rb"^% !TeX program = xelatex\r?\n", b"", main, count=1)
    if raw[after:] != body:
        raise ValueError("便携版正文与主稿不符")
    print("便携版：主稿、书目、模板正文及三项Git blob标记均一致")


if __name__ == "__main__":
    verify(Path(__file__).resolve().parent)
