"""人工登记证明依赖的可复现结构检查；非形式化数学证明。"""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
data = json.loads((root / "proof-dependencies.json").read_text(encoding="utf-8"))
tex = (root / "main.tex").read_text(encoding="utf-8")
cats = data["categories"]
rules = data["rules"]
byid = {r["id"]: r for r in rules}
assert len(byid) == len(rules) == 127
ids = [f"{n:03d}" for n in range(1,101)]
assert sorted(sum(cats.values(), [])) == ids
layout = json.loads((root / "chapter-layout.json").read_text(encoding="utf-8"))
actual = re.findall(r"\\entry\{(\d{3})\}", tex)
assert sorted(actual) == ids
assert actual == layout["order"]
assert len(cats["equivalence"]) == 44
assert len(cats["consequence"]) == 39
assert len(cats["other"]) == 16
assert set(data["paths"]) == set(cats["equivalence"])
for rule in rules:
    assert rule["requires"]
    assert set(rule["requires"]) <= set(ids)
    assert rule["concludes"] in ids
    assert set(rule["external"]) <= data["external"].keys()
    if set(rule["external"]) & {"GRANVILLE", "GNT1", "GNT2"}:
        assert rule["kind"] == "consequence" and "001" in rule["requires"]


# 对正文逻辑分类逐项核验，而不是仅核对分类总数。
source_classes = re.findall(r"(?m)^\\entry\{(\d{3})\}\{[^\n]*\}\n\\topicclass\{([^}]+)\}", tex)
assert len(source_classes) == len(dict(source_classes)) == 100
category_of = {item: k for k, items in cats.items() for item in items}
class_names = {"baseline": "基准猜想", "equivalence": "等价判据", "consequence": "条件推论"}
for item, raw_class in source_classes:
    name = raw_class.split(" · ", 1)[0]
    category = category_of[item]
    if category == "other":
        assert name not in class_names.values(), (item, name)
    else:
        assert name == class_names[category], (item, name, category)

# 限制方向规则的输入/输出类型，禁止把条件推论或其他专题混入双向见证。
pure = set(cats["baseline"] + cats["equivalence"])
equiv = set(cats["equivalence"])
conseq = set(cats["consequence"])
restricted = {"GRANVILLE", "GNT1", "GNT2", "VF2020", "VF2002"}
witness_rules = {rid for paths in data["paths"].values()
                 for direction in ("forward", "backward") for rid in paths[direction]}
for rule in rules:
    kind = rule["kind"]
    req = set(rule["requires"])
    ext = set(rule["external"])
    assert len(req) == len(rule["requires"]) and len(ext) == len(rule["external"])
    assert rule["concludes"] not in req, rule["id"]
    assert kind in {"forward", "backward", "consequence"}, rule["id"]
    if kind == "forward":
        assert req <= pure and rule["concludes"] in equiv, rule["id"]
    elif kind == "backward":
        assert req <= equiv and rule["concludes"] in pure, rule["id"]
    else:
        assert req <= pure | conseq and rule["concludes"] in conseq, rule["id"]
    if kind != "consequence":
        assert rule["id"] in witness_rules and not ext & restricted, rule["id"]
    # 受限数域与有效ABC具有额外输入，目前规则模型未登记该输入。
    assert not ext & {"VF2020", "VF2002"}, rule["id"]

assert sum(r["kind"] == "forward" for r in rules) == 44
assert sum(r["kind"] == "backward" for r in rules) == 44
conditional_targets = [r["concludes"] for r in rules if r["kind"] == "consequence"]
assert len(conditional_targets) == 39 and set(conditional_targets) == conseq

def closure(seed, allowed):
    reached = set(seed)
    while True:
        nxt = reached | {r["concludes"] for r in allowed
                         if set(r["requires"]) <= reached}
        if nxt == reached:
            return reached
        reached = nxt

assert closure([], rules) == set()
forward = [r for r in rules if r["kind"] == "forward"]
backward = [r for r in rules if r["kind"] == "backward"]
conditional = [r for r in rules if r["kind"] == "consequence"]
assert closure(["001"], forward) == set(cats["baseline"] + cats["equivalence"])
assert set(cats["consequence"]) <= closure(["001"], forward + conditional)
tested = 0
for item in cats["equivalence"]:
    assert "001" in closure([item], backward)
    for direction, seed, goal in (("forward","001",item),("backward",item,"001")):
        known = {seed}
        for rid in data["paths"][item][direction]:
            rule = byid[rid]
            assert rule["kind"] == direction
            assert set(rule["requires"]) <= known
            assert rule["concludes"] not in known
            known.add(rule["concludes"])
        assert goal in known
        tested += 1
print(f"依赖结构检查：{tested}条独立方向路径；39项条件推论可达；空前提不导出猜想。")
print("警告：此脚本只检查人工登记的逻辑图，不验证数学定理、隐含假设或外部原件。")
