# -*- coding: utf-8 -*-
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

with io.open(r'C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\数学分析中的极限级数和连分数积分\build1.log', encoding='utf-8', errors='replace') as f:
    log = f.read()

lines = log.split('\n')
errs = 0
for i, line in enumerate(lines):
    if line.startswith('!'):
        errs += 1
        print(f'L{i+1}: {line}')
print('错误总数:', errs)
print('Output:', [l.strip() for l in lines if 'Output written' in l])
print('缺字:', [l for l in lines if 'Missing character' in l])
