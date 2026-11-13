#!/usr/bin/env python3
"""Check the inventory and independently recompute finite examples."""
from collections import Counter, deque
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
main = (root / "main.tex").read_text()
names = re.findall(r"(?m)^\\AtlasFigure\{([^{}]+)\}", main)
assert [int(name[:3]) for name in names] == list(range(1, 101))
assert sorted(p.stem for p in (root / "figures").glob("*.tex")) == names
assert len(re.findall(r"(?m)^\| \d{3} \|", (root / "quality-check.md").read_text())) == 100
sources = {}
for number, name in enumerate(names, 1):
    source = (root / "figures" / (name + ".tex")).read_text()
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1
    assert r"\includegraphics" not in source and main.count("{" + name + "}") == 2
    sources[number] = source

def cells(number, stride, headers=True):
    values = re.findall(r"\\node at \([-\d.,]+\) \{(.*?)\};", sources[number])
    assert len(values) % stride == 0
    rows = [values[i:i + stride] for i in range(0, len(values), stride)]
    return [[v[2:-2] if v.startswith(r"\(") else v for v in row] for row in rows[int(headers):]]

bits = list(product((0, 1), repeat=2))
def check_rows(number, expected, stride):
    assert cells(number, stride) == [list(map(str, row)) for row in expected], number

check_rows(1, [(p,q,p*q,max(p,q),abs(p-q)) for p,q in bits], 5)
check_rows(2, [(p,q,int(not p or q),int((p,q)!=(1,0))) for p,q in bits], 4)
check_rows(3, [(p,q,int(p<=q),int(q<=p),int(q>=p)) for p,q in bits], 5)
check_rows(4, [(p,q,1-p*q,max(1-p,1-q)) for p,q in bits], 4)
check_rows(5, [(p,1-p,1,0) for p in (0,1)], 4)
check_rows(9, [(p,q,int(p<=q),p*q) for p,q in bits], 4)
check_rows(10, [(p,q,int(p<=q),q) for p,q in bits], 4)
for number, predicate in ((11,lambda x,y:x<=y),(12,lambda x,y:x+y==4),(13,lambda x,y:x==y)):
    check_rows(number,[(x,*[int(predicate(x,y)) for y in (1,2,3)]) for x in (1,2,3)],4)
for number, membership in {16:{(1,1)},17:{(1,0),(0,1),(1,1)},18:{(1,0)},19:{(1,0),(0,1)}}.items():
    scopes=re.findall(r"\\begin\{scope\}(.*?)\\end\{scope\}",sources[number],re.S)
    found={tuple(int("rectangle" not in line) for line in scope.splitlines() if r"\clip" in line) for scope in scopes}
    assert found==membership
check_rows(20, [(x,*[f"({x},{y})" for y in (1,2,3)]) for x in "ab"], 4)

def distances(vertices, edges, start):
    neighbors = {v: [] for v in vertices}
    for u,v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    reached = {start: 0}
    frontier = deque([start])
    while frontier:
        u = frontier.popleft()
        for v in neighbors[u]:
            if v not in reached:
                reached[v] = reached[u] + 1
                frontier.append(v)
    return reached

def edges_in(number, nodes):
    ids = {f"v{i}": u for i,u in enumerate(nodes)}
    pairs = re.findall(r"\((v\d+)\)\s+(?:to|edge)\[[^\]]*\].*?\((v\d+)\);", sources[number])
    return [(ids[u],ids[v]) for u,v in pairs]

r = {("a","b"),("b","c")}
check_rows(21, [(x,*[int((x,y) in r) for y in "abc"]) for x in "abc"], 4)
assert set(edges_in(22,"abc")) == {(v,u) for u,v in r}
assert set(edges_in(23,"abc")) - r == {(u,y) for u,v in r for x,y in r if x == v}
chain = "abcd"
check_rows(24, [(x,*[int(x<y) for y in chain]) for x in chain], 5)
r25=set(edges_in(25,"ab"))
assert ("b","b") not in r25 and all((v,u) in r25 for u,v in r25)
assert {("b","a"),("a","b")} <= r25
divs=("1","2","3","4","6","12")
divides=lambda a,b:int(b)%int(a)==0
covers={(a,b) for a in divs for b in divs if a!=b and divides(a,b)
        and not any(c not in (a,b) and divides(a,c) and divides(c,b) for c in divs)}
assert set(edges_in(27,divs)) == covers
for order in (divs,("1","2","4","3","6","12")):
    assert all(order.index(a)<order.index(b) for a,b in covers)
for number, nodes, image_sizes in ((31,"123abcd",[0,1,1,1]),(32,"123ab",[1,2]),(33,"123abc",[1,1,1]),(34,"1234ABC",[1,1,2])):
    mapped=edges_in(number,nodes)
    assert len(set(u for u,_ in mapped))==len(mapped)
    assert sorted(Counter(v for _,v in mapped).get(v,0) for v in nodes if v.isalpha()) == image_sizes
assert set(tuple(r[:3]) for r in cells(35,4)) == set(product("01",repeat=3))
assert len(set(permutations("ABC")))==6
assert len(edges_in(37,"abcd"))==comb(4,2)==6
assert comb(5,2)==comb(4,1)+comb(4,2)
assert [comb(6,k) for k in range(7)]==[1,6,15,20,15,6,1]
check_rows(42,[(j,j,-comb(j,2),comb(j,3),1) for j in (1,2,3)],5)
assert ["".join(p) for p in permutations("123") if all(a!=b for a,b in zip(p,"123"))] == ["231","312"]
assert sum(a+b+c==5 for a,b,c in product(range(6),repeat=3))==21
assert len(set(permutations("AABBC")))==30
assert [sum(a+b==k for a,b in product(range(3),range(4))) for k in range(6)] == [1,2,3,3,2,1]
legal=[path for path in set(permutations("NNNEEE")) if all(path[:k].count("N")>=path[:k].count("E") for k in range(7))]
assert len(legal)==5

g = edges_in(51,"abcd")
assert Counter(v for edge in g for v in edge) == Counter(dict(zip("abcd",(3,2,3,2))))
check_rows(53, [(u,*[int((u,v) in g or (v,u) in g) for v in "abcd"]) for u in "abcd"],5)
p=edges_in(56,"abcde")
assert distances("abcde",p,"a")=={"a":0,"b":1,"d":1,"c":2,"e":3}
assert len(distances("abcde",[edge for edge in p if "e" not in edge],"a"))==4
assert len(distances("abde",[edge for edge in p if "c" not in edge],"a"))==3
weights={("a","b"):2,("b","c"):2,("c","d"):1,("a","d"):9,("b","d"):6}
def route_weights(vertex):
    if vertex=="d":
        return [0]
    return [w+d for (a,b),w in weights.items() if a==vertex for d in route_weights(b)]
assert sorted(route_weights("a"))==[5,8,9]
t=edges_in(61,"rabcdef")
assert len(t)==6 and len(distances("rabcdef",t,"r"))==7
children={u:[v for a,v in t if a==u] for u in "rabcdef"}
def traverse(u):
    if not children[u]:
        return (u,u,u)
    left,right=map(traverse,children[u])
    return u+left[0]+right[0],left[1]+u+right[1],left[2]+right[2]+u
assert traverse("r")==("racdbef","cadrebf","cdaefbr")
tree=edges_in(65,"12345")
encoding=[]
while len(tree)>1:
    counts=Counter(v for edge in tree for v in edge)
    leaf=min(v for v,count in counts.items() if count==1)
    edge=next(edge for edge in tree if leaf in edge)
    encoding.append(next(v for v in edge if v!=leaf))
    tree.remove(edge)
assert encoding==["2","2","4"]
weighted=[("a","b",1),("a","d",2),("b","d",3),("b","c",4),("c","d",5)]
trees=[(sum(w for _,_,w in sub),{(a,b) for a,b,_ in sub}) for sub in combinations(weighted,3)
       if len(distances("abcd",[(a,b) for a,b,_ in sub],"a"))==4]
assert min(w for w,_ in trees)==7 and all(("b","c") in sub for w,sub in trees if w==7)
assert 2*3+3*3+7*2+9==38
for number, walk in ((71,"abcadea"),(72,"dabcae")):
    assert Counter(frozenset(e) for e in edges_in(number,"abcde"))==Counter(frozenset(e) for e in zip(walk,walk[1:]))
g79=edges_in(79,"abcxyz")
assert {v for u,v in g79 if u in "ab"}=={"x"}
assert {(u,v) for u,v in edges_in(80,"abxy")} ^ {("b","x")} == {("a","x"),("b","y")}
check_rows(83,[(a,0,1,1,0) for a in (0,1)],5)
check_rows(84,[(a,1,0,0,1) for a in (0,1)],5)
assert len(edges_in(85,("0","1","2","4","3","5","6","7")))==12
gray=(0,1,3,2,6,7,5,4)
assert all((x^y).bit_count()==1 for x,y in zip(gray,gray[1:]+gray[:1]))
assert ("10110","11100",f"{int('10110',2)^int('11100',2):05b}")==("10110","11100","01010")
assert all(sum((x^c).bit_count()<=1 for c in (0,7))==1 for x in range(8))

def transition_table(number, names):
    nodes={f"s{i}":u for i,u in enumerate(names)}
    items=re.findall(r"\((s\d+)\)\s+(?:to|edge)\[[^\]]*\] node\[[^\]]*\] \{\\\(([01])\\\)\} \((s\d+)\);",sources[number])
    return {(nodes[u],symbol):nodes[v] for u,symbol,v in items}

def run(machine, start, word):
    state=start
    for symbol in word:
        state=machine[state,symbol]
    return state

parity=transition_table(91,"eo")
suffix=transition_table(93,"abc")
merge=transition_table(94,"spq")
for n in range(8):
    for seq in product("01",repeat=n):
        word="".join(seq)
        assert (run(parity,"e",word)=="e")== (word.count("1")%2==0)
        assert (run(suffix,"a",word)=="c")==word.endswith("10")
        assert (run(merge,"s",word) in {"p","q"})==(word.count("1")%2==1)
        assert (run(merge,"p",word) in {"p","q"})==(run(merge,"q",word) in {"p","q"})

print("PASS: 100 numbered TikZ figures, complete review ledger, and discrete examples.")
