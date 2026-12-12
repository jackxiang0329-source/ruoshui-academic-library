from pathlib import Path
import re,json,sys
root=Path(__file__).resolve().parent
s=(root/"main.tex").read_text(encoding="utf-8")
c=json.loads((root/"catalog.json").read_text(encoding="utf-8"))
chapters=json.loads((root/"chapter-index.json").read_text(encoding="utf-8"))
dependencies=json.loads((root/"dependency-index.json").read_text(encoding="utf-8"))
entries=list(re.finditer(r"\\GeoEntry\{(\d{3})\}\{([^}]+)\}",s))
assert len(c)==len(entries)==300
assert [x["id"] for x in c]==[f"{i:03d}" for i in range(1,301)]
assert len({x["slug"] for x in c})==len(c)
assert len({x["name"] for x in c})==len(c)
by_id={x["id"]:x for x in c}
assert [(m[1],m[2]) for m in entries]==[(x["id"],x["name"]) for x in sorted(c,key=lambda x:x["order"])]
assert [m[1] for m in entries]==[k for ch in chapters for k in ch["ids"]]
assert re.findall(r"\\chapter\{([^}]+)\}",s)==[ch["title"] for ch in chapters]
assert len(chapters)==15
for i,m in enumerate(entries):
    tail=entries[i+1].start() if i+1<len(entries) else s.index(r"\backmatter")
    block=s[m.end():tail]
    assert block.count(r"\begin{proof}")==block.count(r"\end{proof}")==1,m[1]
    assert r"\textbf{定理。}" in block,m[1]
    chapter=s[:m.start()].count(r"\chapter{")
    entry=by_id[m[1]]
    assert chapter==entry["chapter"] and i+1==entry["order"],m[1]
    own_figs=re.findall(r"\\GeoFigure\{([^}]+)\}",block)
    assert own_figs==([entry["slug"]] if entry["figure"] else []),("定理与配图归属不一致",m[1],own_figs)
    assert not re.search(r"第\s*\d{1,3}\s*条",block),("正文数字条目引用必须使用GeoRef",m[1])
    refs=sorted(set(re.findall(r"\\GeoRef\{(\d{3})\}",block)))
    assert refs==dependencies[m[1]]==entry["explicit_references"],m[1]
    assert all(k in by_id and k!=m[1] for k in refs),m[1]
active=set()
done=set()
def visit(k):
    assert k not in active,("显式引用循环",k)
    if k in done: return
    active.add(k)
    for j in dependencies[k]: visit(j)
    active.remove(k)
    done.add(k)
for k in by_id: visit(k)
assert re.findall(r"\\GeoIndexItem\{(\d{3})\}\{([^}]+)\}",s)==[(x["id"],x["name"]) for x in c]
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
print(f"结构检查通过：{len(c)}条、{len(chapters)}章、{len(figs)}幅图、{sum(map(len,dependencies.values()))}条不同显式引用。")
print("显式引用无循环；此检查不证明不存在隐含数学依赖，更不代替数学审校、实际编译或视觉验收。")

missing=[x for x in c if not x["figure"]]
print(f"出版配图覆盖：{len(c)-len(missing)}/{len(c)}，缺图{len(missing)}条。")
if "--require-all-figures" in sys.argv:
    assert not missing,("出版配图门槛未达到",[(x["id"],x["name"]) for x in missing])
