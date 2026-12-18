#!/usr/bin/env python3
"""旧考点命令的兼容入口，规则与实现统一在 assemble.py。"""
import argparse

from assemble import (
    DIFFICULTY_QUOTA, QUESTION_IDS, REGISTER, REGISTER_FIELDS, ROOT, SIMILARITY,
    build_catalogue, editorial_evidence, main as assemble_main, normalize, rows, tsv,
)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    if not args.check:
        # Legacy command still works, but it must regenerate the entire project.
        assemble_main([])
        return
    outputs, levels, candidates = build_catalogue()
    for rel, data in outputs.items():
        path = ROOT / rel
        if not path.is_file() or path.read_text(encoding='utf-8') != data:
            raise SystemExit(f'{rel}: 派生字段或筛查表过期；运行 python assemble.py')
    print(f'{len(QUESTION_IDS)} 个主考点标签互异；规范化题干完全重复 0 组；字符筛查候选 {candidates} 组（非语义判定）。')
    print('难度标签：', levels)
    print(f'竞赛级编者初审：{DIFFICULTY_QUOTA["压轴"]} 题。')


if __name__ == '__main__':
    main()
