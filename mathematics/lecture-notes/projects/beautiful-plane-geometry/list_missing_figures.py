"""按正文顺序列出缺图定理；先校验正文、目录及图源一致性。"""
from pathlib import Path
import json,subprocess,sys
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(root/"audit.py")],check=True)
catalog=json.loads((root/"catalog.json").read_text(encoding="utf-8"))
missing=sorted((x for x in catalog if not x["figure"]),key=lambda x:x["order"])
for x in missing:
    print(f'{x["id"]}  第{x["chapter"]}章  {x["name"]}  figures/{x["slug"]}.tex')
