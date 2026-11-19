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
