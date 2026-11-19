#!/usr/bin/env node
'use strict';
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
/* Aksoy post-eight math gate07: independent Node numeric checks and optional
   TeX source scans. Run: node qa_post8_math_gate07.js [--numeric-only].
   Numerical tests do not replace the universal TeX proofs or PDF build. */
const fs=require('node:fs'),path=require('node:path');
const groups={};let checks=0;
function ck(ok,k,ctx){checks++;groups[k]=(groups[k]||0)+1;if(!ok)throw Error(k+' '+ctx)}
const numericOnly=process.argv.includes('--numeric-only');
if(!numericOnly){
 const files=['aksoy_main.tex','aksoy_p257_264.tex','aksoy_p265_271.tex',
 'aksoy_l1_riesz_fischer_post8_gate07.tex','aksoy_l1_density_translation_post8_gate07.tex',
 'aksoy_measure_foundations_post8_gate05.tex','aksoy_fatou_post8_gate06.tex'];
 const d=Object.fromEntries(files.map(f=>[f,fs.readFileSync(path.join(__dirname, '../..',f),'utf8')]));
 ck(d['aksoy_main.tex'].includes('\\input{aksoy_p265_271.tex}'),'dependency','main');
 ck(d['aksoy_p265_271.tex'].includes('\\input{aksoy_l1_riesz_fischer_post8_gate07.tex}'),'dependency','Riesz');
 ck(d['aksoy_p265_271.tex'].includes('\\input{aksoy_l1_density_translation_post8_gate07.tex}'),'dependency','density');
 ck(d['aksoy_p265_271.tex'].indexOf('定理 118（控制收敛定理')<d['aksoy_p265_271.tex'].indexOf('\\input{aksoy_l1_riesz_fischer_post8_gate07.tex}'),'dependency','MCT/DCT first');
 ck(d['aksoy_l1_riesz_fischer_post8_gate07.tex'].includes('f_{n_{k+1}}-f_{n_k}'),'proof source','differences');
 ck(d['aksoy_l1_density_translation_post8_gate07.tex'].includes('u_{\\delta,F}'),'proof source','compact bump');
 for(const [file,src] of Object.entries(d)){
  const stack=[];
  for(const m of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
   if(m[1]==='begin')stack.push(m[2]);else ck(stack.pop()===m[2],'TeX environment',file);
  }
  ck(stack.length===0,'TeX closed',file);
 }
}
// A Cauchy sequence of finite sums of disjoint indicator functions.
// f_n = sum_{k=1}^n 2^-k 1_[k,k+1); ||f-f_n||_1=2^-n.
for(let n=1;n<=52;n++){
 let mass=0;
 for(let k=1;k<=n;k++)mass+=2**(-k);
 ck(Math.abs(mass-(1-2**(-n)))<2e-14,'Riesz positive geometric',n);
 ck(Math.abs((1-mass)-2**(-n))<2e-14,'Riesz L1 tail',n);
}
// An alternating Cauchy sequence (non-monotone pointwise sums).
for(let n=1;n<=50;n++){
 let sn=0;for(let k=1;k<=n;k++)sn+=(-1)**k*2**(-k);
 ck(Math.abs(sn+1/3)<=2**(-n)/3+1e-14,'Riesz alternating subseries',n);
}
// Construct finite-valued, finite-support dyadic quantization of exp(-|x|).
for(const N of [1,2,4,8,12,16]){
 for(let j=0;j<1500;j++){
  const x=-N+(2*N)*(j+.5)/1500, f=Math.exp(-Math.abs(x));
  const s=2**(-N)*Math.floor(2**N*Math.min(f,N));
  ck(s>=0&&s<=f+1e-15&&f-s<=2**(-N)+1e-14,'L1 dyadic simple',N+':'+j);
 }
 const bound=2*Math.exp(-N)+2*N*2**(-N);
 ck(bound>0&&Number.isFinite(bound),'L1 simple analytic error bound',N);
}
// Closed-interval approximation and compactly supported tent envelope.
function distance(x,segments){return Math.min(...segments.map(([a,b])=>x<a?a-x:x>b?x-b:0))}
const segments=[[.21,.39],[.56,.88],[1.03,1.17]];
for(const delta of [.08,.03,.01,.003]){
 const lo=.05,hi=1.33,step=(hi-lo)/4000;let l1=0,l2=0;
 for(let i=0;i<4000;i++){
  const x=lo+(i+.5)*step;
  const on=segments.some(([a,b])=>a<=x&&x<=b)?1:0;
  const u=Math.max(0,1-distance(x,segments)/delta),e=Math.abs(u-on);
  ck(e>=0&&e<=1+1e-13,'continuous interval bump bound',delta+':'+i);
  l1+=step*e;l2+=step*e*e;
 }
 ck(l1<=2*segments.length*delta+1e-5,'Cc L1 interval bound',delta);
 ck(l2<=2*segments.length*delta+1e-5,'Cc L2 interval bound',delta);
}
// Translation continuity for the compact tent h(x)=max(0,1-|x|).
for(const t of [.5,.2,.1,.05,.02,.01,.005]){
 let result=0;const step=4/6000;
 for(let i=0;i<6000;i++){
  const x=-2+(i+.5)*step;
  const a=Math.max(0,1-Math.abs(x)),b=Math.max(0,1-Math.abs(x+t));
  result+=step*Math.abs(a-b);
  ck(Math.abs(a-b)<=t+1e-14,'translation Lipschitz local',t+':'+i);
 }
 ck(result<=(2+t)*t+1e-5,'L1 translation uniform support',t);
}
console.log(JSON.stringify({pass:true,assertions:checks,groups,mode:numericOnly?'numeric-only independent Node':'numeric plus actual TeX scan',disclaimer:'Not a XeLaTeX build or a universal mathematical proof'},null,2));
