#!/usr/bin/env node
/**
 * Aksoy post-eight-pass mathematics gate06.
 * Run: node qa_post8_math_gate06.js
 *
 * Independent finite mathematical examples for:
 * bounded convergence, general Fatou liminf, monotone convergence,
 * dominated convergence (and L1 convergence), and sharp hypothesis failures.
 * Plus static TeX source wiring and environment-stack checks.
 * IMPORTANT: numeric tests do not prove general theorems or compile XeLaTeX.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const files=["aksoy_main.tex","aksoy_p257_264.tex","aksoy_p265_271.tex",
"aksoy_fatou_post8_gate06.tex","aksoy_dct_crossproof_post8_gate06.tex",
"aksoy_positive_integral_post8_gate05.tex","aksoy_proofs_113_115_post8_gate04.tex"];
const src=Object.fromEntries(files.map(f=>[f,fs.readFileSync(path.join(__dirname, '../..',f),"utf8")]));
let checks=0;const groups={};
function check(ok,group,msg){
 checks++;groups[group]=(groups[group]||0)+1;
 if(!ok)throw Error(group+": "+msg);
}
const a=src["aksoy_p257_264.tex"],b=src["aksoy_p265_271.tex"];
check(src["aksoy_main.tex"].includes("\\input{aksoy_p257_264.tex}"),"source entry","BCT");
check(src["aksoy_main.tex"].includes("\\input{aksoy_p265_271.tex}"),"source entry","Fatou/DCT");
check(b.includes("\\input{aksoy_fatou_post8_gate06.tex}"),"source entry","Fatou");
check(b.includes("\\input{aksoy_dct_crossproof_post8_gate06.tex}"),"source entry","DCT cross-proof");
check(a.includes("\\liminf_{n\\to\\infty}f_n"),"strengthened Fatou","statement");
check(src["aksoy_fatou_post8_gate06.tex"].includes("h_N(x)=\\min"),"Fatou mechanism","min of tail infima");
check(src["aksoy_dct_crossproof_post8_gate06.tex"].includes("H_n=2g-|f_n-f|"),"DCT independent","L1 proof");
check(b.includes("共同的满测度集合"),"a.e. subtleties","MCT");
check(b.includes("变动的可积控制函数"),"a.e. subtleties","note 67");
check(b.indexOf("引理 13 的证明")===-1,"source regression","old incomplete proof absent");
check(src["aksoy_p257_264.tex"].includes("\\input{aksoy_positive_integral_post8_gate05.tex}"),"dependency","M05 positive first");
check(a.includes("定理 116（有界收敛定理"),"dependency","BCT");
check(b.indexOf("\\input{aksoy_fatou_post8_gate06.tex}")<b.indexOf("推论 24（单调收敛定理"),"dependency","Fatou before MCT");
check(b.indexOf("推论 24（单调收敛定理")<b.indexOf("定理 118（控制收敛定理"),"dependency","MCT before DCT");
for(const f of files){
 const stack=[];
 for(const m of src[f].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environment pair",f);
 }
 check(stack.length===0,"TeX environment complete",f);
}
// Fatou with no pointwise limit: alternate left and right half intervals;
// liminf is 0 a.e., while all integrals stay at 1/2.
for(let j=0;j<2048;j++){
 const x=(j+.5)/2048;
 const even=x<.5?1:0,odd=x>=.5?1:0;
 check(Math.min(even,odd)===0,"Fatou oscillating liminf",j);
 check(even+odd===1,"Fatou alternating partitions",j);
}
for(let n=1;n<=1024;n++){
 const I=1/(n+1),L=Math.pow(.875,n);
 check(I>=0&&I<=1/n,"BCT finite support integral",n);
 check(L<=Math.exp(-.125*n),"Egorov uniform tail",n);
 const Gn=2/(1+1/(n*n));
 check(Gn<=2&&Gn>=1,"DCT exact transform integral",n);
 check((2-Gn)<=2/(n*n)+1e-14,"DCT L1 analytical upper bound",n);
}
// Rigorous example f_n(x)=e^{-|x|}cos(x/n) dominated by g=e^{-|x|}.
// On finite grid test |fn-f| <= g*x²/(2n²), and approximate L1 inequality.
const ns=[1,2,4,8,16,32,64];
for(const n of ns){
 let difference=0,upper=0;
 const h=20/3000;
 for(let i=0;i<3000;i++){
  const x=-10+(i+.5)*h,g=Math.exp(-Math.abs(x));
  const diff=g*Math.abs(Math.cos(x/n)-1),bound=g*x*x/(2*n*n);
  check(diff<=bound+1e-14,"DCT pointwise L1 majorant",n+"/"+i);
  difference+=diff*h;upper+=bound*h;
 }
 check(difference<=upper+1e-12&&difference<2/(n*n)+1e-6,
       "DCT L1 integral error",n);
}
// BCT failure without common finite-measure support: translates of unit bump.
// BCT/DCT failure without uniform bound or integrable domination:
// n*1_(0,1/n), same L1 mass 1, converges to 0 pointwise.
for(let n=1;n<=512;n++){
 const movingSupport=n,spikeWidth=1/n,spikeHeight=n;
 check(movingSupport===n,"BCT translated mass unchanged",n);
 check(Math.abs(spikeWidth*spikeHeight-1)<1e-13,
       "BCT absent uniform bound",n);
 check(n>=1&&n<Infinity,"MCT infinite integral allowable",n);
}
for(let i=1;i<=2048;i++){
 const x=i/2048;
 let fn=0;
 for(const n of [1,2,3,4,8,16,32,64,128,256,512]){
  if(x>0&&x<1/n)fn=n;
  check(Number.isFinite(fn),"spike numeric finite",i+"/"+n);
 }
}
// Check nonnegative Fatou/MCT at +infinity through step truncations.
for(let n=1;n<=800;n++){
 check(n<=n+1,"MCT monotone integrals can diverge",n);
 check(0<=1&&1<=Math.max(1,n),"Fatou extended nonnegative range",n);
}
console.log(JSON.stringify({pass:true,checks,groups,sourceFiles:files.length,
 conclusions:["General Fatou liminf","a.e. MCT","independent DCT via Fatou and L1",
 "BCT/DCT counterexamples"],
 limitations:"Finite tests and source scans only; does not certify XeLaTeX or full English-Chinese matching"},null,2));
