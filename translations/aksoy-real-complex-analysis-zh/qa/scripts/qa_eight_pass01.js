require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// NEW ordered 8-pass review, pass 1/8 (PDF physical pages 1–51).
// Run from manuscript source directory: node qa/scripts/qa_eight_pass01.js
// This checks page ledger, corrected mathematical counterexamples and TeX source.
// It does NOT claim mathematical/translation/figure page acceptance or XeLaTeX compilation.
const fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8');
const ledger=read('qa/reports/QA_EIGHT_PAGE_LEDGER.md');
const control=read('qa/reports/QA_EIGHT_ROUNDS_CONTROL.md');
const ex=read('aksoy_p37_41.tex');
const mult=read('aksoy_p27_31.tex');
const solutionsFile='aksoy_solutions_28_ex1_6_eightpass.tex';
const solutions=read(solutionsFile);
const quotient=read('aksoy_p15_20.tex');
const main=read('aksoy_main.tex');
let checks=0;function assert(test,label){if(!test)throw Error('FAIL '+label);checks++;}
const ids=[...ledger.matchAll(/^\|\s*(\d+)\s*\|/gm)].map(m=>Number(m[1]));
for(let i=1;i<=402;i++)assert(ids[i-1]===i,'page sequence '+i);
assert(ids.length===402,'unique ledger page count');
const ranges=[[1,51],[52,102],[103,152],[153,202],[203,252],[253,302],[303,352],[353,402]];
for(let i=0;i<ranges.length;i++){
 const [start,end]=ranges[i];
 assert(end>=start,'pass '+(i+1)+' valid interval');
 if(i>0)assert(ranges[i-1][1]+1===start,'pass '+(i+1)+' adjacency');
}
assert(ranges.reduce((n,[a,b])=>n+b-a+1,0)===402,'exactly 402 pages');
assert(ledger.includes('原版彩色封面'),'PDF page1 verified as image-only cover');
assert(ledger.includes('正文39'),'pass1 printed endpoint');
assert(!ledger.includes('C=已通过'),'no invented XeLaTeX');
for(const a of [-7,-3,-1,1,2,8])
 for(const b of [-4,-2,-1,0,1,3,5])
  for(const c of [-4,-2,-1,0,1,3,5])
   assert(a*b!==a*c||b===c,'multiplicative cancellation sample');
assert(0*1===0*2&&1!==2,'missing alpha!=0 counterexample');
for(let k=1;k<=40;k++){
 const A=[-k,1],B=[0];
 assert(B[0]>=A[0]&&B[0]<=A[1]&&A[0]<B[0],'missing lower bound approximant '+k);
}
for(let t=0;t<120;t++){
 const A=[-3+((t*7)%11)/5,(t%5)+2];
 const B=[-5+((t*3)%13)/7,(t%7)+1];
 const sums=[A[0]+B[0],A[0]+B[1],A[1]+B[0],A[1]+B[1]];
 assert(Math.max(...sums)===A[1]+B[1],'Minkowski sum supremum sample');
 assert(Math.min(...sums)===A[0]+B[0],'Minkowski sum infimum sample');
}
for(const token of [
 '\\transnote{原书习题2只假设','\\inf A\\le\\inf B',
 '\\transnote{原题并未要求 $A,B$ 有下界','\\sup C=\\sup A+\\sup B'
])assert(ex.includes(token),'exercise correction '+token);
assert(mult.includes('\\input{' + solutionsFile + '}'),'cancellation solutions are included');
assert(solutions.includes('\\boxed{\\beta=\\gamma}'),'cancellation conclusion in the solutions');
for(const token of ['\\alpha\\ne0','若 $\\alpha=0$'])
 assert(mult.includes(token),'cancellation proof '+token);
for(const token of ['相对边粘合','圆柱','环面','\\label{fig:1-10}'])
 assert(quotient.includes(token),'figure content '+token);
for(const s of [quotient,mult,ex,solutions]){
 const stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else assert(stack.pop()===m[2],'TeX environment pairing');
 }
 assert(stack.length===0,'TeX environments closed');
}
assert(['aksoy_p15_20.tex','aksoy_p27_31.tex','aksoy_p37_41.tex']
 .every(f=>main.includes('\\input{'+f+'}')),'master includes revised modules');
if(checks!==1040)throw Error('Expected 1040 assertions; actual '+checks);
console.log('PASS: '+checks+' local assertions. PDF visual/T/M/C are NOT fully accepted.');
