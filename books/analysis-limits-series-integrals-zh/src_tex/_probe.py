# -*- coding: utf-8 -*-
import io, sys, fitz
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

pdf = r'C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\数学分析中的极限级数和连分数积分\数学分析里面的极限级数和连分数积分（英文版）.pdf'
doc = fitz.open(pdf)
print('总页数:', len(doc))
for i in range(180, min(len(doc), 300)):
    text = doc[i].get_text()
    first = ' '.join(text.split())[:90]
    print(i + 1, '|', first)
