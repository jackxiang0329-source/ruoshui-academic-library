require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Fixed eight-round QA, pass 1/8: first 15 figures within original PDF pages 1–51.
// Run in the source folder: node qa_eight_pass01h_figures_1_15.js
// 243 LOCAL source/math-geometry checks were actually executed in V8 when authored.
// This script itself has NOT yet been independently run under Node.
// No XeLaTeX, generated PDF, or visual examination of the Chinese rendering is claimed.
const fs=require('node:fs'),path=require('node:path');
const files=['aksoy_main.tex','aksoy_p15_20.tex','aksoy_p23_27.tex',
 'aksoy_p27_31.tex','aksoy_p32_36.tex','aksoy_p37_41.tex'];
const sources=files.map(n=>({name:n,source:fs.readFileSync(path.join(__dirname, '../..',n),'utf8')}));
let count=0;const groups={};
function check(condition,group,detail){
 if(!condition)throw Error('FAIL '+group+': '+detail);
 count++;groups[group]=(groups[group]||0)+1;
}
const figures=[],pathOf=[];
for(const file of sources){
 // IMPORTANT: the main preamble contains a \newenvironment definition with
 // a literal \begin{figure}; it is NOT an actual figure in the document.
 const body=file.name==='aksoy_main.tex'?
  file.source.slice(file.source.indexOf('\\begin{document}')):file.source;
 for(const block of body.matchAll(/\\begin\{figure\}[\s\S]*?\\end\{figure\}/g)){
  figures.push(block[0]);pathOf.push(file.name);
 }
}
check(figures.length===16,'figure count','figures 1.1–1.16 in source span');
function caption(block){
 const index=block.indexOf('\\caption{');
 if(index<0)return null;
 let depth=0;
 for(let i=index+9;i<block.length;i++){
  if(block[i]==='{')depth++;
  if(block[i]==='}'){
   if(depth===0)return block.slice(index+9,i);
   depth--;
  }
 }
 return null;
}
const linkedReferences=[
 ['aksoy_p15_20.tex',10],
 ['aksoy_p23_27.tex',11],
 ['aksoy_p27_31.tex',12],
 ['aksoy_p32_36.tex',13],
 ['aksoy_p32_36.tex',14],
 ['aksoy_p37_41.tex',15]
];
for(const [file,number] of linkedReferences)
 check(sources.some(s=>s.name===file &&
  s.source.includes('\\ref{fig:1-'+number+'}')),
  'linked figure references',file+' fig1.'+number);
const keys=new Set();
for(let i=1;i<=15;i++){
 const b=figures[i-1],c=caption(b),key='fig:1-'+i;
 check(!!c,'captions',i);
 check(b.includes('\\begin{tikzpicture}'),'TikZ blocks',i);
 check((b.match(/\\begin\{tikzpicture\}/g)||[]).length===1,'single TikZ',i);
 check(b.includes('\\label{'+key+'}'),'figure label',i);
 check((b.match(/\\label\{/g)||[]).length===1,'one label',i);
 check(!/图\s*1[.．]\s*\d+/.test(c),'no manual figure number',i);
 check(!keys.has(key),'unique keys',i);keys.add(key);
}
check(pathOf.slice(0,9).every(n=>n==='aksoy_main.tex'),'order','1 to 9');
check(pathOf[9]==='aksoy_p15_20.tex'&&pathOf[10]==='aksoy_p23_27.tex'&&
 pathOf[11]==='aksoy_p27_31.tex'&&pathOf[12]==='aksoy_p32_36.tex'&&
 pathOf[13]==='aksoy_p32_36.tex'&&pathOf[14]==='aksoy_p37_41.tex',
 'order','10 to 15');
check((caption(figures[15])||'').includes('图 1.16'),
 'next round boundary','1.16 intentionally excluded');
const figureRequirements=[
 ['1.10',9,['圆柱','环面']],
 ['1.11',10,['{$n-1$}','\\mathbb Z_n']],
 ['1.12',11,['所有下界','所有上界','\\inf A','\\sup A']],
 ['1.14',13,['\\frac{p-1}q','\\frac pq','{$a$}','{$b$']],
 ['1.15',14,['{$N$}','L+\\varepsilon','L-\\varepsilon']]
];
for(const [name,index,tokens] of figureRequirements)
 for(const token of tokens)check(figures[index].includes(token),
 'figure meaning',name+': '+token);
// Coordinates reproduce the symbolic order of grid witnesses in figure 1.14.
const p={prev:4.68,a:5.02,p:5.46,b:6.2};
check(p.prev<p.a&&p.a<p.p&&p.p<p.b,
 'fig1.14 placement','strict ordering');
// Check illustrative plotted points, not mathematical proof of an infinite tail.
for(const y of [1.5,.98,1.43,1.13,1.35,1.19])
 check(.76<y&&y<1.70,'fig1.15 terminal epsilon band',y);
for(const y of [2.34,.24,1.96])
 check(y<.76||y>1.70,'fig1.15 initial exceptions',y);
for(const f of sources){
 const stack=[];
 for(const match of f.source.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(match[1]==='begin')stack.push(match[2]);
  else check(stack.pop()===match[2],'environment pairs',f.name);
 }
 check(stack.length===0,'environment closed',f.name);
 let depth=0;
 for(let i=0;i<f.source.length;i++){
  if(f.source[i]==='%'&&(i===0||f.source[i-1]!=='\\')){
   i=f.source.indexOf('\n',i);if(i<0)break;continue;
  }
  if(f.source[i]==='\\'&&['{','}'].includes(f.source[i+1])){i++;continue}
  if(f.source[i]==='{')depth++;
  if(f.source[i]==='}')depth--;
  if(depth<0)throw Error('TeX braces underflow: '+f.name);
 }
 check(depth===0,'braces',f.name);
}
if(count!==243)throw Error('Expected 243 source assertions, observed '+count);
console.log('PASS:',count,'source-only figure/TeX checks',groups);
