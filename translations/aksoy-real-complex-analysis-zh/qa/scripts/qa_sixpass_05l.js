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
