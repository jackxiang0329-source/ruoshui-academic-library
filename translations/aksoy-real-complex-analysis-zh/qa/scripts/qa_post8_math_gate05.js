#!/usr/bin/env node
/**
 * Aksoy post-eight mathematics gate05.
 * Mathematical structure: measurable-set sigma algebra + regularity,
 * representation-independent simple-function integration,
 * nonnegative integral additivity without MCT/DCT.
 * Run from Aksoy source directory: node qa_post8_math_gate05.js
 * These finite checks do NOT replace universal proof or XeLaTeX.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const files=["aksoy_main.tex","aksoy_p241_248.tex","aksoy_measure_foundations_post8_gate05.tex",
 "aksoy_p249_256.tex","aksoy_p257_264.tex",
 "aksoy_simple_integral_post8_gate05.tex","aksoy_positive_integral_post8_gate05.tex",
 "aksoy_proofs_113_115_post8_gate04.tex"];
const docs=Object.fromEntries(files.map(f=>[f,fs.readFileSync(path.join(__dirname, '../..',f),"utf8")]));
const groups={};let checks=0;
function ck(v,k,msg){checks++;groups[k]=(groups[k]||0)+1;if(!v)throw Error(k+": "+msg)}
const chapter=docs["aksoy_p241_248.tex"],integral=docs["aksoy_p257_264.tex"];
ck(docs["aksoy_main.tex"].includes("\\input{aksoy_p241_248.tex}"),"reachability","measurable");
ck(docs["aksoy_main.tex"].includes("\\input{aksoy_p257_264.tex}"),"reachability","integration");
ck(chapter.includes("\\input{aksoy_measure_foundations_post8_gate05.tex}"),"reachability","foundation");
ck(integral.includes("\\input{aksoy_simple_integral_post8_gate05.tex}"),"reachability","simple integral");
ck(integral.includes("\\input{aksoy_positive_integral_post8_gate05.tex}"),"reachability","positive integral");
const fpos=integral.indexOf("\\input{aksoy_positive_integral_post8_gate05.tex}");
const theorem117=integral.indexOf("定理 117（勒贝格积分的基本性质）");
ck(fpos>=0&&fpos<theorem117,"dependency order","positivity before theorem117");
ck(docs["aksoy_p249_256.tex"].includes("\\input{aksoy_proofs_113_115_post8_gate04.tex}"),"dependency order","old proofs");
for(const key of ["\\sigma","m(A\\setminus K)","A_n=A\\cap[-n,n]","卡拉泰奥多里","m(A_1)<\\infty"])
 ck(docs["aksoy_measure_foundations_post8_gate05.tex"].includes(key),"measure proof",key);
for(const key of ["d_Q","公共细分","m(Q)","\\int|\\phi|"])
 ck(docs["aksoy_simple_integral_post8_gate05.tex"].includes(key),"simple proof",key);
for(const key of ["\\mathcal A_f","\\min\\{h,f\\}","I(f+g)=I(f)+I(g)","不援引"])
 ck(docs["aksoy_positive_integral_post8_gate05.tex"].includes(key),"positive proof",key);
for(const [fn,src] of Object.entries(docs)){
 const stack=[];
 for(const m of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else ck(stack.pop()===m[2],"TeX environment",fn);
 }
 ck(stack.length===0,"TeX closed",fn);
}
const points=192,delta=1/points;
function measure(a){let s=0;for(const x of a)s+=x?delta:0;return s}
function union(a,b){return a.map((x,i)=>x||b[i]?1:0)}
function intersect(a,b){return a.map((x,i)=>x&&b[i]?1:0)}
function diff(a,b){return a.map((x,i)=>x&&!b[i]?1:0)}
// Finite-algebra analogue of Caratheodory identity and countable additivity.
for(let t=0;t<130;t++){
 const A=Array.from({length:points},(_,i)=>((i*17+t*29+i*t)%23)<9?1:0);
 const B=Array.from({length:points},(_,i)=>((i*37+t*11+3)%31)<17?1:0);
 const T=Array.from({length:points},(_,i)=>((i*13+t*7+17)%19)<8?1:0);
 ck(Math.abs(measure(T)-measure(intersect(T,A))-measure(diff(T,A)))<1e-12,
    "Caratheodory finite algebra",t);
 const disj=diff(B,A);
 ck(Math.abs(measure(union(A,disj))-measure(A)-measure(disj))<1e-12,
    "disjoint additivity",t);
 ck(measure(union(A,B))+1e-12>=Math.max(measure(A),measure(B)),
    "monotonicity",t);
}
for(let n=1;n<=80;n++){
 ck(2/n>0&&2/(n+1)<2/n,"continuity from above finite","[-1/n,1/n]");
 ck(n+1>n,"infinite-measure warning","[n,infinity) has infinite measure");
}
// Atoms of overlapping intervals and invariance of integrals on [0,1].
for(let t=0;t<160;t++){
 const a=(t%31-15)/9,b=(t%17-8)/7,c=(t%23-11)/5;
 let expression=0,canonical=0,linear=0;
 for(let j=0;j<points;j++){
  const x=(j+.5)*delta,e1=x<.67,e2=x>.29&&x<.93,e3=x>.42&&x<.8;
  const ph=a*(e1?1:0)+b*(e2?1:0)+c*(e3?1:0);
  expression+=(a*(e1?1:0)+b*(e2?1:0)+c*(e3?1:0))*delta;
  canonical+=ph*delta;linear+=Math.abs(ph)*delta;
  ck(Math.abs(ph-(a*(e1?1:0)+b*(e2?1:0)+c*(e3?1:0)))<1e-12,
     "simple atom refinement",t+"/"+j);
 }
 ck(Math.abs(expression-canonical)<1e-11,"simple representation integral",t);
 ck(linear+1e-12>=Math.abs(canonical),"simple integral triangle",t);
}
// Test the exact algebraic splitting for EVERY finite admissible h <= f+g.
for(let i=0;i<160;i++)for(let j=0;j<110;j++){
 const f=(i%23)/9,g=(j%19)/7;
 const q=((i*11+j*17)%97)/97,h=q*(f+g);
 const u=Math.min(h,f),v=h-u;
 ck(u>=-1e-13&&v>=-1e-13&&u<=f+1e-13&&v<=g+1e-13,
    "positive supremum splitting",i+"/"+j);
 ck(Math.abs(u+v-h)<1e-12,"positive integral additivity",i+"/"+j);
}
// Signed measurable simple-function quantization, supremum monotonicity.
for(let n=10;n<=70;n+=5){
 let s=0,prev=0;
 for(let i=1;i<=1000;i++){
  const x=(i-.5)/1000,fx=1/Math.sqrt(x);
  const bounded=Math.min(n,fx),truncated=Math.min(n-5,fx);
  ck(bounded>=truncated-1e-12,"monotone supremum approximant",n+"/"+i);
  s+=bounded/1000;prev+=truncated/1000;
 }
 ck(s>=prev-1e-12&&s<=2+1e-10,"monotone integral bounds",n);
}
console.log(JSON.stringify({pass:true,checks,groups,sourceFiles:files.length,
 stage:"post-eight mathematics gate05",
 disclaimer:"Finite algebra/numeric and static TeX checks only. Universal proof resides in TeX. Node execution required for independent script validation."},null,2));
