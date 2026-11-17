"""Check numbered coverage and the chapter-three scan crosswalk (not proof correctness)."""
from pathlib import Path
import csv
import re

root = Path(__file__).resolve().parent
numbers = []
for chapter in range(1, 11):
    text = (root / f'ch{chapter:02}.tex').read_text()
    ids = re.findall(r'\\begin\{essence(?:scan)?problem\}\{(\d+)\}', text)
    numbers.extend(map(int, ids))
assert numbers == list(range(1, 1056)), 'Numbered body coverage/order changed'

text = (root / 'ch03.tex').read_text()
locators = [(int(n), int(p), int(q)) for n, p, q in re.findall(
    r'\\begin\{essencescanproblem\}\{(\d+)\}\{(\d+)\}\{(\d+)\}', text)]
assert [n for n, _, _ in locators] == list(range(211, 300))
assert all(q == p + 7 for _, p, q in locators)
assert all(locators[i][1] <= locators[i+1][1] for i in range(88))
with (root / 'scan-audit-ch03.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
assert [(int(r['题号']), int(r['原书题头页']), int(r['整本PDF题头页'])) for r in rows] == locators

stack = []
for m in re.finditer(r'\\(begin|end)\{([^}]+)\}', text):
    kind, env = m.groups()
    if kind == 'begin':
        stack.append(env)
    else:
        assert stack and stack.pop() == env, f'Environment mismatch at {m.start()}'
assert not stack
assert text.count('\\begin{lecturesolution}') == 89
assert '\ufffd' not in text
assert not re.search(r'\\begin\{essenceproblem\}', text)
print('PASS: body 1–1055; chapter 3 has 89 ordered scan locators and solutions; CSV crosswalk and environments match.')
