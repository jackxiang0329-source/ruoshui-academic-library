from pathlib import Path
import json,zipfile,hashlib,fitz,re,shutil,os
O=Path('/mnt/data/riemann/Editorial_QC17_Publication_Layout')
book=O/'Alpoge_Claude_中文译注_QC17_统一排版阅读版_178页.pdf'
report=O/'Alpoge_Claude_QC17_编校终检与数学公式保留审计.pdf'
assert book.exists() and report.exists()
d=fitz.open(book); assert len(d)==178 and len(d.get_toc())==75
q=fitz.open();q.insert_pdf(d,from_page=0,to_page=0)
cover=O/'Alpoge_Claude_QC17_TikZ封面.pdf';q.save(cover);q.close()
assert len(fitz.open(report))==4
xlsx=Path('/mnt/data/Alpoge_Claude_QC17_累计逐页与出版编校验收台账.xlsx')
assert xlsx.exists()
shutil.copyfile(xlsx,O/xlsx.name)
# frontmatter cross check expected global page labels in TOC
text='\n'.join(d[i].get_text() for i in range(2,5))
assert '第一辑' in text and '第二辑' in text and '8' in text and '29' in text
for i in [0,2,64,97,136,154]:assert len(d[i].get_text())>100
# Confirm mathematical detail not overclaimed or elided
big=''.join(p.get_text() for p in d)
for term in ['工作稿','草稿','本轮','本辑','本稿','待补','QC7','QC11']: assert term not in big,term
for p in (O/'logs').glob('P*.log'):assert not ('Overfull \\hbox' in p.read_text(errors='replace') or 'Missing character' in p.read_text(errors='replace')),p.name
# No accidental staging artifacts in zip.
files=[book,report,cover,O/'Frontmatter_Designed.tex',O/'Alpoge_Claude_QC17_编校终检与数学公式保留审计.tex',xlsx,O/'QC17_正文用语与版式修改闭环.csv',O/'QC17_数学公式专项复核表.csv',O/'QC17_显式公式逐辑保留检查.csv',O/'QC17_终检验收清单.csv',O/'QC17_验证统计.json',O/'book_structure.json',O/'build_editorial.py',O/'make_front_and_merge.py',O/'make_report.py',O/'make_audit_tables.py',Path('/mnt/data/质检要求(8).txt'),Path('/mnt/data/Alpöge–Claude 黎曼猜想证明：黎曼 ζ 函数情形的数学解读.pdf')]
for x in sorted((O/'components').glob('Part_*_Editorial.tex')):files.append(x)
# historical archive is versioned and untouched
historical=Path('/mnt/data/riemann/QC16_Loss_Branch_Audit/Alpoge_Claude_Chinese_QC16_Combined_315p.pdf')
assert historical.exists();files.append(historical)
readme=O/'QC17_编校交付说明.txt'
readme.write_text('''QC17 数学译注 · 编校阅读版（2026-11-22）\n\n主要成果：178页排版阅读版、LaTeX/TikZ矢量封面、7页前置内容、75个书签、25项术语表。\n正文十辑重新编译；380个编号tag一致、368个equation数学源块未改；49个提示框统一视觉样式。\n131条编辑闭环及12项历史高风险公式定点保留检查；Excel保留原有56张并新增4张。\n\n排版阅读版不等同164页英文原稿的逐字全译，也不能替代对深层数学与Lean完整依赖链的独立证明认证。\n历史QC16的315页审计合订本仅作为备查附录保存，未声称其每页均重排。\n''',encoding='utf-8')
files.append(readme)
archive=O/'Alpoge_Claude_QC17_出版式编校_完整工程包.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
 for f in files:
  if f==historical:arc='archive/QC16_历史质检合订_315页.pdf'
  elif f==xlsx:arc='tables/'+f.name
  elif f.parent==O/'components':arc='tex/parts/'+f.name
  elif f.name.endswith('.pdf'):arc='pdf/'+f.name
  elif f.suffix=='.tex':arc='tex/'+f.name
  elif f.suffix=='.csv':arc='tables/'+f.name
  elif f.suffix=='.py':arc='build_scripts/'+f.name
  else:arc='materials/'+f.name
  z.write(f,arcname=arc)
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 num=len(z.infolist());sz=sum(x.file_size for x in z.infolist())
print(json.dumps({'reader_pages':len(d),'report_pages':4,'archive_items':num,'archive_mb':round(archive.stat().st_size/1024/1024,2),'sheets':60,'files':[(str(x.name),x.stat().st_size) for x in [book,report,cover,xlsx,archive]]},ensure_ascii=False,indent=2))
