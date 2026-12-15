#!/usr/bin/env python3
"""Build one book using the exact vendored ElegantBook class; fail closed."""
import argparse
import os
from pathlib import Path
import re
import subprocess

CLASS_BLOB = 'ad8bb9ce1d0669c8846cc90708901b823aedb72e'


def run(args, cwd, env=None):
    return subprocess.check_output(args, cwd=cwd, env=env, text=True).strip()


def build(root, book, expected_blob=CLASS_BLOB):
    root = Path(root).resolve()
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', book):
        raise ValueError('Invalid book ID')
    directory = (root / 'books' / book).resolve()
    if directory.parent != (root / 'books').resolve() or not (directory / 'main.tex').is_file():
        raise ValueError('Missing or invalid book entrypoint')
    cls = (root / 'vendor/elegantbook/4.7/elegantbook.cls').resolve()
    if not cls.is_relative_to(root) or run(['git', 'hash-object', str(cls)], root) != expected_blob:
        raise ValueError('Vendored class hash mismatch')
    if (directory / 'elegantbook.cls').exists() or (directory / 'elegantbook.cls').is_symlink():
        raise ValueError('Wrong class selected: local shadow exists')
    env = dict(os.environ, TEXINPUTS=str(cls.parent) + os.pathsep)
    selected = Path(run(['kpsewhich', 'elegantbook.cls'], directory, env))
    if (directory / selected).resolve() != cls:
        raise ValueError('Wrong class selected before compilation')
    subprocess.run(['latexmk', '-g', '-xelatex', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error', '-recorder', 'main.tex'], cwd=directory, env=env, check=True)
    pdf, fls, log = (directory / ('main.' + ext) for ext in ('pdf', 'fls', 'log'))
    if not pdf.is_file() or not pdf.stat().st_size:
        raise ValueError('Missing PDF')
    classes = {(directory / line[6:]).resolve() for line in fls.read_text(errors='replace').splitlines() if line.startswith('INPUT ') and Path(line[6:]).name == 'elegantbook.cls'}
    if classes != {cls}:
        raise ValueError('Recorder did not confirm the pinned class exclusively')
    warning = re.compile(r'Overfull .*box|Missing character:|Font Warning|There were undefined references|There were undefined citations|Reference .+ undefined|Citation .+ undefined')
    if warning.search(log.read_text(errors='replace')):
        raise ValueError('Unresolved build quality warning')
    print('PASS: pinned class, PDF, recorder and warning checks')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('book')
    args = p.parse_args()
    build(Path(__file__).resolve().parents[1], args.book)
