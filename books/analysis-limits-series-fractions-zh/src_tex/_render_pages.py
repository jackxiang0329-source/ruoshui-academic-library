# -*- coding: utf-8 -*-
import fitz, sys, os

pdf_path = r'C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\数学分析中的极限级数和连分数积分\数学分析里面的极限级数和连分数积分（英文版）.pdf'
out_dir = os.path.dirname(os.path.abspath(__file__))
doc = fitz.open(pdf_path)
for pno in sys.argv[1:]:
    pno = int(pno) - 1
    page = doc[pno]
    pix = page.get_pixmap(dpi=150)
    out = os.path.join(out_dir, f'_page{pno+1}.png')
    pix.save(out)
    print('saved', out)
