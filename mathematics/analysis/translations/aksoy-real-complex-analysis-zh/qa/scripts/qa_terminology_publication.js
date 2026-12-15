#!/usr/bin/env node
'use strict';
// Chinese math-language consistency gate for the reader-visible Aksoy edition.
// This is a text/terminology preflight, not an English-original comparison.
const fs = require('node:fs'), path = require('node:path');
const base = path.resolve(__dirname, '../..');
const lines = fs.readFileSync(path.join(base, 'TERMS.csv'), 'utf8').replace(/^\uFEFF/,'').split(/\r?\n/);
const dictionary = new Map(), issues = [];
for (let i=1;i<lines.length;i++){
 const row=lines[i].trim();if(!row)continue;
 const comma=row.indexOf(',');
 if(comma<1){issues.push({category:'bad-csv-row',line:i+1,excerpt:row});continue;}
 const en=row.slice(0,comma).trim(),cn=row.slice(comma+1).trim(),key=en.toLowerCase();
 if(!cn||!en){issues.push({category:'empty-term',line:i+1,excerpt:row});continue;}
 if(dictionary.has(key)&&dictionary.get(key)!==cn)
   issues.push({category:'conflicting-translation',line:i+1,english:en,first:dictionary.get(key),second:cn});
 else dictionary.set(key,cn);
}
const discouraged=[
 ['傅立叶','傅里叶'],['勒伯格','勒贝格'],['勒贝克','勒贝格'],
 ['费杰','费耶'],['本质奇点','本性奇点'],
 ['里曼积分','黎曼积分'],['普朗谢雷尔','普朗歇雷尔'],
 ['几乎到处','几乎处处'],
 ['傅比尼','富比尼'],
 ['奥斯特罗夫斯基','奥斯特洛夫斯基'],
 ['集合的特征函数','指示函数']
];
const files=[];
function walk(d){for(const entry of fs.readdirSync(d,{withFileTypes:true})){
 if(entry.isDirectory()){if(!['.git','build','node_modules','dist'].includes(entry.name))walk(path.join(d,entry.name));}
 else if(entry.isFile()&&entry.name.endsWith('.tex'))files.push(path.join(d,entry.name));
}}
function uncomment(source){return source.split('\n').map(line=>{
 let out='',slash=0;for(const ch of line){if(ch==='%'&&slash%2===0)break;out+=ch;slash=ch==='\\'?slash+1:0;}return out;
}).join('\n');}
function scrubMacro(src,name){
 const p='\\'+name;let out='',i=0;
 while(i<src.length){
  const k=src.indexOf(p,i);if(k<0){out+=src.slice(i);break;}
  out+=src.slice(i,k);let a=k+p.length;
  if(/[a-zA-Z]/.test(src[a]||'')){out+=p;i=a;continue;}
  while(/\s/.test(src[a]||'')&&a<src.length)a++;
  if(src[a]!=='{'){out+=p;i=k+p.length;continue;}
  let depth=0,start=a;
  while(a<src.length){if(src[a]==='{'&&src[a-1]!=='\\')depth++;if(src[a]==='}'&&src[a-1]!=='\\'){depth--;if(depth===0){a++;break;}}a++;}
  out+=src.slice(k,a).replace(/[^\n]/g,' ');i=a;
 }
 return out;
}
walk(base);
const counts={};
for(const file of files){
 let source=uncomment(fs.readFileSync(file,'utf8'));
 for(const name of ['transnote','sourcepage','input','include'])source=scrubMacro(source,name);
 for(const [index,line] of source.split('\n').entries()){
  for(const [wrong,right] of discouraged){
   if(line.includes(wrong)){counts[wrong]=(counts[wrong]||0)+1;
    issues.push({category:'nonstandard-term',file:path.relative(base,file),line:index+1,wrong,prefer:right,excerpt:line.trim().slice(0,140)});}
  }
 }
}
const report={pass:issues.length===0,texFiles:files.length,glossaryEntries:dictionary.size,problems:issues.length,counts,examples:issues.slice(0,100),limitations:'Term scan only; original-text fidelity and semantic consistency still require bilingual human-equivalent review'};
console.log(JSON.stringify(report,null,2));
if(process.argv.includes('--strict')&&issues.length)process.exitCode=1;
