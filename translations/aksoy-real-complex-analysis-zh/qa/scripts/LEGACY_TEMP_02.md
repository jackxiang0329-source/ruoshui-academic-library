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
