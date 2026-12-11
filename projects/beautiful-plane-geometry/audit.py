from pathlib import Path
import re,json
root=Path(__file__).resolve().parent
s=(root/"main.tex").read_text(encoding="utf-8")
c=json.loads((root/"catalog.json").read_text(encoding="utf-8"))
ids=re.findall(r"\\GeoEntry\{(\d{3})\}",s)
assert ids==[x["id"] for x in c]==[f"{i:03d}" for i in range(1,len(c)+1)]
assert len({x["slug"] for x in c})==len(c)
assert s.count(r"\begin{proof}")==s.count(r"\end{proof}")==len(c)
figs=re.findall(r"\\GeoFigure\{([^}]+)\}",s)
assert set(figs)=={x["slug"] for x in c if x["figure"]}
assert len(figs)==len(set(figs))
assert all((root/"figures"/(f+".tex")).is_file() for f in figs)
stack=[]
for op,env in re.findall(r"\\(begin|end)\{([^}]+)\}",s):
    if op=="begin": stack.append(env)
    else: assert stack and stack.pop()==env
assert not stack
print(f"结构检查：{len(c)}条、{len(figs)}幅图，编号及环境配对正常；不代替数学审校和编译。")
