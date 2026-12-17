#!/usr/bin/env python3
"""下载固定上游版本的 ElegantBook 类文件及许可证，不改变原文件。"""
from pathlib import Path
from urllib.request import urlopen, Request
from hashlib import sha1
ROOT=Path(__file__).resolve().parent
COMMIT='8b90c11e4a5ffd9d1e07174011303c133093d09c'
BASE=f'https://raw.githubusercontent.com/ElegantLaTeX/ElegantBook/{COMMIT}/'
for name,blob,out in [('elegantbook.cls','ad8bb9ce1d0669c8846cc90708901b823aedb72e','elegantbook.cls'),('License','22443139013ab40db49fd63c293bd28363c3548b','LICENSE-ElegantBook.txt')]:
    data=urlopen(Request(BASE+name,headers={'User-Agent':'gaoshu-book-build'}),timeout=30).read()
    actual=sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
    if actual!=blob: raise SystemExit(f'{name} Git blob 校验失败，不写入文件。')
    (ROOT/out).write_bytes(data)
    print(f'{out}: {actual} 已校验')
