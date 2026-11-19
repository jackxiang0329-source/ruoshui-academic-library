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
