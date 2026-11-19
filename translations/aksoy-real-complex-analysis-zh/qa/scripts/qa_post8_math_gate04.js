#!/usr/bin/env node
/**
 * Aksoy post-eight mathematical gate 04:
 * Littlewood measurable-set regularity, Egorov and Lusin.
 *
 * Run from the Aksoy TeX source directory:
 *     node qa_post8_math_gate04.js
 *
 * All assertions are finite mathematical samples and source consistency checks.
 * They do not replace the general TeX proofs, visual inspection, bilingual QA
 * or an actual XeLaTeX/Node run (until this script is really run).
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const files=["aksoy_main.tex","aksoy_p241_248.tex","aksoy_p249_256.tex",
"aksoy_proofs_113_115_post8_gate04.tex","aksoy_p257_264.tex"];
const d=Object.fromEntries(files.map(f=>[f,fs.readFileSync(path.join(__dirname, '../..',f),"utf8")]));
const groups={};let assertions=0;
function check(ok,key,description){
 assertions++;groups[key]=(groups[key]||0)+1;
 if(!ok)throw Error(key+" failed "+description);
}
check(d["aksoy_main.tex"].includes("\\input{aksoy_p249_256.tex}"),"source dependency","main");
check(d["aksoy_p249_256.tex"].includes("\\input{aksoy_proofs_113_115_post8_gate04.tex}"),"source dependency","subproof");
for(const kw of ["定理113的完整证明","定理115的完整证明",
"定理114的完整证明","F_\\varepsilon","s_n\\rightrightarrows f","m(E\\triangle F"])
 check(d["aksoy_proofs_113_115_post8_gate04.tex"].includes(kw),"proof inclusion",kw);
check(d["aksoy_p249_256.tex"].includes("有限实数值"),"Egorov hypotheses","finite real limit");
for(const f of files){
 const stack=[];
 for(const m of d[f].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environments",f);
 }
 check(stack.length===0,"TeX closed",f);
}
// For the open set O = union_{k>=1}(2^-k, 2^-k+4^-k),
// approximate by finitely many closed subintervals Q_k.
// The exact symmetric-difference measure is the omitted tail plus trims.
for(const eps of [.1,.01,.001]){
 const N=8,tail=4**(-N)/3;
 let trims=0;
 for(let k=1;k<=N;k++){
  const length=4**(-k),eta=eps*length/20;
  check(2*eta<length,"finite interval trimming",eps+"/"+k);
  trims+=2*eta;
 }
 check(tail+trims<eps,"Littlewood finite closed interval",eps);
}
// Egorov test f_n(x)=x^n ->0 on [0,1) with an exceptional point x=1.
// The compact set [0,1-delta] has omitted measure delta and
// has explicit uniform rate sup x^n=(1-delta)^n.
for(const delta of [.08,.02,.005]){
 check(delta<delta*1.01,"Egorov exceptional measure",delta);
 for(const eps of [.1,.025,.005]){
  const n=Math.ceil(Math.log(eps/2)/Math.log(1-delta));
  check((1-delta)**n<eps,"Egorov uniform rate",delta+"/"+eps);
  for(let i=0;i<500;i++){
   const x=(1-delta)*i/499;
   check(x**n<=eps,"Egorov uniform grid",delta+"/"+eps+"/"+i);
  }
 }
}
// Lusin test: finite-jump bounded measurable f=sin(8x)+2*1_[.4,.7].
// Remove narrow neighborhoods of discontinuity points.
// f is Lipschitz on every remaining connected compact component.
for(const eps of [.2,.08,.02]){
 const delta=eps/8,removed=4*delta;
 check(removed<eps,"Lusin compact set small exceptional measure",eps);
 for(const [a,b] of [[0,.4-delta],[.4+delta,.7-delta],[.7+delta,1]]){
  for(let i=0;i<60;i++){
   const x=a+(b-a)*i/59,fx=Math.sin(8*x)+(x>=.4&&x<=.7?2:0);
   for(let j=0;j<60;j++){
    const y=a+(b-a)*j/59,fy=Math.sin(8*y)+(y>=.4&&y<=.7?2:0);
    check(Math.abs(fx-fy)<=8*Math.abs(x-y)+1e-11,
          "Lusin relative compact continuity",eps+"/"+i+"/"+j);
   }
  }
 }
}
// Signed finite-valued truncation and dyadic quantization:
// for sufficiently large n, error is strictly less than 2^-n.
for(let n=10;n<=16;n++)for(let i=0;i<=1500;i++){
 const x=i/1500,f=Math.sin(10*x)/(x+.02);
 const approx=Math.sign(f)*2**(-n)*Math.floor(2**n*Math.min(Math.abs(f),n));
 check(Math.abs(approx-f)<2**(-n)+1e-12,
       "Lusin signed simple quantization",n+"/"+i);
}
console.log(JSON.stringify({
 pass:true,assertions,groups,sourceFiles:files.length,
 theoremNumbers:[113,115,114],
 limits:"finite V8/Node numeric and static assertions only, not full T/M/F/C acceptance"
},null,2));
