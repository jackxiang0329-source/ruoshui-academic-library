# Aksoy 译著已完成阶段的历史质检脚本 · 源码合订档案

**完整无损保存24份历史 JavaScript 质检源码**：每份源脚本以独立代码块收录，保留原文件名、原 Git Blob SHA、文本及代码。它们不在最新的 GitHub Actions 执行链中；目前可执行的总控、数学审校、出版门禁与归档核验脚本仍保留为独立文件。若要重放某个旧阶段，可从 GitHub `backup/pre-deep-simplify-2026-11-22` 分支恢复原文件。

## 原脚本索引

- [qa_eight_pass01b_exercises.js](#legacy-qa_eight_pass01b_exercises)
- [qa_eight_pass01c_number_systems.js](#legacy-qa_eight_pass01c_number_systems)
- [qa_eight_pass01d_core_proofs.js](#legacy-qa_eight_pass01d_core_proofs)
- [qa_eight_pass01e_sets_cardinals.js](#legacy-qa_eight_pass01e_sets_cardinals)
- [qa_eight_pass01f_quotients_choice.js](#legacy-qa_eight_pass01f_quotients_choice)
- [qa_eight_pass01g_40_51.js](#legacy-qa_eight_pass01g_40_51)
- [qa_eight_pass01h_figures_1_15.js](#legacy-qa_eight_pass01h_figures_1_15)
- [qa_eight_pass01i_reader_cleanliness.js](#legacy-qa_eight_pass01i_reader_cleanliness)
- [qa_eight_pass02a_52_72.js](#legacy-qa_eight_pass02a_52_72)
- [qa_eight_pass02b_73_102.js](#legacy-qa_eight_pass02b_73_102)
- [qa_eight_pass03_103_152.js](#legacy-qa_eight_pass03_103_152)
- [qa_eight_pass04_153_202.js](#legacy-qa_eight_pass04_153_202)
- [qa_eight_pass05_203_252.js](#legacy-qa_eight_pass05_203_252)
- [qa_eight_pass06_253_302.js](#legacy-qa_eight_pass06_253_302)
- [qa_eight_pass07_303_352.js](#legacy-qa_eight_pass07_303_352)
- [qa_sixpass_05k.js](#legacy-qa_sixpass_05k)
- [qa_sixpass_05l.js](#legacy-qa_sixpass_05l)
- [qa_sixpass_06d.js](#legacy-qa_sixpass_06d)
- [qa_sixpass_06e.js](#legacy-qa_sixpass_06e)
- [qa_sixpass_06f.js](#legacy-qa_sixpass_06f)
- [qa_sixpass_06g.js](#legacy-qa_sixpass_06g)
- [qa_sixpass_06h.js](#legacy-qa_sixpass_06h)
- [qa_sixpass_06i.js](#legacy-qa_sixpass_06i)
- [qa_sixpass_06j_endmatter.js](#legacy-qa_sixpass_06j_endmatter)

---

<a id="legacy-qa_eight_pass01b_exercises"></a>

## qa_eight_pass01b_exercises.js

- 原SHA-1 Blob: `fb71bb70a46d4a5d12509035cb2d8a3172f36f0c`，大小 3498 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Strict eight-pass QA, pass1, original PDF physical pages 25,26,29,32–34.
// Run from source directory: node qa_eight_pass01b_exercises.js
// Finite samples supplement rather than replace full mathematical proofs.
// Does NOT run XeLaTeX or verify page-rendered figures.
const fs=require('node:fs'),path=require('node:path'),read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const a=read('aksoy_solutions_23_ex1_15_eightpass.tex'),
 e=read('aksoy_exercises_p20_23.tex'),
 main=read('aksoy_main.tex'),
 sub=read('aksoy_p15_20.tex');
let total=0;const groups={};
function ok(cond,cat,reason){if(!cond)throw Error('FAIL '+cat+' '+reason);total++;groups[cat]=(groups[cat]||0)+1}
for(let i=1;i<=15;i++)ok(a.includes('\\item['+i+'.]'),'exercise coverage',i);
ok((a.match(/\\item\[\d+\.\]/g)||[]).length===15,'exercise coverage','count');
ok(e.includes('\\input{aksoy_solutions_23_ex1_15_eightpass.tex}'),'wiring','exercise input');
ok(main.includes('\\input{aksoy_exercises_p20_23.tex}'),'wiring','master input');
ok(e.includes('零多项式'),'definitions','nonzero polynomial');
ok(a.includes('非零')&&a.includes('可数'),'definitions','countability proof');
ok(main.includes('参见本节末习题 14')&&main.includes('见本节末习题 13'),'cross-references','main');
ok(sub.includes('本节末习题 15'),'cross-references','section');
for(let A=0;A<8;A++)for(let B=0;B<8;B++)for(let C=0;C<8;C++){
 ok((A|(B&C))===((A|B)&(A|C)),'set distributivity','union');
 ok((A&(B|C))===((A&B)|(A&C)),'set distributivity','intersection');
 ok((7^(A|B))===((7^A)&(7^B)),'DeMorgan','union');
 ok((7^(A&B))===((7^A)|(7^B)),'DeMorgan','intersection');
}
ok((1|(0&2))!==((1|0)&(0|2)),'original distributivity counterexample','first');
ok((0&(1|1))!==((0&1)|(1&1)),'original distributivity counterexample','second');
for(let A=0;A<8;A++)for(let B=0;B<8;B++){
 ok((A|B)===B?(A&B)===A:(A&B)!==A,'subset equivalent','union');
 ok((A&B)===A?(A|B)===B:(A|B)!==B,'subset equivalent','intersection');
}
for(let n=1;n<=34;n++)for(const x of [-.95,-.8,-.5,-.1,0,.01,.4,1,3.5,8.5])
 ok((1+x)**n+1e-8>=1+n*x,'Bernoulli examples',n+'/'+x);
for(let n=4;n<=50;n++)ok(2**n>=n*n,'exponential lower bound',n);
for(let j=1;j<=198;j++){
 const y=j/199,t=2*y-1,x=t/(1-Math.abs(t));
 ok(Math.abs((1+x/(1+Math.abs(x)))/2-y)<1e-12,'explicit R interval bijection',j);
}
for(let n=2;n<=100;n++){
 let units=0;for(let a=1;a<n;a++)if(Array.from({length:n},(_,b)=>a*b%n).includes(1))units++;
 let prime=true;for(let k=2;k*k<=n;k++)if(n%k===0)prime=false;
 ok((units===n-1)===prime,'Zn field criterion',n);
}
function structural(s,name){
 let stack=[];
 for(const x of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(x[1]==='begin')stack.push(x[2]);
  else ok(stack.pop()===x[2],'TeX environments',name+x[2]);
 }
 ok(stack.length===0,'TeX environments',name);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){i=s.indexOf('\n',i);if(i<0)break;continue}
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('TeX brace underflow '+name);
 }
 ok(depth===0,'TeX braces',name);
}
structural(a,'exercise solutions');structural(e,'exercise section');structural(sub,'equivalence chapter');
if(total!==2909)throw Error('Expected 2909 actual '+total);
console.log('PASS: '+total+' focused assertions',groups);

~~~~~~

<a id="legacy-qa_eight_pass01c_number_systems"></a>

## qa_eight_pass01c_number_systems.js

- 原SHA-1 Blob: `7f01c50fed99b0dcd6fed8c92a08038518ab0db8`，大小 3299 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Eight consecutive PDF QA passes, pass 1/8 (PDF pp40,49–50).
// Run: node qa_eight_pass01c_number_systems.js from the LaTeX source directory.
// These are 2349 *finite/local* checks, never a replacement for proofs or a PDF build.
const fs=require('node:fs'),path=require('node:path');
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const a=read('aksoy_solutions_28_ex1_6_eightpass.tex'),
 b=read('aksoy_solutions_37_ex1_13_eightpass.tex'),
 c=read('aksoy_p27_31.tex'),d=read('aksoy_p37_41.tex'),
 main=read('aksoy_main.tex');
let passed=0;function check(v,description){if(!v)throw Error('FAIL '+description);passed++;}
for(let i=1;i<=6;i++)check(a.includes('\\item['+i+'.]'),'1.2 exercise '+i);
for(let i=1;i<=13;i++)check(b.includes('\\item['+i+'.]'),'1.3 exercise '+i);
check((a.match(/\\item\[\d+\.\]/g)||[]).length===6,'1.2 exact count');
check((b.match(/\\item\[\d+\.\]/g)||[]).length===13,'1.3 exact count');
check(c.includes('\\input{aksoy_solutions_28_ex1_6_eightpass.tex}'),'1.2 wired');
check(d.includes('\\input{aksoy_solutions_37_ex1_13_eightpass.tex}'),'1.3 wired');
check(main.includes('\\input{aksoy_p27_31.tex}')&&main.includes('\\input{aksoy_p37_41.tex}'),'master wired');
for(let i=0;i<7;i++)for(let j=0;j<7;j++){
 check((i+j)%7>=0&&(i+j)%7<7,'mod 7 addition representative');
 check((i*j)%7>=0&&(i*j)%7<7,'mod 7 product representative');
}
for(let x=1;x<=9;x++){
 const unit=[...Array(10)].some((_,y)=>y>0&&(x*y)%10===1);
 check(unit===[1,3,7,9].includes(x),'mod10 units '+x);
}
for(const x of [2,4,5,6,8])
 check([...Array(10)].some((_,y)=>y>0&&(x*y)%10===0),'mod10 zero divisor '+x);
for(let x=-20;x<=20;x++)for(let y=-20;y<=20;y++)
 check(x*y!==0||x===0||y===0,'p=0 satisfies prime divisibility implication');
for(const alpha of [Math.SQRT2,Math.sqrt(3),Math.PI,Math.E])for(let N=1;N<=80;N++){
 let found=false;
 for(let q=1;q<=N;q++){
  const p=Math.round(q*alpha);
  if(Math.abs(alpha-p/q)<1/(q*N)-1e-14){found=true;break}
 }
 check(found,'Dirichlet approximant alpha='+alpha+' N='+N);
}
for(let a=1;a<=10;a++)for(let b=1;b<=10;b++){
 const v=a/(a+b);check(v>0&&v<1,'real bounds n/(n+m)');
}
for(let A=-4;A<=4;A++)for(let B=-4;B<=4;B++){
 const x=[A,A+1],y=[B,B+1];
 const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
 check(Math.max(...v)>=Math.min(...v),'bilinear endpoint bounds');
}
function structure(s,name){
 const stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else check(stack.pop()===m[2],name+' TeX environment');
 }
 check(stack.length===0,name+' environments closed');
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error(name+' unmatched TeX brace');
 }
 check(depth===0,name+' TeX braces closed');
}
for(const [n,s] of [['solutions 1.2',a],['solutions 1.3',b],['chapter 1.2',c],['chapter 1.3',d]])
 structure(s,n);
if(passed!==2349)throw Error('Expected 2349; got '+passed);
console.log('PASS',passed,'finite math/source assertions; no XeLaTeX');

~~~~~~

<a id="legacy-qa_eight_pass01d_core_proofs"></a>

## qa_eight_pass01d_core_proofs.js

- 原SHA-1 Blob: `9846087c9a6590ab18ca7616e193f70fc166ea9b`，大小 2499 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Fixed 8-pass review, pass 1/8, original PDF physical 44–48 (printed 32–36).
// Run from this GitHub source directory: node qa_eight_pass01d_core_proofs.js
// 1048 finite sample + static checks, NOT a universal mathematical proof;
// no XeLaTeX, PDF build, or rendered TikZ has been tested by this script.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname, '../..','aksoy_p32_36.tex'),'utf8');
let total=0;const groups={};
function check(cond,group,label){if(!cond)throw Error('FAIL '+group+': '+label);total++;groups[group]=(groups[group]||0)+1;}
for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++){
 check(Math.abs(x+y)<=Math.abs(x)+Math.abs(y),'triangle','x='+x+' y='+y);
 check(Math.abs(Math.abs(x)-Math.abs(y))<=Math.abs(x-y),'reverse-triangle','x='+x+' y='+y);
}
for(let k=2;k<=50;k++)for(const c of [.2,.5,1,1.7,4.8]){
 const left=0,right=1/k,witness=1/(k*k);
 check(left<=witness&&witness<=right,'nested-interval','k='+k);
}
for(let i=-50;i<=50;i++)for(const epsilon of [.01,.1,1]){
 const x=i/7,r=Math.floor((x-epsilon)*10000)+1,q=r/10000;
 check(q>x-epsilon&&q<x+epsilon,'rational density','x='+x+' eps='+epsilon);
}
for(let i=-30;i<=30;i++)for(const epsilon of [.1,.3,1,2]){
 const a=i*.11,b=a+epsilon;
 const ra=a-Math.SQRT2,rb=b-Math.SQRT2;
 const r=(Math.floor(ra*100000)+Math.ceil(rb*100000))/200000;
 const alpha=r+Math.SQRT2;
 check(alpha>a&&alpha<b,'irrational-shift','a='+a+' b='+b);
}
for(const token of [
 '0\\le b-a\\le b_n-a_n',
 '\\boxed{\\bigcap_{n=1}^{\\infty}I_n=\\{a\\}}.',
 'a-\\sqrt2<r<b-\\sqrt2',
 '-(|x|+|y|)\\le x+y\\le|x|+|y|',
 '\\boxed{|x+y|\\le|x|+|y|}'
])check(src.includes(token),'TeX proofs','token='+token);
let env=[];
for(const m of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(m[1]==='begin')env.push(m[2]);
 else check(env.pop()===m[2],'TeX environments',m[2]);
}
check(env.length===0,'TeX environments','closed');
let depth=0;
for(let i=0;i<src.length;i++){
 if(src[i]==='%'&&(i===0||src[i-1]!=='\\')){
  i=src.indexOf('\n',i);if(i<0)break;continue;
 }
 if(src[i]==='\\'&&['{','}'].includes(src[i+1])){i++;continue}
 if(src[i]==='{')depth++;
 if(src[i]==='}')depth--;
 if(depth<0)throw Error('TeX brace underflow');
}
check(depth===0,'TeX braces','balanced');
if(total!==1048)throw Error('Expected exactly 1048; got '+total);
console.log('PASS:',total,'local proof and TeX assertions',groups);

~~~~~~

<a id="legacy-qa_eight_pass01e_sets_cardinals"></a>

## qa_eight_pass01e_sets_cardinals.js

- 原SHA-1 Blob: `ff4446e0a331453569b9d53022e9a686ddbf0ba7`，大小 3085 字节

~~~~~~javascript
// Fixed 8-round page review; pass 1/8, original PDF physical pages 14, 22–25.
// Run in this TeX source directory: node qa_eight_pass01e_sets_cardinals.js
// Verifies 1,259 finite/computational and structural assertions.
// These tests do not replace the general proof, textual page QA, or XeLaTeX.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname, '../..','aksoy_main.tex'),'utf8');
let checks=0;
function ok(condition,context){if(!condition)throw Error('FAIL '+context);checks++}
for(let n=0;n<=5;n++)for(let m=0;m<=5;m++){
 let hasInjection=false,hasSurjection=false,count=0;
 const visit=values=>{
  if(values.length===n){
   count++;
   if(new Set(values).size===n)hasInjection=true;
   if(new Set(values).size===m)hasSurjection=true;
   return;
  }
  for(let y=0;y<m;y++)visit([...values,y]);
 };
 visit([]);
 ok(count===(n===0?1:m===0?0:m**n),'finite function count '+n+'/'+m);
 ok(hasInjection===(n<=m),'finite injectivity '+n+'/'+m);
 ok(hasSurjection===(m===0?n===0:n>=m),'surjective with empty case '+n+'/'+m);
}
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
const seq=[];
for(let s=2;s<=40;s++)for(let p=1;p<s;p++){
 const q=s-p;
 if(gcd(p,q)!==1)continue;
 const key=p+'/'+q;
 ok(!seq.includes(key),'coprime diagonal unique '+key);
 seq.push(key);
}
const expected=['1/1','1/2','2/1','1/3','3/1','1/4','2/3','3/2','4/1'];
for(let i=0;i<expected.length;i++)
 ok(seq[i]===expected[i],'diagonal prefix '+i);
for(let q=1;q<=12;q++)for(let p=1;p<=12;p++)
 if(gcd(p,q)===1)ok(seq.includes(p+'/'+q),'diagonal coverage '+p+'/'+q);
for(let n=0;n<=18;n++)ok(2**n>n,'finite Cantor cardinality n='+n);
for(let i=-70;i<=70;i++){
 const x=i/7,y=.5*(1+x/(1+Math.abs(x))),t=2*y-1,
  x2=t/(1-Math.abs(t));
 ok(y>0&&y<1,'R to interval '+i);
 ok(Math.abs(x2-x)<1e-9,'interval inverse '+i);
}
for(let k=1;k<=199;k++){
 const y=k/200,t=2*y-1,x=t/(1-Math.abs(t));
 ok(Math.abs(.5*(1+x/(1+Math.abs(x)))-y)<1e-12,'interval to R '+k);
}
for(const needle of [
 '真类是不能作为集合的类',
 '\\mathcal R\\in\\mathcal R',
 'p^{-1}(\\{y\\})',
 '\\exists\\text{满射 }p:X\\to Y',
 '\\lvert Y\\rvert\\le\\lvert X\\rvert',
 'y_0\\in Y',
 '3/1$ 是第 $5$ 项',
 '\\gcd(p,q)=1',
 '$X=Y=\\varnothing$',
 '集合可以具有\\textbf{算法上不可判定}'
])ok(src.includes(needle),'mathematical source text '+needle);
const env=[];
for(const v of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(v[1]==='begin')env.push(v[2]);
 else ok(env.pop()===v[2],'TeX environment '+v[2]);
}
ok(env.length===0,'TeX environments closed');
let level=0;
for(let k=0;k<src.length;k++){
 if(src[k]==='%'&&(k===0||src[k-1]!=='\\')){
  const next=src.indexOf('\n',k);if(next<0)break;k=next;continue;
 }
 if(src[k]==='\\'&&['{','}'].includes(src[k+1])){k++;continue}
 if(src[k]==='{')level++;
 if(src[k]==='}')level--;
 if(level<0)throw Error('TeX brace underflow');
}
ok(level===0,'TeX braces balanced');
if(checks!==1259)throw Error('Expected 1259 checks; observed '+checks);
console.log('PASS:',checks,'finite math/structural checks; PDF compilation not run');

~~~~~~

<a id="legacy-qa_eight_pass01f_quotients_choice"></a>

## qa_eight_pass01f_quotients_choice.js

- 原SHA-1 Blob: `db93ca67428ce316d8693b7f316b212f799fe902`，大小 4818 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy ordered eight-round QA, pass 1/8, source PDF physical pages 27–39.
// Run from the LaTeX source directory: node qa_eight_pass01f_quotients_choice.js
// 11422 *local* finite mathematics and TeX structure assertions. No XeLaTeX or PDF render.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p15_20.tex','aksoy_exercises_p20_23.tex','aksoy_p23_27.tex','aksoy_main.tex'];
const source=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let count=0;const groups={};function ok(cond,category,why){
 if(!cond)throw Error('FAIL '+category+' '+why);
 count++;groups[category]=(groups[category]||0)+1;
}
const gcd=(a,b)=>b===0?Math.abs(a):gcd(b,a%b);
function canonical(x,y){
 if(x===0&&y===0)return 'ZERO';
 const d=gcd(x,y),a=x/d,b=y/d;
 return a<0||(a===0&&b<0)?(-a)+','+(-b):a+','+b;
}
for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)
 for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++){
  const eq=(x===0&&y===0&&u===0&&v===0)||
   (x!==0||y!==0)&&(u!==0||v!==0)&&x*v===y*u;
  ok((canonical(x,y)===canonical(u,v))===eq,'quotient direction','vectors');
 }
let surjectiveMaps=0;
for(let n=0;n<=5;n++)for(let m=0;m<=3;m++){
 const vals=[];
 function enumerate(i){
  if(i===n){
   if(new Set(vals).size!==m)return;
   surjectiveMaps++;
   const classes=new Map();
   for(let x=0;x<n;x++){
    const y=vals[x];
    if(!classes.has(y))classes.set(y,[]);
    classes.get(y).push(x);
   }
   ok(classes.size===m,'quotient class count',n+'/'+m);
   for(const [y,xs] of classes)
    ok(xs.every(x=>vals[x]===y),'induced map well-defined',n+'/'+m+'/'+y);
   ok(new Set(classes.keys()).size===m,'induced map bijective',n+'/'+m);
   return;
  }
  for(let y=0;y<m;y++){vals.push(y);enumerate(i+1);vals.pop()}
 }
 enumerate(0);
}
for(let p=-3;p<=3;p++)for(let q=1;q<=5;q++)
 for(let r=-3;r<=3;r++)for(let s=1;s<=5;s++)
 for(const k of [1,2,3])for(const l of [1,2]){
  const num=p*s+r*q,den=q*s;
  const scaled=p*k*(s*l)+r*l*(q*k),scaledDen=q*k*s*l;
  ok(num*scaledDen===scaled*den,'rational addition independent of representatives','fractions');
 }
for(let x=1;x<=30;x++){
 ok(x+0===x&&x*1===x,'N0 identity','integer');
 ok(![1,2,3,4,5].every(k=>k+x===k),'N addition has no identity','integer');
}
function independent(mask){
 const basis=[];
 for(let v=0;v<8;v++)if(mask&(1<<v)){
  let t=v;
  for(const b of basis)t=Math.min(t,t^b);
  if(t===0)return false;
  basis.push(t);basis.sort((a,b)=>b-a);
 }
 return true;
}
function spans(mask){
 const all=new Set([0]);
 for(let v=0;v<8;v++)if(mask&(1<<v))
  for(const x of [...all])all.add(x^v);
 return all.size===8;
}
const masks=Array.from({length:256},(_,i)=>i).filter(independent);
for(const mask of masks){
 let maximal=true;
 for(let v=0;v<8;v++)
  if(!(mask&(1<<v))&&independent(mask|(1<<v)))maximal=false;
 ok(!maximal||spans(mask),'GF2 maximal independent spanning','mask');
}
for(const a of masks)for(const b of masks)
 if((a&b)===a)ok(independent(a|b),'chain union independent','mask');
for(const token of ['\\mathbb P^1(\\mathbb Q)','\\overline f([x])=f(x)',
 '\\operatorname{span}B\\ne V','\\mathscr I','\\gcd(|a|,|b|)=1'])
 ok(source[names[0]].includes(token),'quotient/Zorn proof present',token);
for(const token of ['\\mathbb N_0=\\{0\\}\\cup\\mathbb N',
 '\\mathbb N_0$ 中','\\mathbb N_0,+'])
 ok(source[names[1]].includes(token),'N and N0 corrected',token);
for(const token of ['\\frac ab+\\frac cd=\\frac{ad+bc}{bd}',
 '标准的域定义','$0\\ne1$'])
 ok(source[names[2]].includes(token),'fraction/field corrected',token);
ok(source[names[2]].includes('{$n-1$}'),'generic Figure 1.11','n-1 label');
ok(!source[names[2]].includes('模 $12$ 的整数按圆周排列'),'generic Figure 1.11','no fixed Z12 clock');
for(const name of names.slice(0,3)){
 const s=source[name],stack=[];
 for(const v of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(v[1]==='begin')stack.push(v[2]);
  else ok(stack.pop()===v[2],'LaTeX environments',name);
 }
 ok(stack.length===0,'LaTeX environment stack',name);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('LaTeX brace underflow '+name);
 }
 ok(depth===0,'LaTeX braces',name);
}
ok(names.slice(0,3).every(n=>source[names[3]].includes('\\input{'+n+'}')),
 'master source wiring','all three');
if(surjectiveMaps!==250)throw Error('Surjection enumeration unexpected: '+surjectiveMaps);
if(count!==11422)throw Error('Expected 11422, observed '+count);
console.log('PASS '+count+' local assertions. Does not imply page acceptance.',groups);

~~~~~~

<a id="legacy-qa_eight_pass01g_40_51"></a>

## qa_eight_pass01g_40_51.js

- 原SHA-1 Blob: `aa33b7b6db63d15cf5da9e8681304175b8961193`，大小 4031 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy: eight fixed consecutive PDF QA rounds, pass 1/8, physical pages 40–51.
// Run from this source folder: node qa_eight_pass01g_40_51.js
// 7355 local assertions checked in the in-memory JS environment at authoring time.
// NOT a XeLaTeX run, a render test, a full-page proof, or a whole-book acceptance.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p27_31.tex','aksoy_p32_36.tex','aksoy_p37_41.tex','aksoy_main.tex'];
const S=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let total=0;const counts={};
function check(v,group,label){
 if(!v)throw Error('FAIL '+group+': '+label);
 total++;counts[group]=(counts[group]||0)+1;
}
// Example 19: direct algebraic witnesses, without citing the later density theorem.
for(let q=1;q<=50;q++)for(let p=q;p<=4*q;p++){
 const s=p/q;
 if(s*s===2)throw Error('Rational sqrt(2) candidate unexpectedly found');
 if(s*s<2){
  const delta=(2-s*s)/(4*(s+1)),t=s+delta;
  check(delta>0&&delta<1&&t>s&&t*t<2,'rational below sqrt2 witness',p+'/'+q);
 }else{
  const u=(s+2/s)/2;
  check(u<s&&u>Math.SQRT2&&u*u>2,'rational above sqrt2 descent',p+'/'+q);
 }
}
// Sequence x_n=1-10^-n tends to 1 but first two decimal digits never agree.
for(let n=3;n<=10;n++){
 const x=1-10**(-n);
 check(Math.abs(x-1)<.005,'decimal counterexample','distance '+n);
 check(Math.floor(x*100)===99&&Math.floor(1*100)%100===0,
  'decimal counterexample','digits '+n);
}
// Example 21: N must be a positive integer and n>=N gives a STRICT error bound.
for(const eps of [.0001,.001,.005,.01,.2,.5,1,5,70,100]){
 const N=Math.max(1,Math.floor(7/eps-5)+1);
 for(let k=0;k<=25;k++){
  const n=N+k,x=(2*n+3)/(n+5);
  check(Number.isInteger(N)&&N>=1&&Math.abs(x-2)<eps,
   'epsilon N actual strict inequality',eps+'/'+n);
 }
}
// Use *integer* cross-multiplication to avoid float-floor boundary failures.
for(let q=5;q<=50;q++)for(let ia=-20;ia<=20;ia++){
 const p=Math.floor(ia*q/7)+1;
 check((p-1)*7<=ia*q&&ia*q<7*p&&7*p<ia*q+14,
  'density integer grid incl negative',q+'/'+ia);
}
for(let n=2;n<=50;n++){
 let prime=true;
 for(let x=2;x*x<=n;x++)if(n%x===0){prime=false;break}
 let allUnits=true;
 for(let a=1;a<n;a++){
  let invertible=false;
  for(let b=1;b<n;b++)if(a*b%n===1)invertible=true;
  if(!invertible)allUnits=false;
  check(invertible||Array.from({length:n-1},(_,i)=>i+1)
   .some(b=>(a*b)%n===0),
   'mod n invertible or zero divisor',a+'/'+n);
 }
 check(allUnits===prime,'field iff prime n',n);
}
for(const [file,terms] of [
 ['aksoy_p27_31.tex',[
  '所有下界','所有上界','\\delta=\\frac{2-s^2}{4(s+1)}',
  'u^2-2=\\frac{(s^2-2)^2}{4s^2}']],
 ['aksoy_p32_36.tex',[
  '\\frac{p-1}q','q(b-a)>1','\\lfloor qa\\rfloor+1',
  'a-\\sqrt2<r<b-\\sqrt2']],
 ['aksoy_p37_41.tex',[
  '\\node[below] at (4,-.08) {$N$}',
  'n\\ge N\\ \\Longrightarrow\\ |x_n-L|<\\varepsilon',
  'x_n=1-10^{-n}','$|x_n-L|=10^{-n}\\to0$',
  '\\left|\\frac{2n+3-2(n+5)}{n+5}\\right|']]
])for(const token of terms)
 check(S[file].includes(token),'source math and figures',file+': '+token);
for(const n of names.slice(0,3)){
 const s=S[n],stack=[];
 for(const match of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(match[1]==='begin')stack.push(match[2]);
  else check(stack.pop()===match[2],'LaTeX env',n);
 }
 check(stack.length===0,'LaTeX env','end '+n);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('Unbalanced TeX braces '+n);
 }
 check(depth===0,'TeX braces',n);
}
check(names.slice(0,3).every(n=>S['aksoy_main.tex'].includes('\\input{'+n+'}')),
 'master wiring','three modules');
if(total!==7355)throw Error('Expected exactly 7355, actual '+total);
console.log('PASS '+total+' local math/TeX assertions',counts);

~~~~~~

<a id="legacy-qa_eight_pass01h_figures_1_15"></a>

## qa_eight_pass01h_figures_1_15.js

- 原SHA-1 Blob: `8611784cdb6f1c8c4b07df181271f0dfb352bfd0`，大小 4793 字节

~~~~~~javascript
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

~~~~~~

<a id="legacy-qa_eight_pass01i_reader_cleanliness"></a>

## qa_eight_pass01i_reader_cleanliness.js

- 原SHA-1 Blob: `7fba947da94ff4af681f032ba019668d7cdbaced`，大小 5402 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight-round proofread, pass 1/8, original PDF physical pages 1–51.
// Node entry: node qa_eight_pass01i_reader_cleanliness.js (from source directory).
// These 1008 STATIC source assertions were separately executed with in-memory V8.
// The committed Node script has NOT been independently executed by Node.
// No PDF, font, TikZ rendering, XeLaTeX or full-page acceptance is implied.
const fs=require('node:fs'),path=require('node:path');
const names=[
 'aksoy_main.tex','aksoy_p15_20.tex','aksoy_exercises_p20_23.tex',
 'aksoy_solutions_23_ex1_15_eightpass.tex','aksoy_p23_27.tex',
 'aksoy_p27_31.tex','aksoy_solutions_28_ex1_6_eightpass.tex',
 'aksoy_p32_36.tex','aksoy_p37_41.tex',
 'aksoy_solutions_37_ex1_13_eightpass.tex'
];
const sources=Object.fromEntries(names.map(n=>
 [n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
const main=sources['aksoy_main.tex'];
const first=main.slice(0,main.indexOf('\\input{aksoy_p42_45.tex}'));
const scoped=names.map(n=>({name:n,text:n==='aksoy_main.tex'?first:sources[n]}));
let count=0;const counts={};
function check(value,group,context){
 if(!value)throw Error('FAIL '+group+': '+context);
 count++;counts[group]=(counts[group]||0)+1;
}
const forbidden=[
 '旧译稿','译稿','本轮','本译稿','XeLaTeX','中文PDF','源码','历史勘误',
 '未编译','见新增完整','列入勘误','已在译稿','具体编译'
];
let translatorNotes=0;
for(const f of scoped){
 const text=f.text;
 for(const m of text.matchAll(/\\transnote\{/g)){
  const start=m.index+11;
  let depth=0,end=start;
  for(;end<text.length;end++){
   if(text[end]==='{')depth++;
   else if(text[end]==='}'){
    if(depth===0)break;
    depth--;
   }
  }
  check(end<text.length,'closed translator note',f.name);
  const note=text.slice(start,end);
  for(const word of forbidden)
   check(!note.includes(word),
    'reader notes free of draft language',f.name+'/'+word);
  translatorNotes++;
 }
 // The main file must be checked whole, because its document environment
 // closes AFTER the first-round chapter boundary.
 const raw=f.name==='aksoy_main.tex'?main:text;
 const env=[];
 for(const m of raw.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')env.push(m[2]);
  else check(env.pop()===m[2],'environment pairing',f.name);
 }
 check(env.length===0,'environments closed',f.name);
 let braces=0,display=0,inline=false;
 for(let j=0;j<raw.length;j++){
  const ch=raw[j];
  if(ch==='%'&&(j===0||raw[j-1]!=='\\')){
   j=raw.indexOf('\n',j);
   if(j<0)break;
   continue;
  }
  if(ch==='\\'){
   if(raw[j+1]==='\\'||['{','}','$','%'].includes(raw[j+1])){
    j++;continue;
   }
   if(raw[j+1]==='['){display++;j++;continue;}
   if(raw[j+1]===']'){
    display--;j++;
    check(display>=0,'display math no underflow',f.name);
    continue;
   }
  }
  if(ch==='{')braces++;
  if(ch==='}')braces--;
  if(ch==='$')inline=!inline;
  if(braces<0)throw Error('TeX brace underflow: '+f.name);
 }
 check(braces===0,'braces balanced',f.name);
 check(display===0,'display math closed',f.name);
 check(!inline,'inline math closed',f.name);
}
check(translatorNotes===43,'translator note count',translatorNotes);
const labels=[],refs=[];
for(const f of scoped){
 for(const m of f.text.matchAll(/\\label\{([^}]+)\}/g))labels.push(m[1]);
 for(const m of f.text.matchAll(/\\(?:eqref|ref|autoref|pageref)\{([^}]+)\}/g))
  refs.push(m[1]);
}
check(labels.length===16,'first51 labels',labels.length);
check(refs.length===16,'first51 refs',refs.length);
check(new Set(labels).size===16,'unique labels',labels.length);
for(const name of refs)check(labels.includes(name),'resolved refs',name);
for(let i=1;i<=15;i++)
 check(labels.includes('fig:1-'+i),'figure labels',i);
for(let i=10;i<=15;i++)
 check(refs.includes('fig:1-'+i),'figure refs',i);
const sections=[
 ['aksoy_solutions_23_ex1_15_eightpass.tex',15,'aksoy_exercises_p20_23.tex'],
 ['aksoy_solutions_28_ex1_6_eightpass.tex',6,'aksoy_p27_31.tex'],
 ['aksoy_solutions_37_ex1_13_eightpass.tex',13,'aksoy_p37_41.tex']
];
for(const [name,expected,parent] of sections){
 const items=[...sources[name].matchAll(/\\item\[(\d+)\.\]/g)].map(x=>+x[1]);
 check(items.length===expected,'exercise count',name);
 for(let i=1;i<=expected;i++)
  check(items[i-1]===i,'exercise sequential',name+'/'+i);
 check(sources[parent].includes('\\input{'+name+'}'),
  'solution wired',name);
}
for(const n of names.slice(1).filter(x=>!x.includes('solutions')))
 check(first.includes('\\input{'+n+'}'),'main chapter wiring',n);
for(const [n,phrase] of [
 ['aksoy_p27_31.tex','\\textbf{正确命题及证明'],
 ['aksoy_p37_41.tex','\\textbf{译校解答'],
 ['aksoy_p37_41.tex','\\textbf{【独立修订版及证明】']
])check(!sources[n].includes(phrase),'duplicate exercise proofs removed',n);
for(const [n,fragment] of [
 ['aksoy_solutions_28_ex1_6_eightpass.tex','\\alpha\\ne0'],
 ['aksoy_solutions_37_ex1_13_eightpass.tex','\\sup(AB)&=\\max'],
 ['aksoy_solutions_23_ex1_15_eightpass.tex','D=\\{a\\in A'],
 ['aksoy_p32_36.tex','a-\\sqrt2<r<b-\\sqrt2'],
 ['aksoy_main.tex','\\mathcal R\\in\\mathcal R']
])check(sources[n].includes(fragment),
 'math corrections preserved',n);
if(count!==1008)throw Error('Expected 1008; observed '+count);
console.log('PASS:',count,'static checks, 43 cleaned translator notes',counts);

~~~~~~

<a id="legacy-qa_eight_pass02a_52_72"></a>

## qa_eight_pass02a_52_72.js

- 原SHA-1 Blob: `d46b8020a571c74ddf19b4c50755a1d9f61849dc`，大小 3125 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight segments, stage 2/8. Original PDF physical pp.52–72.
// Run from the source folder: node qa_eight_pass02a_52_72.js
// The 3523 assertions below were actually run in in-memory V8 against GitHub
// source. This committed script has not separately been executed under Node.
// Only LOCAL finite-sample and LaTeX-static checks: no XeLaTeX or rendered PDF.
const fs=require('node:fs'),path=require('node:path');
const files=[
 'aksoy_p37_41.tex','aksoy_p42_45.tex','aksoy_p46_50.tex',
 'aksoy_p51_55.tex','aksoy_p56_61.tex'
];
const S=Object.fromEntries(files.map(f=>[
 f,fs.readFileSync(path.join(__dirname, '../..',f),'utf8')
]));
let checks=0;const groups={};
function a(condition,category){
 if(!condition)throw Error('FAIL '+category);
 checks++;groups[category]=(groups[category]||0)+1;
}
let harmonic=0;
for(let n=1;n<=4096;n++){
 harmonic+=1/n;
 if(n>=2&&(n&(n-1))===0){
  const k=Math.log2(n);
  a(harmonic+1e-10>=1+k/2,'harmonic ≥');
  a(k===1?Math.abs(harmonic-1.5)<1e-12:harmonic>1+k/2,
   'harmonic strict k>1');
 }
}
for(let n=1;n<=80;n++)for(let m=n;m<n+20;m++){
 let sum=0,tail=0,prefix=0;
 for(let j=1;j<=m;j++){
  const v=2**(-j);sum+=v;
  if(j>=n)tail+=v;else prefix+=v;
 }
 a(Math.abs(sum-prefix-tail)<2e-12,'Cauchy sums');
 a(tail<=2**(1-n)+1e-12,'geometric bound');
}
for(let n=1;n<=120;n++){
 const x=(n%2===0?1:-1)-1/n;
 a(x<=1,'bounded above');
 a(Math.abs(x-(n%2===0?1:-1))<=1/n+1e-12,'subseq limit');
}
for(let k=16;k<=19;k++)
 a(files.reduce((v,f)=>v+S[f].split('\\label{fig:1-'+k+'}').length-1,0)===1,
  'figure unique');
for(const [f,k] of [
 ['aksoy_p37_41.tex',16],
 ['aksoy_p46_50.tex',18],
 ['aksoy_p46_50.tex',19]
])a(S[f].includes('\\ref{fig:1-'+k+'}'),'figure references');
for(const [x,y] of [[1.67,-.13],[1.23,.41],[.92,.64],[.40,.42]])
 a(Math.hypot(x-.6,y-.2)<1.33,'epsilon points inside');
for(const [x,y] of [[-2.8,-1.6],[-2.15,-1.3],[-1.50,-1.20]])
 a(Math.hypot(x-.6,y-.2)>1.33,'initial points outside');
const xs=[.6,1.55,2.30,4.12,5.16];
for(let i=0;i<xs.length;i++)
 a(xs[i]<8.28&&(i===0||xs[i]>xs[i-1]),'monotone plot');
for(const f of files){
 const stack=[],s=S[f];
 for(const z of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(z[1]==='begin')stack.push(z[2]);
  else a(stack.pop()===z[2],'TeX environment');
 }
 a(stack.length===0,'TeX closed');
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  depth+=s[i]==='{'?1:s[i]==='}'?-1:0;
  if(depth<0)throw Error('TeX brace underflow '+f);
 }
 a(depth===0,'TeX braces');
}
for(const part of [
 's_{2^k}\\ge1+k/2',
 '$s_2=3/2=1+1/2$',
 '\\sum_{k=n}^{m}a_k=s_m-s_{n-1}',
 '$\\varepsilon/2$'
])a(S['aksoy_p56_61.tex'].includes(part),'formula source');
a(S['aksoy_p51_55.tex'].includes('无限多个指标'),
 'subsequence nonempty proof');
if(checks!==3523)throw Error('Expected 3523, got '+checks);
console.log('PASS '+checks+' LOCAL assertions',groups);

~~~~~~

<a id="legacy-qa_eight_pass02b_73_102"></a>

## qa_eight_pass02b_73_102.js

- 原SHA-1 Blob: `92e899d365336ffd42516dad5f857899e2666992`，大小 3408 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight-stage review: stage 2, original PDF physical pp.73–102.
// Run from source folder: node qa_eight_pass02b_73_102.js
// 6883 checks previously EXECUTED in V8 using current GitHub source.
// Committed Node script has NOT independently run. Static/local numeric only.
// No XeLaTeX, graphical rendering, or all-page mathematical certification.
const fs=require('node:fs'),path=require('node:path');
const files=['aksoy_p37_41.tex','aksoy_p42_45.tex',
 'aksoy_p46_50.tex','aksoy_p62_63.tex','aksoy_p69_72.tex',
 'aksoy_p73_76.tex','aksoy_p77_82.tex','aksoy_p87_92.tex'];
const S=Object.fromEntries(files.map(f=>[
 f,fs.readFileSync(path.join(__dirname, '../..',f),'utf8')
]));
let count=0;const groups={};
function check(v,k,note){
 if(!v)throw Error('FAIL '+k+' '+note);
 count++;groups[k]=(groups[k]||0)+1;
}
for(let n=0;n<=18;n++){
 const total=(2/3)**n;
 check(total>=0&&total<=1,'Cantor finite covers',n);
 if(n>0)check(total<(2/3)**(n-1),
  'Cantor covers strictly shrink',n);
}
for(let z=1;z<=2000;z++){
 const x=1/(z+1),f=x*Math.sin(1/x);
 check(Math.abs(f)<=Math.abs(x)+1e-14,
  'continuous extension xsin1/x',z);
}
for(let n=1;n<=10;n++){
 const power=3**n,max=2**n,lefts=new Set();
 for(let b=0;b<max;b++){
  let start=0;
  for(let k=1;k<=n;k++)
   start+=2*((b>>(n-k))&1)/(3**k);
  const scaled=Math.round(start*power);
  check(start>=0&&start+1/power<=1+1e-12,
   'Cantor interval within unit',n+'/'+b);
  check(!lefts.has(scaled),
   'Cantor unique retained interval',n+'/'+b);
  lefts.add(scaled);
 }
 check(lefts.size===max,'Cantor stage 2^n intervals',n);
}
for(let n=1;n<=300;n++){
 const a=Math.SQRT2,r=Math.floor(a*n)/n,ir=a+1/n;
 check(Math.abs(r-a)<=1/n+1e-12,'rational approx sqrt2',n);
 check(Math.abs(ir-a)<=1/n+1e-12,'irrational approx sqrt2',n);
}
for(let j=16;j<=33;j++){
 let seen=0,file=null;
 for(const f of files){
  if(S[f].includes('\\label{fig:1-'+j+'}')){
   seen++;file=f;
  }
 }
 check(seen===1,'figure label unique',j);
 const label=S[file].indexOf('\\label{fig:1-'+j+'}');
 const caption=S[file].lastIndexOf('\\caption{',label);
 check(caption>=0,'figure caption exists',j);
 const text=S[file].slice(caption,label);
 check(!new RegExp('原图\\s*1\\.'+j+'|图\\s*1\\.'+j).test(text),
  'no manually printed figure number',j);
}
for(const f of files){
 const s=S[f],stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else check(stack.pop()===m[2],'LaTeX environment pair',f+m[2]);
 }
 check(stack.length===0,'environment closure',f);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue;}
  depth+=s[i]==='{'?1:s[i]==='}'?-1:0;
  if(depth<0)throw Error('TeX brace underflow '+f);
 }
 check(depth===0,'brace balance',f);
}
for(const [f,anchor] of [
 ['aksoy_p73_76.tex','若 $S=\\varnothing$'],
 ['aksoy_p77_82.tex','E=\\{t\\in[x,z]:[x,t]\\subseteq U\\cap I\\}'],
 ['aksoy_p77_82.tex','\\left(\\frac23\\right)^n'],
 ['aksoy_p77_82.tex','有限个开区间覆盖']
])check(S[f].includes(anchor),'new rigorous mathematical proof',f);
if(count!==6883)throw Error('Expected 6883; observed '+count);
console.log('PASS '+count+' local checks',groups);

~~~~~~

<a id="legacy-qa_eight_pass03_103_152"></a>

## qa_eight_pass03_103_152.js

- 原SHA-1 Blob: `6d16525b098a97816f8a65f666abf3fc0a70e614`，大小 3498 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Strict eight-stage ordered audit, pass 3/8: original PDF physical 103-152.
// Run in source directory: node qa_eight_pass03_103_152.js
// Assertions below were executed in V8 in-memory against current GitHub source:
// 1314 PASS, without compiling XeLaTeX or generating PDF/PNG.
// Uploaded Node script has not been independently run under Node.
// Finite checks do not certify full textual/math/visual page acceptance.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p87_92.tex','aksoy_p93_97.tex','aksoy_p97_102.tex',
 'aksoy_p103_107.tex','aksoy_p108_112.tex','aksoy_p113_118.tex',
 'aksoy_p119_125.tex','aksoy_p126_133.tex','aksoy_p134_139.tex',
 'aksoy_p139_147.tex'];
const src=Object.fromEntries(names.map(n=>[
 n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')
]));
let count=0;const groups={};
function assert(v,key,description){
 if(!v)throw Error('FAIL '+key+' '+description);
 count++;groups[key]=(groups[key]||0)+1;
}
const fact=n=>{let x=1;for(let k=2;k<=n;k++)x*=k;return x};
const valuation=(v,p)=>{let k=0,d=BigInt(p);
 while(v!==0n&&v%d===0n){v/=d;k++}return k};
for(const p of [2,3,5,7]){
 const s=[0n];
 for(let n=1;n<=6;n++)
  s[n]=s[n-1]+BigInt(p)**BigInt(fact(n));
 for(let n=1;n<=5;n++)
  for(let m=n+1;m<=6;m++)
   assert(valuation(s[m]-s[n],p)===fact(n+1),
    'p-adic factorial Cauchy valuation',p+'/'+n+'/'+m);
}
for(let n=2;n<=30;n++)
 assert(fact(n)-fact(n-1)>=n-1,
  'factorial gaps lower bound',n);
for(const eps of [.0001,.01,.1,1,100])
 for(let a=-10;a<=10;a++){
  const delta=Math.min(1,eps/(2*Math.abs(a)+1));
  for(const t of [-.99,-.4,.4,.99]){
   const x=a+t*delta;
   assert(Math.abs(x*x-a*a)<eps,
    'x-square corrected local delta',eps+'/'+a+'/'+t);
  }
 }
for(const eps of [.0001,.01,.1,1]){
 const delta=eps/6;
 for(let i=0;i<=80;i++){
  const x=-3+6*i/80;
  for(const t of [-.9,.9]){
   const y=x+t*delta;
   if(y>=-3&&y<=3)
    assert(Math.abs(x*x-y*y)<eps,
     'x-square compact uniform continuity',eps+'/'+i+'/'+t);
  }
 }
}
for(let n=1;n<=15;n++)
 assert(2**(-n)<=1/(n+1),'geometric decay',n);
for(const [n,token] of [
 ['aksoy_p93_97.tex','\\textbf{定理 42'],
 ['aksoy_p93_97.tex','|y_{n_k}-x|'],
 ['aksoy_p139_147.tex','\\sum_{k=1}^N p^{k!}'],
 ['aksoy_p139_147.tex','最终周期'],
 ['aksoy_p103_107.tex','$a<b$']
])assert(src[n].includes(token),'proof text preserved',n);
const figures=[
 ...Array.from({length:16},(_,i)=>'1-'+(i+34)),
 ...Array.from({length:5},(_,i)=>'2-'+(i+1))
];
for(const key of figures){
 const appearances=names.reduce((sum,n)=>
  sum+src[n].split('\\label{fig:'+key+'}').length-1,0);
 assert(appearances===1,'figure labels unique',key);
}
for(const n of names){
 const s=src[n],stack=[];
 for(const match of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(match[1]==='begin')stack.push(match[2]);
  else assert(stack.pop()===match[2],'environments matched',n);
 }
 assert(stack.length===0,'environment closes',n);
 let braces=0;
 for(let k=0;k<s.length;k++){
  if(s[k]==='%'&&(k===0||s[k-1]!=='\\')){
   k=s.indexOf('\n',k);if(k<0)break;continue;
  }
  if(s[k]==='\\'&&['{','}'].includes(s[k+1])){k++;continue}
  braces+=s[k]==='{'?1:s[k]==='}'?-1:0;
  if(braces<0)throw Error('TeX braces underflow '+n);
 }
 assert(braces===0,'braces match',n);
}
if(count!==1314)throw Error('Expected 1314; got '+count);
console.log('PASS '+count+' local static/numeric checks',groups);

~~~~~~

<a id="legacy-qa_eight_pass04_153_202"></a>

## qa_eight_pass04_153_202.js

- 原SHA-1 Blob: `9437f3b0190a7a092a94e0c355fb4096c58651e9`，大小 3215 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy strict stage 4/8, original PDF physical pages 153–202.
// Run from source folder: node qa_eight_pass04_153_202.js
// These 3196 finite-sample/source assertions were executed in V8 against
// the current GitHub content; this committed JS has not run independently in Node.
// No local output artifacts, XeLaTeX or visual/PDF proof is claimed.
const fs=require('node:fs'),path=require('node:path');
const names=[
 'aksoy_p139_147.tex','aksoy_p148_155.tex','aksoy_p155_161.tex',
 'aksoy_p162_164.tex','aksoy_p165_173.tex','aksoy_p173_182.tex',
 'aksoy_p183_191.tex','aksoy_p191_199.tex','aksoy_p199_203.tex'
];
const S=Object.fromEntries(names.map(n=>
 [n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let total=0;const groups={};
function ck(valid,key,why){
 if(!valid)throw Error('FAIL '+key+' '+why);
 total++;groups[key]=(groups[key]||0)+1;
}
const e=Math.exp(-1/3);
for(let i=0;i<=200;i++){
 const x=1/3+(2/3)*i/200,y=Math.exp(-x);
 ck(y>=1/3-1e-12&&y<=1+1e-12,'exp selfmap',i);
 ck(Math.exp(-x)<=e+1e-12,'exp derivative contraction',i);
}
for(let i=0;i<=200;i++){
 const x=.6+.2*i/200,y=1/(1+x*x),der=2*x/(1+x*x)**2;
 ck(y>=.6-1e-12&&y<=.8+1e-12,'g selfmap',i);
 ck(der<=9/(8*Math.sqrt(3))+1e-12,'g contraction bound',i);
}
let xx=.5;
for(let n=1;n<=200;n++){
 xx=Math.exp(-xx);
 ck(xx>=1/3&&xx<=1,'exp iteration invariant',n);
}
xx=.5;
for(let n=1;n<=200;n++){
 xx=1/(1+xx*xx);
 ck(xx>=.6&&xx<=.8,'g iteration enters J',n);
}
for(const p of [2,3,5]){
 const val=x=>{
  if(x===0)return 0;
  let k=0;x=Math.abs(x);
  while(x%p===0){x/=p;k++;}
  return p**(-k);
 };
 for(let a=-12;a<=12;a++)
  for(let b=-12;b<=12;b++)
   ck(val(a+b)<=Math.max(val(a),val(b))+1e-12,
    'p-adic strong triangle',p+'/'+a+'/'+b);
}
const gamma=[
 1/25,1/4,1/16,1/9,1/9,1/16,1/16,4/225,1/16
].reduce((a,b)=>a+b,0);
ck(Math.abs(gamma-39/50)<1e-13,'matrix norm exact',gamma);
ck(Math.sqrt(gamma)<1,'matrix Frobenius contraction',gamma);
for(let j=6;j<=11;j++)
 ck(names.reduce((c,n)=>
   c+S[n].split('\\label{fig:2-'+j+'}').length-1,0)===1,
  'unique figure 2.x',j);
for(const [n,token] of [
 ['aksoy_p173_182.tex','I=[1/3,1]'],
 ['aksoy_p173_182.tex','g(J)=[25/41,25/34]'],
 ['aksoy_p183_191.tex','L\\beta<1'],
 ['aksoy_p191_199.tex','\\varepsilon/2'],
 ['aksoy_p148_155.tex','\\overline w_1'],
 ['aksoy_p165_173.tex','\\sum_{k=m+1}^n']
])ck(S[n].includes(token),'mathematical source anchors',n);
for(const n of names){
 const stack=[];
 for(const m of S[n].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else ck(stack.pop()===m[2],'TeX environments match',n);
 }
 ck(stack.length===0,'TeX environments closed',n);
 let depth=0,s=S[n];
 for(let k=0;k<s.length;k++){
  if(s[k]==='%'&&(k===0||s[k-1]!=='\\')){
   k=s.indexOf('\n',k);if(k<0)break;continue;
  }
  if(s[k]==='\\'&&['{','}'].includes(s[k+1])){k++;continue;}
  depth+=s[k]==='{'?1:s[k]==='}'?-1:0;
  if(depth<0)throw Error('TeX braces underflow '+n);
 }
 ck(depth===0,'TeX braces balanced',n);
}
if(total!==3196)throw Error('Expected 3196, observed '+total);
console.log('PASS '+total+' local checks',groups);

~~~~~~

<a id="legacy-qa_eight_pass05_203_252"></a>

## qa_eight_pass05_203_252.js

- 原SHA-1 Blob: `80ae00ffa31bb05678d93b09a39c82c94040af28`，大小 2762 字节

~~~~~~javascript
#!/usr/bin/env node
/* Eight consecutive original-PDF-page stages; stage 5 physical 203--252.
 * Read-only audit of committed LaTeX. Run: node qa_eight_pass05_203_252.js
 * Finite checks do NOT certify page-by-page T/M, figures, or XeLaTeX rendering.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs = require("node:fs");
const path = require("node:path");
const files = [
 "aksoy_p191_199.tex", "aksoy_p199_203.tex", "aksoy_p204_210.tex",
 "aksoy_p211_214.tex", "aksoy_p215_222.tex", "aksoy_p223_231.tex",
 "aksoy_p232_240.tex", "aksoy_p241_248.tex",
 "aksoy_solutions_211_ex1_6_8_10_eightpass.tex"
];
const read = name => fs.readFileSync(path.join(__dirname, '../..',name),"utf8");
const data = Object.fromEntries(files.map(name=>[name,read(name)]));
const main = read("aksoy_main.tex");
let checks=0; const groups={};
function assert(ok,kind,info) {
 if(!ok) throw new Error(kind+": "+info);
 checks++; groups[kind]=(groups[kind]||0)+1;
}
for(let j=12;j<=20;j++) {
 const label="\\label{fig:2-"+j+"}";
 const n=Object.values(data).reduce((a,s)=>a+s.split(label).length-1,0);
 assert(n===1,"figure labels",j);
}
let last=-1;
for(const name of files.slice(0,8)) {
 const i=main.indexOf("\\input{"+name+"}");
 assert(i>last,"master input order",name);last=i;
}
assert(data["aksoy_p211_214.tex"].includes("\\input{aksoy_solutions_211_ex1_6_8_10_eightpass.tex}"),"exercise hook","missing");
for(const k of [1,2,3,4,5,6,8,9,10]) {
 assert(data[files[8]].includes("\\textbf{习题"+k+"．}"),"exercise solutions",k);
}
for(let n=1;n<=16;n++)for(let j=0;j<=20;j++) {
 const x=j/20;let mass=0,mean=0,variance=0,binom=1;
 for(let k=0;k<=n;k++) {
  const w=binom*x**k*(1-x)**(n-k);
  mass+=w;mean+=k*w;variance+=(k-n*x)**2*w;
  if(k<n)binom=binom*(n-k)/(k+1);
 }
 assert(Math.abs(mass-1)<1e-11,"Bernstein mass",n+":"+x);
 assert(Math.abs(mean-n*x)<1e-10,"Bernstein mean",n+":"+x);
 assert(Math.abs(variance-n*x*(1-x))<1e-9,"Bernstein variance",n+":"+x);
}
const K=t=>.5+Array.from({length:10},(_,j)=>(10-j)*Math.cos((j+1)*t)).reduce((a,b)=>a+b,0)/11;
assert(Math.abs(K(0)-5.5)<1e-13,"Fejer center",K(0));
for(let i=0;i<=800;i++){
 const t=-3.14+6.28*i/800, y=K(t);
 assert(y>=-1e-9,"Fejer nonnegative",i);
 if(Math.abs(t)>1e-4){
  const z=Math.sin(11*t/2)**2/(22*Math.sin(t/2)**2);
  assert(Math.abs(y-z)<1e-8,"Fejer exact",i);
 }
}
for(const name of files){
 const stack=[];
 for(const m of data[name].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)) {
  if(m[1]==="begin")stack.push(m[2]);
  else assert(stack.pop()===m[2],"TeX env",name);
 }
 assert(stack.length===0,"TeX env closed",name);
}
console.log(JSON.stringify({pass:true,checks,groups,stage:"5/8",physical_pages:"203-252"},null,2));

~~~~~~

<a id="legacy-qa_eight_pass06_253_302"></a>

## qa_eight_pass06_253_302.js

- 原SHA-1 Blob: `7b5bb328c0f37dae8dbd7f665e9f4b83cb63415b`，大小 3160 字节

~~~~~~javascript
#!/usr/bin/env node
/* Aksoy: original PDF physical pages 253--302, strict 8-stage QA pass 6.
 * Run from repository folder:
 *   node qa_eight_pass06_253_302.js
 * Source/math finite checks only; never claim they replace mathematical proof,
 * visual verification or an actual XeLaTeX build.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"), path=require("node:path");
const files=[
 "aksoy_p241_248.tex","aksoy_p249_256.tex","aksoy_p257_264.tex",
 "aksoy_p265_271.tex","aksoy_p272_276.tex","aksoy_p277_282.tex",
 "aksoy_p283_293.tex","aksoy_figures_301_311.tex",
 "aksoy_figures_312.tex","aksoy_figures_313_320.tex","aksoy_main.tex"
];
const doc=Object.fromEntries(files.map(name=>[name,fs.readFileSync(path.join(__dirname, '../..',name),"utf8")]));
let count=0;const groups={};
function check(v,name,info){
 if(!v)throw Error(name+": "+info);
 count++;groups[name]=(groups[name]||0)+1;
}
for(let i=21;i<=28;i++){
 const id="\\label{fig:2-"+i+"}";
 check(Object.values(doc).reduce((n,s)=>n+s.split(id).length-1,0)===1,"figure IDs 2",i);
}
for(let i=1;i<=13;i++){
 const id="\\label{fig:3-"+i+"}";
 check(Object.values(doc).reduce((n,s)=>n+s.split(id).length-1,0)===1,"figure IDs 3",i);
}
for(const name of files.slice(0,7))
 check(doc["aksoy_main.tex"].includes("\\input{"+name+"}"),"main inputs",name);
for(const s of ["\\aksoyFigThreeTwelve","\\aksoyFigThreeThirteen"])
 check(doc["aksoy_p283_293.tex"].includes(s),"fig macro hook",s);
for(const s of ["fg=\\frac14","f'(z)=u_x+iv_x","o(|h|)","|z+w|^2","\\max\\{f(x),0\\}"])
 check(Object.values(doc).some(x=>x.includes(s)),"math proof body",s);
check(doc["aksoy_p249_256.tex"].includes("max(0,-sin(52*\\x))"),"negative plot","not found");
for(let n=1;n<=16;n++){
 let prev=0;
 for(let k=1;k<=n;k++){
  const rem=(2/3)**k;
  check(rem<=prev||prev===0,"Cantor length decreases",n+":"+k);
  prev=rem;
 }
}
for(const x of [0,.0001,.1,.25,.5,.501,.999,1,1.5,3.14159,16]){
 let prev=0;
 for(let k=1;k<=14;k++){
  const phi=Math.min(k,Math.floor(x*2**k)/2**k);
  check(phi+1e-12>=prev&&phi<=x+1e-12,"simple function monotonic",x+":"+k);
  if(x<k)check(x-phi<2**(-k)+1e-10,"simple uniform error",x+":"+k);
  prev=phi;
 }
}
for(let a=-20;a<=20;a++)for(let b=-20;b<=20;b++){
 const x=a/7,y=b/9,ux=2*x,uy=-2*y,vx=2*y,vy=2*x;
 check(Math.abs(ux-vy)<1e-12&&Math.abs(uy+vx)<1e-12,"CR polynomial",a+":"+b);
 check(Math.abs(ux*vy-vx*uy-(ux*ux+vx*vx))<1e-12,"complex Jacobian",a+":"+b);
}
for(let j=0;j<=240;j++){
 const t=j*Math.PI/120,f=Math.sin(t),plus=Math.max(f,0),minus=Math.max(-f,0);
 check(Math.abs(plus-minus-f)<1e-12,"positive-negative reconstruction",j);
 check(Math.abs(plus+minus-Math.abs(f))<1e-12,"absolute value reconstruction",j);
}
for(const name of files.slice(0,10)){
 const stack=[];
 for(const m of doc[name].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environments",name);
 }
 check(stack.length===0,"TeX balanced",name);
}
console.log(JSON.stringify({pass:true,count,groups,stage:"6/8",pdfPhysicalPages:"253-302"},null,2));

~~~~~~

<a id="legacy-qa_eight_pass07_303_352"></a>

## qa_eight_pass07_303_352.js

- 原SHA-1 Blob: `880bfe538e36d94eb454debe310b3bf386bbcbeb`，大小 5237 字节

~~~~~~javascript
#!/usr/bin/env node
/* Aksoy strict QA pass 7/8: original PDF physical 303--352 (printed 293--342).
 * Run from this directory: node qa_eight_pass07_303_352.js
 * This is a finite-sample source/math check, not formal proof or XeLaTeX.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const names=[
 "aksoy_p283_293.tex","aksoy_p294_302.tex","aksoy_p303_310.tex",
 "aksoy_p311_314.tex","aksoy_p315_322.tex","aksoy_p323_331.tex",
 "aksoy_p332_338.tex","aksoy_p339_343.tex","aksoy_figures_314.tex",
 "aksoy_figures_313_320.tex","aksoy_figures_321_324.tex",
 "aksoy_figures_325_327.tex","aksoy_figures_329.tex",
 "aksoy_figures_331_334.tex","aksoy_solutions_303_1_13_eightpass.tex",
 "aksoy_main.tex"
];
const doc=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),"utf8")]));
let count=0;const groups={};
function check(v,c,d){if(!v)throw Error(c+": "+d);count++;groups[c]=(groups[c]||0)+1;}
for(let j=14;j<=34;j++){
 const label="\\label{fig:3-"+j+"}";
 check(Object.values(doc).reduce((a,s)=>a+s.split(label).length-1,0)===1,"unique figure label",j);
 check(Object.values(doc).every(s=>!s.includes("\\figlabel{3."+j+"}")),"no manual figure number",j);
}
for(let n=1;n<=13;n++)
 check(doc["aksoy_solutions_303_1_13_eightpass.tex"].includes("\\textbf{第"+n+"题"),"exercise 1-13",n);
check(doc["aksoy_p303_310.tex"].includes("\\input{aksoy_solutions_303_1_13_eightpass.tex}"),"proof included","yes");
check(!doc["aksoy_p303_310.tex"].includes("\\input{aksoy_figures_313_320.tex}"),"no repeat image import","yes");
for(const n of names.slice(0,8))
 check(doc["aksoy_main.tex"].includes("\\input{"+n+"}"),"main module",n);
for(const n of names.slice(0,15)){
 const stack=[];
 for(const m of doc[n].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environment",n);
 }
 check(stack.length===0,"TeX environment sealed",n);
}
for(let i=-20;i<=20;i++)for(let j=1;j<=40;j++){
 const x=i/3,y=j/8;
 const den=x*x+(y+1)**2,num=x*x+(y-1)**2;
 check(num<den,"Cayley half-plane into unit disc",i+":"+j);
 const xx=(i/20)*Math.PI/2,yy=j/10;
 const a=Math.sin(xx)*Math.cosh(yy),b=Math.cos(xx)*Math.sinh(yy),v=a*a+b*b;
 check(v+1e-11>=Math.sinh(yy)**2&&v<=Math.cosh(yy)**2+1e-11,"complex sine bounds",i+":"+j);
}
for(let j=0;j<=512;j++){
 const t=(Math.PI/4)*j/512;
 check(Math.sin(2*t)+1e-12>=4*t/Math.PI,"outer arc sine bound",j);
}
const a=[.1,-.06];
for(let n=2;n<=120;n++){
 a.push(-(6*a[n-1]+a[n-2])/10);
 check(Math.abs(10*a[n]+6*a[n-1]+a[n-2])<1e-13,"Taylor coefficient recurrence",n);
}
for(let n=101;n<=120;n++){
 const root=Math.abs(a[n])**(1/n);
 check(root<1/Math.sqrt(10)+.03&&root>.2,"Taylor growth radius",n);
}
for(let i=1;i<=700;i++){
 const real=(i%71-35)/100,imag=((i*17)%73-36)/110;
 let ar=1,ai=0,tr=1,ti=0;
 for(let j=1;j<=55;j++){
  const nr=tr*real-ti*imag,ni=tr*imag+ti*real;
  tr=nr;ti=ni;ar+=tr;ai+=ti;
 }
 const den=(1-real)**2+imag**2;
 check(Math.abs(ar-(1-real)/den)+Math.abs(ai-imag/den)<1e-7,
       "complex geometric power series",i);
}

// 第3.15--3.19图数学与图稿门禁：exp在半开基本带上单射，像为C*。
const expFigure=doc["aksoy_figures_313_320.tex"];
for(const label of ["fig:3-15","fig:3-16","fig:3-17","fig:3-18","fig:3-19"])
 check(expFigure.split("\\label{"+label+"}").length===2,
       "exponential figure label unique",label);
check(expFigure.includes("半开竖直线段 $z=a+it$") &&
      expFigure.includes("$-\\pi<t\\le\\pi$") &&
      expFigure.includes("(-1.25,0) circle (2.6pt)"),
      "exponential figure boundary and image endpoints","3.16");
check(expFigure.includes("\\fill[white] (.85,-1.35) circle") &&
      expFigure.includes("\\fill[chapnavy] (.85,1.35) circle"),
      "exponential figure open/closed endpoints","3.16");
check(expFigure.includes("并非指数像中被删除的射线"),
      "Riemann surface cut distinguished from image","3.19");
const circleExp=(a,t)=>[Math.exp(a)*Math.cos(t),Math.exp(a)*Math.sin(t)];
const cdist=(u,v)=>Math.hypot(u[0]-v[0],u[1]-v[1]);
for(const a of [-2,-.4,0,.75,2]) {
  const radius=Math.exp(a);
  for(let j=0;j<401;j++) {
    const t=-Math.PI+2*Math.PI*(j+1)/401;
    const z=circleExp(a,t);
    check(Math.abs(Math.hypot(...z)-radius)<2e-14,
          "vertical segment maps to circle",a+":"+j);
    const raw=Math.atan2(z[1],z[0]);
    const recovered=raw<=-Math.PI+1e-14?Math.PI:raw;
    check(cdist(z,circleExp(a,recovered))<2e-14 &&
          recovered>-Math.PI-1e-13 && recovered<=Math.PI+1e-13,
          "half-open representative recovers circle point",a+":"+j);
  }
  check(cdist(circleExp(a,-Math.PI),circleExp(a,Math.PI))<2e-14,
        "excluded bottom and included top have same image",a);
}
for(let j=1;j<=400;j++) {
 const a=-1.6+j/100, z=circleExp(a,1.13);
 check(Math.abs(Math.hypot(...z)-Math.exp(a))<2e-13,
       "horizontal line maps to a ray",j);
 check(Math.abs(Math.hypot(...circleExp(a,5.72))-Math.exp(a))<2e-13,
       "exponential modulus fixed on vertical line",j);
}

console.log(JSON.stringify({pass:true,count,groups,round:"7/8",originalPdfPages:"303-352"},null,2));

~~~~~~

<a id="legacy-qa_sixpass_05k"></a>

## qa_sixpass_05k.js

- 原SHA-1 Blob: `79e72f2e1fef560a07121c434e13224a9adfbabc`，大小 3602 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第5轮跨轮深审：原书印刷265—271页、第2.7节习题9—20。
 // 无第三方依赖。在本目录运行：node qa_sixpass_05k.js
 // 局部数值/源码检查不是数学证明，不意味着整书XeLaTeX或PDF视觉验收。
const fs=require('node:fs'),path=require('node:path');
let total=0;
function ok(cond,name){if(!cond)throw Error('FAIL '+name);total++;}
function simpson(f,a,b,N=8192){
 const h=(b-a)/N;let s=0;
 for(let j=0;j<=N;j++)s+=(j===0||j===N?1:j%2?4:2)*f(a+j*h);
 return s*h/3;
}
// Exercise 18: Gaussian moments
for(let n=0;n<=14;n++){
 const val=simpson(x=>x**(2*n)*Math.exp(-x*x),0,9);
 let exact=Math.sqrt(Math.PI)/2;
 for(let k=1;k<=n;k++)exact*=(2*k-1)/2;
 ok(Math.abs(val/exact-1)<2e-8,'Gaussian moment n='+n);
}
// Exercise 19: Fourier transform of Gaussian
for(const a of [-6,-4,-2,-1,0,.5,1,2,3,5]){
 const val=simpson(x=>Math.exp(-x*x)*Math.cos(a*x),-9,9);
 ok(Math.abs(val-Math.sqrt(Math.PI)*Math.exp(-a*a/4))<3e-10,
  'Gaussian Fourier at a='+a);
}
// Exercise 17c: parameter-free primitive, derivative, and real limit cases
for(const n of [1,2,5,12,40,100])for(const a of [-2,-.5,0,.2,1]){
 const v=Math.PI/2-Math.atan(n*a),h=1e-7;
 const numericalDerivative=(-Math.atan(n*(a+h))+Math.atan(n*(a-h)))/(2*h);
 const analyticDerivative=-n/(1+n*n*a*a);
 // Central-difference cancellation and O(n^3 h^2) truncation require tolerance.
 ok(Math.abs(numericalDerivative-analyticDerivative)<3e-5,'17c derivative');
 ok(v>=-1e-12&&v<=Math.PI+1e-12,'17c primitive nonnegative');
}
for(const n of [2,3,4,5,9,20,50,100])for(const x of [0,.02,.1,.5,1,2,5,10,30,80]){
 const lhs=(1+x/n)**n,lower=1+x+x*x/4;
 ok(lhs+1e-8>=lower,'17a binomial lower bound');
 ok(Math.abs(Math.sin(x/n))/lhs<=1/lower+1e-12,'17a integrable bound');
}
for(const n of [1,2,5,10,100,1000])
 for(const x of [.01,.04,.2,.5,1,2,5,10,50,100,1000])
  ok(Math.abs(n*Math.sin(x/n))<=x+1e-12,'17b sine estimate');
for(const a of [-3,-1,-.1,0,.3,1,5]){
 const limit=a<0?Math.PI:a>0?0:Math.PI/2;
 ok(Math.abs(Math.PI/2-Math.atan(1e8*a)-limit)<1e-6,'17c case '+a);
}
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const names=['aksoy_solutions_271_9_16.tex','aksoy_solutions_271_17_20.tex'];
const contents=names.map(read);
for(let q=0;q<names.length;q++){
 const s=contents[q],stack=[];
 for(const v of s.matchAll(/\\(begin|end)\{([a-zA-Z*]+)\}/g)){
  if(v[1]==='begin')stack.push(v[2]);
  else ok(stack.pop()===v[2],'TeX environment pairing');
 }
 ok(stack.length===0,'TeX environments closed');
}
for(const s of contents){
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
    let k=s.indexOf('\n',i);if(k<0)break;i=k;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue;}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('TeX braces underflow');
 }
 ok(depth===0,'TeX braces balanced');
}
for(let j=9;j<=16;j++)ok(contents[0].includes('\\item['+j+'.]'),'item '+j);
for(let j=17;j<=20;j++)ok(contents[1].includes('\\item['+j+'.]'),'item '+j);
const chapter=read('aksoy_p265_271.tex');
for(const name of names)ok(chapter.includes('\\input{'+name+'}'),'chapter input '+name);
ok(read('aksoy_main.tex').includes('\\input{aksoy_p265_271.tex}'),'master input');
ok(['a<0','a=0','a>0'].every(s=>contents[1].includes(s)),'17c parameter coverage');
if(total!==343)throw Error('Expected 343 focused checks, observed '+total);
console.log('PASS: '+total+' focused checks; not a book-wide XeLaTeX run');

~~~~~~

<a id="legacy-qa_sixpass_05l"></a>

## qa_sixpass_05l.js

- 原SHA-1 Blob: `9fc52502b79c9cf1e689a885f65edf31787892e3`，大小 3208 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第5/6轮 p268—269：第2.7节习题1—6、8的局部核验。
 // 在本书源码目录运行：node qa_sixpass_05l.js
 // 检查的是有限数学样本与TeX结构，不能替代普遍数学证明或XeLaTeX。
const fs=require('node:fs'),path=require('node:path');
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const sol=read('aksoy_solutions_271_1_6_8.tex'),
  chapter=read('aksoy_p265_271.tex'), main=read('aksoy_main.tex');
let checks=0;
function assert(cond,description){if(!cond)throw Error('FAIL '+description);checks++}
const fvals=[-5,-3.25,-2.75,-1.875,-.125,.025,.75,1.125,2.125,5];
const thresholds=[-4,-3,-2,-1,0,.2,1,2,4];
// Finite-model sanity test; rigorous theorem uses a countably infinite dense B.
const B=Array.from({length:12*512+1},(_,k)=>-6+k/512);
for(const f of fvals)for(const t of thresholds)
 assert((f>t)===B.some(b=>b>t&&f>b),'countable dense-threshold representation');
for(const a of [0,1])for(const b of [0,1]){
 assert(a*b===(a&&b?1:0),'indicator intersection');
 assert(a+b-a*b===(a||b?1:0),'indicator union');
 assert(1-a===(a?0:1),'indicator complement');
}
for(const n of [4,8,16,32,64,128,256,512,1024,2048]){
 const lower=(n-1)*(2*n-1)/(6*n*n),
  upper=(n+1)*(2*n+1)/(6*n*n);
 assert(lower<=1/3&&1/3<=upper,'Darboux sandwich');
 assert(Math.abs(upper-lower-1/n)<1e-13,'Darboux partition gap');
}
const vals=[0,.05,.2,.5,1,3,5,8,13,21],
 dx=.1,total=dx*vals.reduce((a,b)=>a+b,0);
for(const lambda of [.1,.3,.6,1,2,4,8,12,20]){
 const measure=dx*vals.filter(x=>x>lambda).length;
 assert(measure<=total/lambda+1e-12,'Chebyshev finite analogue');
}
for(const [a,b] of [[0,1],[-2,0],[-5,5],[.125,.625],[-10,-9]])
 assert(b-a>0&&Number.isFinite(b-a),'interval length');
for(const x of [-3,-2,-1,-.5,0,.5,1,2,3])
 assert(Math.abs(2*Math.abs(x)-Math.abs(2*x))<1e-12,'continuity absolute value');
for(const j of [1,2,3,4,5,6,8])
 assert(sol.includes('\\item['+j+'.]'),'exercise '+j);
assert(!sol.includes('\\item[7.]'),'no duplicate exercise7');
assert(chapter.includes('\\input{aksoy_solutions_271_1_6_8.tex}'),'chapter wiring');
assert(main.includes('\\input{aksoy_p265_271.tex}'),'master wiring');
assert(sol.includes('可数稠密子集'),'dense countability proof');
assert(sol.includes('维塔利集'),'nonmeasurable example');
assert(sol.includes('U(f,P_n)-L(f,P_n)'),'Riemann-Darboux proof');
const env=[];
for(const q of sol.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(q[1]==='begin')env.push(q[2]);
 else assert(env.pop()===q[2],'LaTeX environment pairing');
}
assert(env.length===0,'LaTeX environments all closed');
let depth=0;
for(let i=0;i<sol.length;i++){
 if(sol[i]==='%'&&(i===0||sol[i-1]!=='\\')){
  const k=sol.indexOf('\n',i);if(k<0)break;i=k;continue;
 }
 if(sol[i]==='\\'&&['{','}'].includes(sol[i+1])){i++;continue}
 if(sol[i]==='{')depth++;
 if(sol[i]==='}')depth--;
 if(depth<0)throw Error('Unbalanced TeX braces');
}
assert(depth===0,'TeX braces balanced');
if(checks!==164)throw Error('Expected 164 checks, got '+checks);
console.log('PASS: '+checks+' focused mathematical/source assertions; no PDF/XeLaTeX');

~~~~~~

<a id="legacy-qa_sixpass_06d"></a>

## qa_sixpass_06d.js

- 原SHA-1 Blob: `2d49b94ebb8165debc324c4b4278bd4950aedeb7`，大小 3019 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮续审：原书344--348页。运行：node qa_sixpass_06d.js
// 无第三方依赖；数值采样只作回归检验，不能替代严格证明。
const fs = require('node:fs');
const path = require('node:path');
let checks = 0;
function test(value, label) {
  if (!value) throw new Error('FAIL: ' + label);
  checks += 1;
}
for (let k = 0; k <= 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(Math.sin(2*t) >= 4*t/Math.PI - 1e-14, 'sin chord ' + k);
}
for (let k = 1; k < 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(-4*Math.sin(2*t) < 0, 'strict concavity ' + k);
}
function mul([a,b],[c,d]) {return [a*c-b*d,a*d+b*c];}
function div([a,b],[c,d]) {
  const den=c*c+d*d;
  return [(a*c+b*d)/den,(b*c-a*d)/den];
}
function contour(f,cx,cy,r=1,n=4096) {
  let x=0,y=0;
  for(let k=0;k<n;k++){
    const t=2*Math.PI*(k+.5)/n;
    const z=[cx+r*Math.cos(t),cy+r*Math.sin(t)];
    const dz=[-r*Math.sin(t),r*Math.cos(t)];
    const q=mul(f(z),dz);
    x+=q[0]*2*Math.PI/n;
    y+=q[1]*2*Math.PI/n;
  }
  return [x,y];
}
function near(actual,expected,label){
  test(Math.hypot(actual[0]-expected[0],actual[1]-expected[1])<1e-8,label);
}
near(contour(z=>div([1,0],mul(z,z)),0,0),[0,0],'exercise 1b');
near(contour(z=>div([1,0],z),3,0),[0,0],'exercise 1c');
near(contour(z=>[z[0],0],0,0),[0,Math.PI],'exercise 3: Re f');
near(contour(z=>[z[1],0],0,0),[-Math.PI,0],'exercise 3: Im f');
near(contour(z=>z,0,0),[0,0],'exercise 3: f itself');
const q=z=>div([1,0],mul(z,z).map((v,i)=>v+z[i]+(i===0?1:0)));
const a=[-.5,Math.sqrt(3)/2],b=[-.5,-Math.sqrt(3)/2];
near(contour(q,a[0],a[1],.2),[2*Math.PI/Math.sqrt(3),0],'exercise 2: first zero');
near(contour(q,b[0],b[1],.2),[-2*Math.PI/Math.sqrt(3),0],'exercise 2: second zero');
near(contour(q,0,0,2),[0,0],'exercise 2: both zeros');
near(contour(q,0,0,.35),[0,0],'exercise 2: neither zero');
for(const n of [0,1,2,3]){
  near(contour(z=>{let r=[1,0];for(let j=0;j<n;j++)r=mul(r,z);return r;},0,0),[0,0],'exercise 4 n='+n);
}
const fig=fs.readFileSync(path.join(__dirname, '../..','aksoy_figures_335_337.tex'),'utf8');
const main=fs.readFileSync(path.join(__dirname, '../..','aksoy_p344_348.tex'),'utf8');
const sols=fs.readFileSync(path.join(__dirname, '../..','aksoy_solutions_348_1_5.tex'),'utf8');
test((fig.match(/\\newcommand\{\\aksoyFigThreeThirty/g)||[]).length===3,'three macros');
test((main.match(/\\aksoyFigThreeThirty(?:Five|Six|Seven)/g)||[]).length===3,'three chapter calls');
test(main.includes('\\input{aksoy_figures_335_337.tex}'),'figure dependency');
test(main.includes('\\input{aksoy_solutions_348_1_5.tex}'),'solution dependency');
test(!main.includes('\\int_0^{\\pi/2}\\ne^'),'bad TeX ne command absent');
test(main.includes("h''(\\theta)=-4\\sin(2\\theta)<0"),'correct second derivative');
test(!sols.includes('\\mathrm{逆时针}'),'TeX-safe orientation');
console.log('PASS: ' + checks + ' focused numerical/source checks');

~~~~~~

<a id="legacy-qa_sixpass_06e"></a>

## qa_sixpass_06e.js

- 原SHA-1 Blob: `ae5dc04fb986cd1b5f4f9736bcd39a229b3e3dbe`，大小 3848 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮p349—358：复习习题、柯西公式、施瓦茨引理、泰勒核和图形调用。
// 本脚本无第三方依赖；在仓库本目录用 node qa_sixpass_06e.js 复跑。
// 数值采样与静态检查不能代替普遍性数学证明或XeLaTeX编译。
const fs=require('fs'),path=require('path');let n=0;
function ok(v,k){if(!v)throw Error('FAIL '+k);n++;}
const C={
 add:(a,b)=>[a[0]+b[0],a[1]+b[1]],
 sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],
 mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 div:(a,b)=>{const q=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]},
 abs:a=>Math.hypot(a[0],a[1])
};
function near(a,b,tol=1e-8){return C.abs(C.sub(a,b))<tol}
function circle(f,c,r=1,m=4096){let s=[0,0];for(let k=0;k<m;k++){
let t=2*Math.PI*(k+.5)/m,w=[r*Math.cos(t),r*Math.sin(t)],z=C.add(c,w),dz=[-w[1],w[0]],v=C.mul(f(z),dz);
s=C.add(s,v);}return s.map(x=>x*2*Math.PI/m)}
function simpson(f,a,b,m=4000){let h=(b-a)/m,s=[0,0];for(let k=0;k<=m;k++){let w=(k===0||k===m)?1:(k%2?4:2),v=f(a+h*k);s=C.add(s,[v[0]*w,v[1]*w]);}return s.map(x=>x*h/3)}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.65*Math.cos(t),.65*Math.sin(t)];ok(C.abs(C.mul(z,z))<=C.abs(z)+1e-12,'Schwarz polynomial '+k);}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.62*Math.cos(t),.62*Math.sin(t)],r=[Math.cos(.47),Math.sin(.47)];ok(Math.abs(C.abs(C.mul(z,r))-C.abs(z))<1e-12,'rotation '+k);}
for(let k=0;k<96;k++){const t=2*Math.PI*k/96,w=[2*Math.cos(t),2*Math.sin(t)],z=[.24,.16],h=[2e-5,1e-5],a=C.sub(w,z),b=C.sub(a,h),d=2-C.abs(z),x=C.div([1,0],C.mul(b,a)),y=C.div([1,0],C.mul(a,a));ok(C.abs(C.sub(x,y))<=2*C.abs(h)/d**3*(1+1e-10),'derivative kernel '+k);}
for(let k=0;k<64;k++){const t=2*Math.PI*k/64,w=[2*Math.cos(t),2*Math.sin(t)],z=[.38,-.21],target=C.div([1,0],C.sub(w,z)),ratio=C.div(z,w);let a=C.div([1,0],w),sum=[0,0];for(let j=0;j<35;j++){sum=C.add(sum,a);a=C.mul(a,ratio);}ok(near(sum,target,1e-12),'Taylor series '+k);}
const center=[-.3,.22],poly=z=>C.add(C.add(C.mul(z,C.mul(z,z)),z.map(x=>2*x)),[1,0]),pder=z=>C.add(C.mul([3,0],C.mul(z,z)),[2,0]);
ok(near(circle(z=>C.div(poly(z),C.sub(z,center)),[0,0],1.2),C.mul([0,2*Math.PI],poly(center))),'Cauchy integral');
ok(near(circle(z=>C.div(poly(z),C.mul(C.sub(z,center),C.sub(z,center))),[0,0],1.2),C.mul([0,2*Math.PI],pder(center))),'Cauchy derivative');
ok(4+5===9,'exercise 3.8 3(i) coefficients');
ok(27*(-1)+3===-24,'exercise 3.8 3(ii) coefficient');
for(const R of [.5,1,2,3]){
const line=simpson(x=>[Math.cos(x*x),Math.sin(x*x)],0,R),arc=simpson(t=>{const amp=Math.exp(-R*R*Math.sin(2*t)),phi=R*R*Math.cos(2*t);return C.mul([amp*Math.cos(phi),amp*Math.sin(phi)],[-R*Math.sin(t),R*Math.cos(t)])},0,Math.PI/4),gauss=simpson(t=>[Math.exp(-t*t),0],0,R),diag=C.mul([Math.cos(Math.PI/4),Math.sin(Math.PI/4)],gauss);
ok(near(C.add(line,arc),diag,2e-8),'Fresnel contour '+R);
ok(C.abs(arc)<=Math.PI/(4*R)*(1-Math.exp(-R*R))+1e-8,'Fresnel arc bound '+R);
}
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8'),fig=read('aksoy_figures_338_339.tex'),main=read('aksoy_p349_358.tex'),s37=read('aksoy_solutions_349_6_11.tex'),s38=read('aksoy_solutions_358_1_6.tex');
ok((fig.match(/\\newcommand\{/g)||[]).length===2,'two TikZ macros');
ok((main.match(/\\aksoyFigThreeThirty(?:Eight|Nine)/g)||[]).length===2,'two figure calls');
for(const f of ['aksoy_figures_338_339.tex','aksoy_solutions_349_6_11.tex','aksoy_solutions_358_1_6.tex'])ok(main.includes('\\input{'+f+'}'),'input '+f);
ok((s37.match(/\\item\[(?:[6-9]|1[01])\.\]/g)||[]).length===6,'six 3.7 items');
ok((s38.match(/\\item(?!\[)/g)||[]).length===6,'six 3.8 items');
ok(main.includes('|h|<\\delta/2'),'kernel difference hypothesis');
console.log('PASS: '+n+' finite checks; XeLaTeX not tested');

~~~~~~

<a id="legacy-qa_sixpass_06f"></a>

## qa_sixpass_06f.js

- 原SHA-1 Blob: `669eecbbdecfd5206a72edac3865d16f72daa6f7`，大小 3287 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮：原书印刷359—365页无需第三方依赖的局部回归。
 // 运行：node qa_sixpass_06f.js （应在书稿同一目录下执行）
 // 本脚本仅验证选取样本与文件引用，不能代替数学证明或XeLaTeX。
const fs=require('fs'),path=require('path');let n=0;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const div=(a,b)=>{let q=b[0]**2+b[1]**2;return[(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]};
const norm=a=>Math.hypot(...a),near=(a,b,t=1e-9)=>norm(sub(a,b))<t;
function ok(condition,label){if(!condition)throw Error('FAIL '+label);n++}
const f=z=>div([1,0],mul(z,sub([2,0],z)));
for(let radius of [.35,.7,1.2,1.8])for(let k=0;k<40;k++){
let z=[radius*Math.cos(2*Math.PI*k/40),radius*Math.sin(2*Math.PI*k/40)],sum=[0,0],p=[1,0];
for(let j=0;j<=380;j++){sum=add(sum,p.map(x=>x/2**(j+1)));p=mul(p,z)}
ok(near(div(sum,z),f(z),3e-10),'inner Laurent '+radius+' '+k);
}
for(let radius of [2.5,3.5,5])for(let k=0;k<40;k++){
let z=[radius*Math.cos(2*Math.PI*k/40),radius*Math.sin(2*Math.PI*k/40)],iv=div([1,0],z),p=mul(iv,iv),sum=[0,0];
for(let j=0;j<=200;j++){sum=sub(sum,p.map(x=>x*2**j));p=mul(p,iv)}
ok(near(sum,f(z),2e-9),'outer Laurent '+radius+' '+k);
}
for(let k=0;k<150;k++){
let z=[Math.cos(2*Math.PI*k/150),Math.sin(2*Math.PI*k/150)];
let value=sub(add(mul(z,z),z.map(x=>4*x)),[1,0]);
ok(norm(value)<2*Math.sqrt(5)+1e-11,'previously confirmed exercise12 '+k);
}
for(const z of [[0,1],[0,-1]]){
let value=sub(add(mul(z,z),z.map(x=>4*x)),[1,0]);
ok(Math.abs(norm(value)-2*Math.sqrt(5))<1e-12,'exercise12 equality');
}
for(let radius of [.25,.5,1.5,3])for(let k=0;k<32;k++){
let z=[radius*Math.cos(2*Math.PI*k/32),radius*Math.sin(2*Math.PI*k/32)];
let target=[Math.exp(z[0])*Math.cos(z[1]),Math.exp(z[0])*Math.sin(z[1])];
let p=[1,0],sum=[0,0],factorial=1;
for(let j=0;j<40;j++){if(j>0){factorial*=j;p=mul(p,z)}sum=add(sum,p.map(x=>x/factorial))}
ok(near(sum,target,1e-8),'entire series '+radius+' '+k);
}
for(let m=1;m<=5;m++)for(let radius of [.2,.05,.01,.002])
ok(Math.abs(radius**m*(1/radius**m)-1)<1e-10,'pole order '+m);
for(let radius of [.25,.1,.01,.001]){
ok(Math.exp(1/(radius*radius))>100,'essential real-axis limit');
ok(Math.exp(-1/(radius*radius))<1e-6,'essential imaginary-axis limit');
}
const read=p=>fs.readFileSync(path.join(__dirname, '../..',p),'utf8');
const main=read('aksoy_p359_365.tex'),fig=read('aksoy_figures_340_341.tex'),sol=read('aksoy_solutions_359_7_10_13.tex');
for(const token of ['\\input{aksoy_figures_340_341.tex}','\\input{aksoy_solutions_359_7_10_13.tex}',
'\\aksoyFigThreeForty','\\aksoyFigThreeFortyOne','R=\\infty','\\rho M(\\rho)'])
ok(main.includes(token),'TeX dependency '+token);
ok((fig.match(/\\newcommand\{/g)||[]).length===2,'two figures');
ok((sol.match(/\\item\[(?:7|8|9|10|13)\.\]/g)||[]).length===5,'five new solutions');
ok(![11,12,14].some(j=>sol.includes('\\item['+j+'.]')),'no repeated exercises');
ok(sol.includes('2\\pi\\varepsilon M'),'small contour proof');
if(n!==598)throw Error('Expected 598 checks, observed '+n);
console.log('PASS: '+n+' focused assertions; no PDF or XeLaTeX run');

~~~~~~

<a id="legacy-qa_sixpass_06g"></a>

## qa_sixpass_06g.js

- 原SHA-1 Blob: `4dafe1f247135aa9ae1c01b28bb0716222db03a9`，大小 2872 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮p366—372：针对柯西留数定理、上半圆弧估计和实积分的确定性回归
// 在本文件所在的书稿目录运行：node qa_sixpass_06g.js
// 每项断言是局部数学/引用验证，不代表全书编译或定理普遍证明。
const fs=require('fs'),path=require('path');
const A=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const M=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const D=(a,b)=>{let q=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]};
const N=z=>Math.hypot(z[0],z[1]);
const phase=t=>[Math.cos(t),Math.sin(t)];
function simpson(fn,a,b,n=4096){let v=[0,0],dx=(b-a)/n;for(let j=0;j<=n;j++){const t=a+dx*j,q=fn(t),w=j===0||j===n?1:j%2?4:2;v[0]+=q[0]*w;v[1]+=q[1]*w;}return v.map(x=>x*dx/3)}
let count=0;
function ok(cond,label){if(!cond)throw Error('FAIL: '+label);count++;}
const f=z=>D([1,0],A([1,0],M(M(z,z),M(z,z))));
for(const R of [1.2,1.5,2,3,5]){
 const line=simpson(t=>[1/(1+t**4),0],-R,R);
 const arc=simpson(t=>{const z=phase(t).map(v=>v*R);return M(f(z),M([0,R],phase(t)));},0,Math.PI);
 const sum=A(line,arc);
 ok(Math.abs(sum[0]-Math.PI/Math.sqrt(2))<5e-9&&Math.abs(sum[1])<5e-9,'upper-half contour '+R);
 ok(N(arc)<=Math.PI*R/(R**4-1)+1e-10,'semicircle bound '+R);
}
for(const R of [1.5,2,3,5,10])for(let k=0;k<180;k++){
 const z=phase(Math.PI*k/180).map(v=>v*R),z4=M(M(z,z),M(z,z));
 ok(N(A([1,0],z4))>=R**4-1-1e-8,'reverse triangle '+R+' '+k);
}
const trig=simpson(t=>[Math.sin(t)**2/(5+4*Math.cos(t)),0],0,2*Math.PI,8192);
ok(Math.abs(trig[0]-Math.PI/4)<1e-10,'trigonometric integral');
const rational=z=>{
 const numerator=A([1,0],z.map(x=>-2*x));
 const oneMinus=A([1,0],z.map(x=>-x));
 const minusThree=A(z,[-3,0]);
 return D(numerator,M(M(z,oneMinus),minusThree));
};
const result=simpson(t=>{
 const z=phase(t).map(v=>2*v),dz=M([0,2],phase(t));
 return M(rational(z),dz);
},0,2*Math.PI,8192);
ok(N(A(result,[0,5*Math.PI/3]))<2e-8,'rational residue integral');
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const chapter=read('aksoy_p366_372.tex'),fig=read('aksoy_figures_342_343.tex'),main=read('aksoy_main.tex');
ok((fig.match(/\\newcommand/g)||[]).length===2,'two independent figure macros');
ok((chapter.match(/\\aksoyFigThreeForty(?:Two|Three)/g)||[]).length===2,'two figure calls');
ok(chapter.includes('\\input{aksoy_figures_342_343.tex}'),'figure input');
ok(main.includes('\\input{aksoy_p366_372.tex}'),'chapter input');
ok(chapter.includes('\\frac{\\pi R}{R^4-1}'),'half-circle bound in text');
ok(chapter.includes('简单闭围道'),'contour assumptions');
ok(chapter.includes('\\Gamma_R'),'consistent arc name');
if(count!==919)throw Error('expected 919 checks, observed '+count);
console.log('PASS: '+count+' finite checks; no XeLaTeX/PDF run');

~~~~~~

<a id="legacy-qa_sixpass_06h"></a>

## qa_sixpass_06h.js

- 原SHA-1 Blob: `3e576407544160346f1665d209d5eb8c86836def`，大小 4146 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮 p373—375。无需第三方依赖：在书稿目录运行 node qa_sixpass_06h.js。
// 仅局部确定性回归；数学证明见两份TeX解答及前文孤立奇点留数推论。
// 本次生成脚本源码推送GitHub；未将其在Node环境独立运行。
const fs=require('node:fs'),path=require('node:path');
const z={
 add:(a,b)=>[a[0]+b[0],a[1]+b[1]],
 sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],
 mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 abs:a=>Math.hypot(...a),
 exp:a=>[Math.exp(a[0])*Math.cos(a[1]),Math.exp(a[0])*Math.sin(a[1])]
};
z.div=(a,b)=>{const n=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/n,(a[1]*b[0]-a[0]*b[1])/n]};
const near=(a,b,t=1e-8)=>z.abs(z.sub(a,b))<t;
function Simpson(fun,a,b,n=4096){
 if(n%2)n++;
 const h=(b-a)/n,sum=[0,0];
 for(let j=0;j<=n;j++){
  const u=fun(a+j*h),q=(j===0||j===n)?1:(j%2?4:2);
  sum[0]+=u[0]*q;sum[1]+=u[1]*q;
 }
 return sum.map(v=>v*h/3);
}
const circle=(fun,cx,cy,r)=>Simpson(t=>{
 const zz=[cx+r*Math.cos(t),cy+r*Math.sin(t)],dz=[-r*Math.sin(t),r*Math.cos(t)];
 return z.mul(fun(zz),dz);
},0,2*Math.PI,8192);
let count=0;
function ok(v,name){if(!v)throw Error('FAIL '+name);count++;}
const f13=zz=>{
 const z2=z.mul(zz,zz),z3=z.mul(z2,zz),z4=z.mul(z3,zz);
 return z.div(z.add(zz,[4,0]),z.add(z4,z.mul([0,2],z3)));
};
ok(near(circle(f13,0,0,1),[-Math.PI,Math.PI/2],2e-8),'3.9 ex13(c)');
const f14b=zz=>z.div(z.exp(zz),z.mul(z.mul(zz,zz),z.add(zz,[2,0])));
ok(near(circle(f14b,0,0,3),[0,Math.PI/2*(1+Math.exp(-2))],2e-8),'3.9 ex14(b)');
const f14a=zz=>z.exp(z.add(z.div([4,0],zz),[-2,0]));
ok(near(circle(f14a,1,0,3),[0,8*Math.PI*Math.exp(-2)],2e-8),'3.9 ex14(a)');
const tan=zz=>{
 const [x,y]=zz,sh=Math.sinh(y),ch=Math.cosh(y);
 return z.div([Math.sin(x)*ch,Math.cos(x)*sh],[Math.cos(x)*ch,-Math.sin(x)*sh]);
};
ok(near(circle(tan,0,0,2),[0,-4*Math.PI],2e-8),'3.9 ex16');
for(let j=0;j<256;j++){
 const r=1.25+.5*((j*37)%256)/256,theta=j*2*Math.PI/256;
 const zz=[r*Math.cos(theta),r*Math.sin(theta)];
 const H=z.div(z.mul(zz,z.sub([2,0],zz)),z.sub([1,0],zz));
 let power=zz,sumP=[0,0];
 for(let n=1;n<=250;n++){
  sumP=z.sub(sumP,power.map(x=>x/(n*Math.pow(2,n))));
  power=z.mul(power,zz);
 }
 let inv=z.div([1,0],zz),pw=inv,sumN=[0,0];
 for(let n=1;n<=250;n++){sumN=z.add(sumN,pw.map(x=>x/n));pw=z.mul(pw,inv);}
 const L=z.add([Math.log(2),Math.PI],z.add(sumP,sumN));
 ok(near(z.exp(L),H,Math.max(5e-9,1e-8*z.abs(H))),'3.9 ex18 analytic log '+j);
}
for(let j=0;j<128;j++){
 const a=.2+.6*((j*19)%128)/128;
 const I=Simpson(x=>[Math.exp(a*x)/(1+Math.exp(x)),0],-120,120,8192)[0];
 ok(Math.abs(I-Math.PI/Math.sin(Math.PI*a))<2e-8,'3.9 ex19 beta '+j);
}
for(let j=0;j<128;j++){
 const u=(j+1)/129,zz=[Math.cos(2*Math.PI*u)*3.7,Math.sin(2*Math.PI*u)*3.7];
 const target=z.div(z.add(z.mul(zz,zz),[-1,0]),z.mul(z.add(zz,[2,0]),z.add(zz,[3,0])));
 let inv=z.div([1,0],zz),p=inv,sum=[1,0];
 for(let n=0;n<240;n++){
  const coeff=3*Math.pow(-2,n)-8*Math.pow(-3,n);
  sum=z.add(sum,p.map(x=>x*coeff));p=z.mul(p,inv);
 }
 ok(near(sum,target,3e-9),'3.9 ex1(a) Laurent '+j);
}
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8');
const chapter=read('aksoy_p373_375.tex'),
one=read('aksoy_solutions_373_1_10.tex'),
two=read('aksoy_solutions_373_11_19.tex'),
fig=read('aksoy_figures_344.tex'),
res=read('aksoy_p366_372.tex'),
main=read('aksoy_main.tex');
for(const f of ['aksoy_figures_344.tex','aksoy_solutions_373_1_10.tex','aksoy_solutions_373_11_19.tex'])
 ok(chapter.includes('\\input{'+f+'}'),'source dependency '+f);
ok((one.match(/\\item\[(?:[1-9]|10)\.\]/g)||[]).length===10,'exercises 1–10');
ok((two.match(/\\item\[1[1-9]\.\]/g)||[]).length===9,'exercises 11–19');
ok(fig.includes('\\aksoyFigThreeFortyFour'),'figure macro');
ok(main.includes('\\input{aksoy_p373_375.tex}'),'master input');
ok(res.includes('有限个孤立奇点的留数公式'),'essential-singularity extension');
if(count!==524)throw Error('Expected 524 checks, obtained '+count);
console.log('PASS: '+count+' mathematical/source checks; no XeLaTeX or PDF verification');

~~~~~~

<a id="legacy-qa_sixpass_06i"></a>

## qa_sixpass_06i.js

- 原SHA-1 Blob: `5ea20007f20041563e523d14fa10f38a3dcd10c2`，大小 3589 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮：原书印刷376—382页的Koebe映射、面积定理、系数估计局部回归。
// 执行（仓库本目录）：node qa_sixpass_06i.js。无需额外依赖。
// 数值采样和源码结构校验不是一般命题的证明，不是XeLaTeX/视觉验收。
const fs=require('node:fs'),path=require('node:path');
const C={
 add:(u,v)=>[u[0]+v[0],u[1]+v[1]],
 sub:(u,v)=>[u[0]-v[0],u[1]-v[1]],
 mul:(u,v)=>[u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]],
 abs:u=>Math.hypot(u[0],u[1])
};
C.div=(u,v)=>{const d=v[0]**2+v[1]**2;return[(u[0]*v[0]+u[1]*v[1])/d,(u[1]*v[0]-u[0]*v[1])/d]};
const near=(u,v,t=1e-12)=>C.abs(C.sub(u,v))<t;
const Simpson=(f,a,b,N=4096)=>{
 let total=0;const h=(b-a)/N;
 for(let i=0;i<=N;i++)total+=(i===0||i===N?1:i%2?4:2)*f(a+i*h);
 return total*h/3;
};
let checks=0;
function assert(c,desc){if(!c)throw new Error('FAIL '+desc);checks++;}
for(const radius of [.1,.35,.55,.75])for(let k=0;k<48;k++){
 const t=2*Math.PI*(k+.5)/48,z=[radius*Math.cos(t),radius*Math.sin(t)];
 const p=C.div(C.add([1,0],z),C.sub([1,0],z)),q=C.mul(p,p);
 const koebe=C.div(z,C.mul(C.sub([1,0],z),C.sub([1,0],z)));
 assert(near(koebe,C.mul([.25,0],C.sub(q,[1,0]))),'Koebe factorization '+radius+'/'+k);
 assert(p[0]>0,'Möbius right half plane '+radius+'/'+k);
 assert(!(q[1]===0&&q[0]<=0),'square slit '+radius+'/'+k);
 let term=z,sum=[0,0];
 for(let n=1;n<=130;n++){sum=C.add(sum,term.map(x=>n*x));term=C.mul(term,z);}
 assert(near(sum,koebe,8e-10),'Koebe coefficients '+radius+'/'+k);
}
for(const b of [.1,.4,.8,1])for(let j=0;j<12;j++){
 const r=1.03+j*.17,A=r+b/r,B=r-b/r;
 const expected=Math.PI*(r*r-b*b/(r*r));
 const actual=Simpson(t=>(A*Math.cos(t))*(B*Math.cos(t)),0,2*Math.PI);
 assert(Math.abs(actual-expected)<2e-11,'Green boundary area '+b+'/'+r);
 assert(Math.abs(expected/Math.PI-(r*r-b*b/(r*r)))<2e-13,'area theorem '+b+'/'+r);
}
for(let n=2;n<=80;n++){
 const bound=n*(n/(n-1))**(n-1),opt=(n-1)/n;
 assert(bound<Math.E*n,'Littlewood strict inequality '+n);
 assert(Math.abs(1/((1-opt)*opt**(n-1))-bound)<1e-10,'Littlewood optimum '+n);
}
for(const z1 of [[1.1,.2],[1.4,-.3],[-1.2,.15],[-1.35,-1.4]])
 for(const z2 of [[-1.4,.45],[1.1,-.4],[1.5,.65],[.1,-1.2]])
  for(const b of [[1,0],[0,1]]){
   const f1=C.add(z1,C.div(b,z1)),f2=C.add(z2,C.div(b,z2));
   assert(C.abs(C.sub(f1,f2))>1e-10,'Joukowski injectivity '+z1+'/'+z2+'/'+b);
  }
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const chapter=read('aksoy_p376_382.tex'),figure=read('aksoy_figures_346.tex'),main=read('aksoy_main.tex');
for(const [name,condition] of [
 ['chapter includes picture',chapter.includes('\\input{aksoy_figures_346.tex}')],
 ['figure macro defined',figure.includes('\\newcommand{\\aksoyFigThreeFortySix}')],
 ['figure called',chapter.includes('\\aksoyFigThreeFortySix')],
 ['main includes chapter',main.includes('\\input{aksoy_p376_382.tex}')],
 ['p^2 injectivity conditions',chapter.includes('p_1=\\pm p_2')],
 ['positive area orientation',chapter.includes('\\textbf{正向}')],
 ['uniform convergence use',chapter.includes('一致收敛极限交换积分号')],
 ['corollary converse',chapter.includes('1-\\frac{b_1}{z_1z_2}')],
 ['sharp Koebe radius',chapter.includes('\\rho>1/4')],
 ['original sign errata preserved',chapter.includes('原书第376页误称')]
])assert(condition,name);
if(checks!==1064)throw new Error('Expected 1064 assertions; obtained '+checks);
console.log('PASS: '+checks+' targeted assertions; no XeLaTeX/PDF checked');

~~~~~~

<a id="legacy-qa_sixpass_06j_endmatter"></a>

## qa_sixpass_06j_endmatter.js

- 原SHA-1 Blob: `14bdba35777905396e80ec23391808631a9d63fb`，大小 3459 字节

~~~~~~javascript
// 第6/6轮：原书印刷383—394页书末参考文献与索引静态回归。
// 在书稿目录执行：node qa_sixpass_06j_endmatter.js；无第三方依赖。
// 本脚本不验证原书全部书目信息的权威性，不生成 PDF、不调用 XeLaTeX。
require('./qa_aksoy_merged_sources.js').install(); // archived original backmatter, Git SHA verified
const fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const bib=read('aksoy_backmatter_author_bibliography.tex');
const index=read('aksoy_index_cn.tex');
const main=read('aksoy_main.tex');
let checked=0;
function assert(cond,why){if(!cond)throw new Error('FAIL: '+why);checked++;}
const refs=[...bib.matchAll(/\\item\[\{\[(\d+)\]\}\]/g)].map(m=>Number(m[1]));
for(let n=1;n<=56;n++)
 assert(refs[n-1]===n,'bibliography numbering ['+n+']');
const rows=index.split('\n').filter(
 line=>line.includes(' & ')&&line.trim().endsWith('\\\\')&&!line.includes('\\textbf')
);
const names=new Set(),allPages=[];
for(let i=0;i<rows.length;i++){
 const c=rows[i].trim().replace(/\\\\\s*$/,'').split(/\s*&\s*/);
 if(c.length!==4)throw new Error('Unexpected index column count in row '+(i+1));
 for(let j of [0,2]){
   const title=c[j],pages=c[j+1].split(',').map(s=>Number(s.trim()));
   assert(Boolean(title)&&!names.has(title)&&pages.length>0
    &&pages.every(n=>Number.isInteger(n)&&n>=1&&n<=382),
    'index term '+title);
   names.add(title);allPages.push(...pages);
 }
}
const structural=[
 ['56 citations',refs.length===56],
 ['144 index rows',rows.length===144],
 ['288 index entries',names.size===288],
 ['author contents line',bib.includes('\\addcontentsline{toc}{chapter}{作者简介}')],
 ['references contents line',bib.includes('\\addcontentsline{toc}{chapter}{参考文献}')],
 ['index contents line',index.includes('\\addcontentsline{toc}{chapter}{原著主题索引}')],
 ['author hyperlink anchor',bib.includes('\\chapter*{作者简介}\n\\markboth{作者简介}{作者简介}\n\\phantomsection')],
 ['references hyperlink anchor',bib.includes('\\chapter*{参考文献}\n\\markboth{参考文献}{参考文献}\n\\phantomsection')],
 ['index hyperlink anchor',index.includes('\\chapter*{原著主题索引}\n\\markboth{原著主题索引}{原著主题索引}\n\\phantomsection')],
 ['bibliography 26 corrected',bib.includes('[26]}] J. E. Marsden and M. J. Hoffman.')],
 ['bibliography 26 old misprint absent',!bib.includes('M. Hoffman and M. J. E. \\emph')],
 ['publisher verified source note',bib.includes('Macmillan Learning')],
 ['original pagination caption',index.includes('本表保留原著英文索引的印刷页码')],
 ['backmatter present',bib.includes('\\backmatter')],
 ['index longtable paired',index.includes('\\begin{longtable}')&&index.includes('\\end{longtable}')],
 ['main references include',main.includes('\\input{aksoy_backmatter_author_bibliography.tex}')],
 ['main index include',main.includes('\\input{aksoy_index_cn.tex}')],
 ['index min 2 max 380',Math.min(...allPages)===2&&Math.max(...allPages)===380],
 ['one reference 26',bib.split('\\item[{[26]}]').length===2]
];
for(const [desc,pred]of structural)assert(pred,desc);
if(checked!==363)throw new Error('Expected 363 assertions, got '+checked);
console.log('PASS: '+checked+' checks = 56 bibliography + 288 index + 19 structure');
console.log('Reference numbers 1–56; index terms 288; original-page pointers '+allPages.length);

~~~~~~
