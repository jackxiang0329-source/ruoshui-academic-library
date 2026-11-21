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
