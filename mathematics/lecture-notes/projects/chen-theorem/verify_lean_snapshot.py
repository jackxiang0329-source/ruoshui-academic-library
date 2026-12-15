#!/usr/bin/env python3
"""核对外部Lean快照，不执行其中的代码，也不代替内核审计。"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def verify(root, lock):
    root = root.resolve()
    require(Path(git(root, 'rev-parse', '--show-toplevel')).resolve() == root,
            '指定路径不是仓库根目录')
    require(re.fullmatch(r'[0-9a-f]{40}', lock['commit']), '非法提交哈希')
    require(git(root, 'rev-parse', 'HEAD') == lock['commit'], 'HEAD与锁定提交不同')
    require(not git(root, 'status', '--porcelain', '--untracked-files=all'), '工作树不干净')
    seen = set()
    for entry in lock['files']:
        name = entry['path']
        p = PurePosixPath(name)
        require(not p.is_absolute() and '..' not in p.parts and name not in seen,
                f'非法或重复路径：{name}')
        seen.add(name)
        f = root / name
        require(f.is_file() and f.resolve().is_relative_to(root), f'文件缺失或越界：{name}')
        require(blob(f) == entry['blob'], f'文件内容指纹不同：{name}')
    require({'formal/lean-toolchain', 'formal/lake-manifest.json'} <= seen, '锁缺少版本文件')
    require((root/'formal/lean-toolchain').read_text().strip() == lock['lean_toolchain'], 'Lean版本不一致')
    manifest = json.loads((root/'formal/lake-manifest.json').read_text())
    revisions = [p['rev'] for p in manifest['packages'] if p['name'] == 'mathlib']
    require(revisions == [lock['mathlib_commit']], 'Mathlib版本不一致')
    return {'commit': lock['commit'], 'files': len(seen), 'status': 'snapshot_preflight_only'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    parser.add_argument('--lock', type=Path, default=Path(__file__).with_name('lean-lock.json'))
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.repository, json.loads(args.lock.read_text())), ensure_ascii=False))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'快照预检失败：{exc}\n')
