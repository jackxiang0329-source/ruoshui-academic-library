#!/usr/bin/env node
'use strict';
/*
 * 《伽罗瓦理论导论》正式排印静态门禁。
 * 仅扫描 main.tex 实际接入的印刷模块；QA 台账和原著 PDF 不参与。
 * 不把静态检查冒充数学证明或 XeLaTeX/PDF 成品检查。
 */
const fs = require('fs');
const path = require('path');
const root = __dirname;
const main = fs.readFileSync(path.join(root, 'main.tex'), 'utf8');
const inputs = [...main.matchAll(/\\input\{([^}]+)\}/g)].map(m => m[1]);
const combinedBookEnd = fs.readFileSync(path.join(root, 'backmatter/book-endmatter-combined.tex'), 'utf8');
const errors = [], warnings = [], labels = new Map();
let indexed = 0, items = 0, reviewedFiles = 0;
if (inputs.length !== new Set(inputs).size) errors.push('main.tex has duplicated inputs');
if (!main.includes('\\makeindex') || !combinedBookEnd.includes('\\printindex')) errors.push('native index is not enabled');
if (!main.includes('\\input{publication-style.tex}')) errors.push('publication-style.tex is not connected');
const drafts = /译校(?:注|勘误|说明)|编校说明|原书人物脚注|原书前言注释|原书注释|待绘|待校对|待核对|待补[全录]|旧版中文笔记|PDF\s*文本抽取|本项目质检文件|完整版待补|本轮质检|仓库提交|OCR[\s\S]{0,12}(?:误|问题)/;
const terminologyVariants = [
  { pattern: /伽罗华/g, correction: '伽罗瓦' },
  { pattern: /不动点域/g, correction: '不动域' },
  { pattern: /主理想环/g, correction: '主理想整环' },
  { pattern: /最小多项式/g, correction: '极小多项式' }
];
function cleanComments(source) {
  return source.split('\n').map(line => {
    for (let i = 0; i < line.length; i++) {
      if (line[i] !== '%') continue;
      let bs = 0;
      for (let j = i - 1; j >= 0 && line[j] === '\\'; j--) bs++;
      if (bs % 2 === 0) return line.slice(0, i);
    }
    return line;
  }).join('\n');
}
function isEscaped(s, i) {
  let bs = 0;
  for (let j = i - 1; j >= 0 && s[j] === '\\'; j--) bs++;
  return bs % 2 === 1;
}
for (const file of ['main.tex', ...inputs]) {
  const full = path.join(root, file);
  if (!fs.existsSync(full)) { errors.push('missing input: ' + file); continue; }
  reviewedFiles++;
  const raw = fs.readFileSync(full, 'utf8');
  const s = cleanComments(raw);
  const stack = [];
  for (const m of s.matchAll(/\\(begin|end)\{([^}]+)\}/g)) {
    if (m[1] === 'begin') stack.push(m[2]);
    else if (stack.pop() !== m[2]) errors.push(file + ': environment mismatch near ' + m[0]);
  }
  if (stack.length) errors.push(file + ': open environments ' + stack.join(','));
  let braces = 0, minBrace = 0, dollars = 0;
  let mathOpen = 0, mathClose = 0, dispOpen = 0, dispClose = 0;
  for (let i = 0; i < s.length; i++) {
    if (isEscaped(s, i)) continue;
    if (s[i] === '{') braces++;
    if (s[i] === '}') braces--;
    if (s[i] === '$') dollars++;
    minBrace = Math.min(minBrace, braces);
    if (s[i] === '\\') {
      if (s[i + 1] === '(') mathOpen++;
      if (s[i + 1] === ')') mathClose++;
      if (s[i + 1] === '[') dispOpen++;
      if (s[i + 1] === ']') dispClose++;
    }
  }
  if (braces || minBrace < 0 || dollars % 2 || mathOpen !== mathClose || dispOpen !== dispClose)
    errors.push(file + ': TeX delimiters fail (braces=' + braces +
      ', dollarParity=' + (dollars % 2) + ', inline=' + mathOpen + '/' + mathClose +
      ', display=' + dispOpen + '/' + dispClose + ')');
  if (file.startsWith('chapters/') || file.startsWith('frontmatter/') ||
      file.startsWith('backmatter/')) {
    for (const m of s.matchAll(/\\begin\{sourceitem\}\{[^}]+\}\{([^}]+)\}/g)) {
      items++;
      const old = labels.get(m[1]);
      if (old) errors.push('duplicate sourceitem number ' + m[1] + ' in ' + old + ' and ' + file);
      else labels.set(m[1], file);
    }
    const match = s.match(drafts);
    if (match) errors.push(file + ': draft-stage language: ' + match[0]);
    for (const item of terminologyVariants) {
      const variant = item.pattern.exec(s);
      item.pattern.lastIndex = 0;
      if (variant) errors.push(file + ': terminology requires review: ' + variant[0] + ' -> ' + item.correction);
    }
    indexed += (s.match(/\\index\{[^}]+\}/g) || []).length;
  }
}
if (inputs.length !== 17) errors.push('expected 17 connected inputs after backmatter consolidation, found ' + inputs.length);
if (indexed < 30) errors.push('native Chinese index appears incomplete: ' + indexed + ' marks');
// Protect the precise UTF-8 bytes of three historical frontmatter files.
const crypto=require('node:crypto');
const archiveName='frontmatter/frontmatter-combined.tex';
const archive=fs.readFileSync(path.join(root,archiveName),'utf8');
let archiveCursor=0;
for(const [name,sha] of [
  ['publication.tex','9b0f8f1da49637b36648165e524ef5145aa222bc'],
  ['preface.tex','0d66040bb6113966c52b25b37f73e2e1edb90e85'],
  ['prologue.tex','8340fa085f2e673acb1390a8c9f3e64ad19c8a66']
]){
  const begin='% === BEGIN ARCHIVED SOURCE frontmatter/'+name+' SHA '+sha+' ===\n';
  const end='% === END ARCHIVED SOURCE frontmatter/'+name+' ===\n';
  const start=archive.indexOf(begin,archiveCursor), at=start+begin.length;
  const stop=archive.indexOf(end,at);
  if(start<archiveCursor||stop<at||archive.indexOf(begin,start+1)>=0||archive.indexOf(end,stop+1)>=0){
    errors.push('frontmatter archive marker invalid: '+name);
    continue;
  }
  const source=archive.slice(at,stop);
  const hash=crypto.createHash('sha1').update('blob '+Buffer.byteLength(source,'utf8')+'\0').update(source,'utf8').digest('hex');
  if(hash!==sha) errors.push('frontmatter Git SHA differs: '+name);
  if(fs.existsSync(path.join(root,'frontmatter',name))) errors.push('old frontmatter not removed: '+name);
  archiveCursor=stop+end.length;
}
const result = {
  status: errors.length ? 'fail' : 'pass',
  inputs: inputs.length, filesChecked: reviewedFiles,
  sourceitems: items, indexMarks: indexed, errors, warnings,
  note: '静态源码检查；不代替真实 XeLaTeX 编译、数学正确性或逐页视觉验收'
};
console.log(JSON.stringify(result, null, 2));
process.exitCode = errors.length ? 1 : 0;
