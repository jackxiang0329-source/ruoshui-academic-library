#!/usr/bin/env python3
"""旧命令兼容入口；合稿与只读检查均使用 assemble.py。"""
from assemble import (
    DIFFICULTY_QUOTA, QUESTION_IDS, REGISTER, REGISTER_FIELDS, ROOT, SIMILARITY,
    build_catalogue, editorial_evidence, main, normalize, rows, tsv,
)

if __name__ == "__main__":
    main()
