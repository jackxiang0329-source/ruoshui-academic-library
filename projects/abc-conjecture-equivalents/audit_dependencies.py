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
