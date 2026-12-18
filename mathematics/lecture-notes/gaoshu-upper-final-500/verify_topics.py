#!/usr/bin/env python3
"""每题主考点登记及近似题候选筛查；不把文字不同等同于数学语义不同。"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
import argparse, re, unicodedata, csv, io
from assemble import DIFFICULTY_QUOTA, EXPECTED_IDS, QUESTION_IDS, SPECS, answer_tags
ROOT = Path(__file__).resolve().parent
REGISTER_FIELDS = ("题号", "知识模块", "难度标签", "主考点", "竞赛级复评状态", "初审依据")
REGISTER = Path("topic-register.tsv")
SIMILARITY = Path("generated/topic-similarity.tsv")


def editorial_evidence(path):
    """只从登记表读取人工维护的初审依据；题目标签和状态从源码及依据重算。"""
    wanted = QUESTION_IDS
    seen, evidence = set(), {}
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if tuple(reader.fieldnames or ()) != REGISTER_FIELDS:
            raise ValueError("考点登记列名不正确")
        for row in reader:
            question = row["题号"]
            if question not in wanted or question in seen or set(row) != set(REGISTER_FIELDS) or None in row.values():
                raise ValueError(f"考点登记的行格式或题号异常：{question}")
            seen.add(question)
            note = row["初审依据"]
            if note:
                if note != note.strip() or any(c in note for c in "\t\r\n"):
                    raise ValueError(f"初审依据必须是无首尾空白的单行：{question}")
                evidence[question] = note
    if seen != wanted:
        raise ValueError("考点登记须包含全部 500 个题号")
    quota = DIFFICULTY_QUOTA["压轴"]
    if len(evidence) != quota:
        raise ValueError(f"初审依据须恰有 {quota} 条，当前 {len(evidence)} 条")
    return evidence


def normalize(s):
    s=unicodedata.normalize('NFKC',s)
    s=re.sub(r'\\(?:displaystyle|textstyle|left|right|quad|blank|mathrm|lvert|rvert|hfill)\b','',s)
    s=re.sub(r'[{}$。．，、？?=（），：:\s]','',s)
    return re.sub(r'求证|证明|计算|求|等于|的值为|的值是|下列|正确的是|若|设|函数','',s)

def rows(evidence):
    records=[]
    for filename,prefix,quotas,qpat,apat in SPECS:
        s=(ROOT/filename).read_text(encoding='utf-8')
        starts=list(re.finditer(r'(?m)^\\chapter\{[^{}\n]+\}',s)); assert len(starts)==2
        q=s[starts[0].start():starts[1].start()]; a=s[starts[1].start():s.index(r'\end{document}')]
        if prefix=='TK':
            questions=dict(re.findall(r'(?m)^\\qitem\{(\d{3})\}\{(.*)\}$',q))
        elif prefix=='XZ':
            questions=dict(re.findall(r'\\subsection\*\{XZ(\d{3})\}\n([^\n]+)',q))
        else:
            questions=dict(re.findall(r'\\textbf\{'+prefix+r'(\d{3})\}\\quad ([\s\S]*?)\\par\\medskip',q))
        assert len(questions)==len(EXPECTED_IDS),(filename,len(questions))
        sections=re.split(r'(?m)^\\section\{([^{}\n]+)\}',a)
        for ch,body in zip(sections[1::2],sections[2::2]):
            for n,level,tag in answer_tags(body,prefix):
                id=prefix+n
                if (id in evidence) != (level == '压轴'):
                    raise ValueError(f'{id}: 仅压轴题需要且必须有初审依据')
                records.append((id,ch,level,tag,'竞赛级编者初审' if id in evidence else '非竞赛压轴',evidence.get(id,''),questions[n]))
    assert len(records)==len(QUESTION_IDS) and {r[0] for r in records}==QUESTION_IDS
    assert len({r[3] for r in records})==len(QUESTION_IDS),'主考点标签有重复'
    assert set(evidence)<= {r[0] for r in records}
    return records

def tsv(items):
    out=io.StringIO(); writer=csv.writer(out,delimiter='\t',lineterminator='\n');writer.writerow(REGISTER_FIELDS);writer.writerows(r[:6] for r in items);return out.getvalue()

def build_catalogue():
    evidence = editorial_evidence(ROOT / REGISTER)
    items = rows(evidence)
    normalized=defaultdict(list)
    for r in items: normalized[normalize(r[6])].append(r[0])
    repeats=[v for v in normalized.values() if len(v)>1]
    assert not repeats, f'规范化题干重复：{repeats}'
    trigrams=[]
    for r in items:
        s=normalize(r[6]);trigrams.append((r[0],{s[i:i+3] for i in range(len(s)-2)}))
    candidates=[]
    for (i,a),(j,b) in combinations(trigrams,2):
        score=len(a&b)/max(1,len(a|b))
        if score>=0.55:candidates.append((score,i,j))
    candidates.sort(key=lambda r:(-r[0],r[1],r[2]))
    lines = ['题号1\t题号2\t字符三元组相似度（非语义判定）']
    lines.extend(f'{i}\t{j}\t{score:.3f}' for score, i, j in candidates)
    return {REGISTER: tsv(items), SIMILARITY: '\n'.join(lines) + '\n'}, dict(Counter(r[2] for r in items)), len(candidates)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    if not args.check:
        # Legacy command still works, but it must regenerate the entire project.
        from assemble import main as assemble_main
        assemble_main([])
        return
    outputs, levels, candidates = build_catalogue()
    for rel, data in outputs.items():
        path = ROOT / rel
        if not path.is_file() or path.read_text(encoding='utf-8') != data:
            raise SystemExit(f'{rel}: 派生字段或筛查表过期；运行 python assemble.py')
    print(f'{len(QUESTION_IDS)} 个主考点标签互异；规范化题干完全重复 0 组；字符筛查候选 {candidates} 组（非语义判定）。')
    print('难度标签：', levels)
    print(f'竞赛级编者初审：{DIFFICULTY_QUOTA["压轴"]} 题。')


if __name__ == '__main__':
    main()
