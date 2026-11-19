#!/usr/bin/env node
'use strict';
// Publication-facing audit: no dependencies, no mutation.
// Usage: node qa_publication_gate13.js [--strict]
// Without --strict it reports findings; --strict fails if any issue remains.
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname, '../..');
const forbidden={
  '内部阶段或文件名': /(?:本轮(?:质检|审校|直接|补证)|上一阶段|前一阶段|第[一二三四五六七八九十\d]+(?:阶段|轮质检)|POST8-M-|M-\d\d\b|post8_gate\d+)/g,
  '稿件流程用语': /(?:初译稿?|草稿|译稿中|原译稿|上一版译稿|本次提交|本模块补齐|本模块|补证模块|补证稿|已推送|待核验|待补证|后置补证|原稿(?:仅|只|写|漏|误)|本书此前|上一轮|审校阶段|质检脚本|参见(?:[A-Za-z_]+post8)|GitHub(?:仓库|提交)|独立修订|比原文强|内部可追溯|补齐依据|补齐三角多项式|独立核查|同一阶段已证|原正文|原图\s*\d+\.\d+)/g,
  '译校或内部改稿标记': /(?:译校|修正证明|原书|原稿|审校稿|待正式排版|待排入正文|编者工作记录|制作用语残留)/g,
  '明显不统一术语': /(?:傅立叶|勒伯格|勒贝克测度|费杰核|里曼积分|本质奇点|傅里叶反转换|普朗谢雷尔|傅比尼)/g
};
const sources=[];
function walk(dir){
 for(const f of fs.readdirSync(dir,{withFileTypes:true})){
  if(f.isDirectory()){if(!['.git','build','node_modules','dist'].includes(f.name))walk(path.join(dir,f.name))}
  else if(f.isFile()&&f.name.endsWith('.tex'))sources.push(path.join(dir,f.name));
 }
}
function removeComments(s){
 return s.split('\n').map(line=>{
  let out='',backslashes=0;
  for(const c of line){if(c==='%'&&backslashes%2===0)break;out+=c;backslashes=c==='\\'?backslashes+1:0}
  return out;
 }).join('\n');
}
function eraseCommandArgument(s,macro){
 const opener='\\'+macro;
 let out='',i=0;
 while(i<s.length){
  const j=s.indexOf(opener,i);
  if(j<0){out+=s.slice(i);break}
  if(/[A-Za-z]/.test(s[j+opener.length]||'')){out+=s.slice(i,j+opener.length);i=j+opener.length;continue}
  out+=s.slice(i,j);let k=j+opener.length;
  while(/\s/.test(s[k]||'')&&k<s.length)k++;
  if(s[k]!=='{'){out+=opener;i=j+opener.length;continue}
  let depth=0;for(;k<s.length;k++){
   if(s[k]==='{'&&s[k-1]!=='\\')depth++;
   if(s[k]==='}'&&s[k-1]!=='\\'){depth--;if(depth===0){k++;break}}
  }
  // Preserve newline positions so diagnostics still report original line numbers.
  out+=s.slice(j,k).replace(/[^\n]/g,' ');
  i=k;
 }
 return out;
}
walk(root);
const problems=[];
for(const abs of sources){
 let s=removeComments(fs.readFileSync(abs,'utf8'));
 // These are internal archival annotations, omitted in the reader-facing master.
 for(const cmd of ['transnote','sourcepage','input','include'])s=eraseCommandArgument(s,cmd);
 const lines=s.split('\n');
 for(let idx=0;idx<lines.length;idx++){
  const line=lines[idx];
  for(const [category,rule] of Object.entries(forbidden)){
   rule.lastIndex=0;
   for(const m of line.matchAll(rule)){
    problems.push({file:path.relative(root,abs),line:idx+1,category,term:m[0],excerpt:line.trim().slice(0,120)});
   }
  }
 }
}
const byCategory=Object.fromEntries(Object.keys(forbidden).map(k=>[k,problems.filter(p=>p.category===k).length]));
const report={pass:problems.length===0,texFiles:sources.length,issues:problems.length,byCategory,examples:problems.slice(0,80),
 notes:'Tests all TeX files; only comments, suppressed transnote/sourcepage macro arguments and input/include file paths are omitted. An unflagged result is not bilingual proofread or PDF acceptance.'};
console.log(JSON.stringify(report,null,2));
if(process.argv.includes('--strict')&&problems.length)process.exitCode=1;
