from pathlib import Path
import re,json
root=Path(__file__).resolve().parent
s=(root/"main.tex").read_text(encoding="utf-8")
c=json.loads((root/"catalog.json").read_text(encoding="utf-8"))
entries=list(re.finditer(r"\\GeoEntry\{(\d{3})\}\{([^}]+)\}",s))
assert [(m[1],m[2]) for m in entries]==[(x["id"],x["name"]) for x in c]
assert [x["id"] for x in c]==[f"{i:03d}" for i in range(1,len(c)+1)]
assert len({x["slug"] for x in c})==len(c)
assert len({x["name"] for x in c})==len(c)
for i,m in enumerate(entries):
    tail=entries[i+1].start() if i+1<len(entries) else s.index(r"\backmatter")
    block=s[m.end():tail]
    assert block.count(r"\begin{proof}")==block.count(r"\end{proof}")==1,m[1]
    assert r"\textbf{定理。}" in block and r"\textbf{文献与说明：}" in block,m[1]
    chapter=s[:m.start()].count(r"\chapter{")
    assert chapter==c[i]["chapter"],m[1]
figs=re.findall(r"\\GeoFigure\{([^}]+)\}",s)
assert set(figs)=={x["slug"] for x in c if x["figure"]}
assert len(figs)==len(set(figs))
assert set(figs)=={p.stem for p in (root/"figures").glob("*.tex")}
for name in figs:
    f=(root/"figures"/(name+".tex")).read_text(encoding="utf-8")
    assert f.count(r"\begin{tikzpicture}")==f.count(r"\end{tikzpicture}")==1,name
stack=[]
for op,env in re.findall(r"\\(begin|end)\{([^}]+)\}",s):
    if op=="begin": stack.append(env)
    else: assert stack and stack.pop()==env
assert not stack
print(f"结构检查通过：{len(c)}条、{len(figs)}幅图；逐条标题、章节、证明、出处、图形登记匹配。")
print("结构检查不代替数学审校、实际编译或视觉验收。")
