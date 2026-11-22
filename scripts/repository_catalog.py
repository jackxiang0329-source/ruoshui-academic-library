#!/usr/bin/env python3
"""Generate a navigation inventory; file presence does not certify book quality."""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    'books': '习题集与讲义', 'translations': '译著', 'exams': '高校试题与题解',
    'topics': '专题、图谱与竞赛',
}
NAMES = {
    'exercise-drills': '数学分析习题演练', 'lecture-notes': '数学分析习题课讲义',
    'problem-solving-guide': '数学分析解题指南', 'problem-solving-essence': '数学分析题解精粹',
    'typical-problems-methods': '数学分析中的典型问题与方法',
    'advanced-analysis-1000': '数学分析习题集：中高难度1000例',
    'calculus-reference-exercises': '高等数学补充练习',
    'undergraduate-contest': '大学生数学竞赛辅导教程',
    'graduate-entrance-problems': '考研数学分析与高等代数真题及解析',
}


def render(paths):
    tracked = set(paths)
    lines = ['# 数学分析项目目录', '',
             '[返回首页](../README.md) · [当前推进与断点](CONTINUE.md) · [维护约定](repository-organization.md)', '',
             '此表按 Git 跟踪文件生成。题量与数学审校状态请读各项目进度；PDF 存在不表示与当前源码同步。', '']
    for group, heading in GROUPS.items():
        lines += [f'## {heading}', '', '| 项目 | 入口 | 维护文件 | 迁移标记 |', '| --- | --- | --- | --- |']
        projects = sorted({p.split('/')[1] for p in tracked if p.startswith(group + '/') and p.count('/') >= 2})
        for name in projects:
            if group == 'books' and name == 'common':
                continue
            base = f'{group}/{name}'
            own = sorted(p for p in tracked if p.startswith(base + '/'))
            links = []
            if base + '/README.md' in tracked:
                links.append(f'[说明](../{base}/README.md)')
            for p in own:
                if p == base + '/main.tex' or (group == 'books' and p.endswith('/main.tex')) or (base == 'exams/graduate-entrance-problems' and p in (base + '/analysis.tex', base + '/algebra.tex')):
                    label = ('数学分析主稿' if p == base + '/analysis.tex' else '高等代数主稿' if p == base + '/algebra.tex' else '主稿' if p == base + '/main.tex' else p[len(base) + 1:-9])
                    links.append(f'[{label}](../{p})')
            for p in own:
                if p.endswith('.pdf') and p.count('/') == base.count('/') + 1:
                    links.append(f'[PDF](../{p})')
            maintain = [p for p in own if p.count('/') == base.count('/') + 1 and
                        Path(p).name in ('PROGRESS.md', 'progress.md', 'ERRATA.md', 'quality-check.md', 'QC-ACCEPTANCE.md')]
            maintenance_links = [f'[{Path(p).name}](../{p})' for p in maintain]
            if base + '/qa/README.md' in tracked:
                maintenance_links.append(f'[质检档案](../{base}/qa/)')
            state = '迁移待核' if base + '/.migration-pending' in tracked else '—'
            label = NAMES.get(name, name)
            lines.append(f'| [{label}](../{base}/) | ' + ' · '.join(links or [f'[目录](../{base}/)']) +
                         ' | ' + ' · '.join(maintenance_links) + f' | {state} |')
        lines.append('')
    lines += ['## 成品与公共素材', '',
              '- [PDF、ZIP 与成品资料](../resources/README.md)',
              '- [共用封面与排版素材](../books/common/)',
              '- [排版模板](../templates/)',
              '- [编译说明](build.md)', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--tracked-paths', type=Path, help='read a JSON path snapshot instead of git ls-files')
    args = parser.parse_args()
    if args.tracked_paths:
        paths = json.loads(args.tracked_paths.read_text(encoding='utf-8'))
    else:
        paths = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8').split('\0')
    output = render([p for p in paths if p])
    destination = ROOT / 'docs/CATALOG.md'
    if args.check:
        if not destination.exists() or destination.read_text(encoding='utf-8') != output:
            raise SystemExit('FAIL: docs/CATALOG.md is stale; run python3 scripts/repository_catalog.py')
        print('PASS: project catalog agrees with tracked paths (navigation only).')
    else:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(output, encoding='utf-8')
        print('Updated docs/CATALOG.md')


if __name__ == '__main__':
    main()
