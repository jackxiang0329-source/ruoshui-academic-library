#!/usr/bin/env python3
"""检测人工登记的证明方向依赖图；不能发现未登记或外部定理内部的循环。"""
import json
from pathlib import Path
data = json.loads(Path(__file__).with_name("proof-dependencies.json").read_text(encoding="utf-8"))
graph = data["directions"]
assert set(graph) == {f"{d}{n:03d}" for d in ("F","R") for n in range(1,101)}
visiting, finished, order = set(), set(), []
def visit(node):
    assert node in graph, node
    if node in finished:
        return
    assert node not in visiting, f"发现登记环路：{node}"
    visiting.add(node)
    assert len(set(graph[node])) == len(graph[node])
    for dependency in graph[node]:
        assert dependency[0] == node[0], (node, dependency)
        visit(dependency)
    visiting.remove(node)
    finished.add(node)
    order.append(node)
for node in graph:
    visit(node)
aux = data["auxiliary_inputs"]
assert len({a["id"] for a in aux}) == len(aux)
assert all(c in graph for a in aux for c in a["consumers"])
assert len(order) == 200
print(f"登记方向节点 {len(order)}，内部方向依赖边 {sum(map(len, graph.values()))}，辅助输入 {len(aux)}；登记图无环。")
print("注意：该结果仅针对人工登记图，非形式化数学证明或全部外部依赖认证。")
