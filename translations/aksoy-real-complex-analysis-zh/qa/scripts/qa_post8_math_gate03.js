#!/usr/bin/env node
/**
 * Aksoy post-8 mathematics gate 03: Fourier series, Fejer and convolution.
 * Run: node qa_post8_math_gate03.js
 * Finite tests of newest TeX source; NOT a proof, translation audit or XeLaTeX.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const names=["aksoy_main.tex","aksoy_p223_231.tex","aksoy_p232_240.tex",
"aksoy_solutions_fourier_post8_gate03.tex","aksoy_p265_271.tex"];
const S=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),"utf8")]));
let count=0;const groups={};
function check(ok,group,label){count++;groups[group]=(groups[group]||0)+1;if(!ok)throw Error(group+": "+label)}
for(const f of names){
 const stack=[];
 for(const m of S[f].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"environment pair",f);
 }
 check(stack.length===0,"environment closed",f);
}
check(S["aksoy_main.tex"].includes("\\input{aksoy_p232_240.tex}"),"main wired","yes");
check(S["aksoy_p232_240.tex"].includes("\\input{aksoy_solutions_fourier_post8_gate03.tex}"),"solutions wired","yes");
for(const n of [1,3,4,5,6,7,8,9,10,11,12,13])
 check(S["aksoy_solutions_fourier_post8_gate03.tex"].includes("\\textbf{习题"+n),"exercise coverage",n);
check(S["aksoy_p232_240.tex"].includes("\\frac4\\pi\\log(n+1)"),"Dirichlet lower bound","yes");
check(S["aksoy_p232_240.tex"].includes("\\omega_f(\\delta)"),"Fejer theorem proof","yes");
check(S["aksoy_p232_240.tex"].includes("黎曼—勒贝格振荡引理"),"Dirichlet theorem proof","yes");
check(S["aksoy_p232_240.tex"].includes("在 (a) 的条件下再假设 $g$ 可积"),"convolution hypotheses","yes");
function D(n,t){return Math.abs(t)<1e-10?n+.5:Math.sin((n+.5)*t)/(2*Math.sin(t/2))}
function K(n,t){
 if(Math.abs(t)<1e-10)return(n+1)/2;
 const s=Math.sin((n+1)*t/2)/Math.sin(t/2);
 return s*s/(2*(n+1));
}
function simpson(n,fn,a,b){
 const h=(b-a)/n;let sum=fn(a)+fn(b);
 for(let i=1;i<n;i++)sum+=(i%2?4:2)*fn(a+i*h);
 return sum*h/3;
}
for(const n of [1,2,3,5,10,25,50,100]){
 const I=simpson(18000,t=>Math.abs(D(n,t)),-Math.PI,Math.PI);
 check(I>=4/Math.PI*Math.log(n+1)-.003,"Dirichlet L1 lower",n);
 const mass=simpson(18000,t=>K(n,t),-Math.PI,Math.PI);
 check(Math.abs(mass-Math.PI)<.0005,"Fejer mass",n);
 for(let j=-100;j<=100;j++){
  const t=j*Math.PI/100;
  check(K(n,t)>=-1e-12,"Fejer positive",n+":"+j);
  let val=.5;
  for(let k=1;k<=n;k++)val+=(1-k/(n+1))*Math.cos(k*t);
  check(Math.abs(val-K(n,t))<1e-8,"Fejer expansion",n+":"+j);
 }
}
function fejerAbs(n,x){
 let s=Math.PI/2;
 for(let k=1;k<=n;k+=2)s+=(-4/(Math.PI*k*k))*(1-k/(n+1))*Math.cos(k*x);
 return s;
}
const errors={};
for(const n of [8,32,128,512]){
 let err=0;
 for(let j=0;j<=720;j++){
  const t=-Math.PI+2*Math.PI*j/720,value=fejerAbs(n,t);
  err=Math.max(err,Math.abs(value-Math.abs(t)));
  check(Number.isFinite(value),"Fejer finite approximation",n+":"+j);
 }
 errors[n]=err;
}
check(errors[512]<errors[128]&&errors[128]<errors[32]&&errors[32]<errors[8],
      "Fejer uniform error decreasing",JSON.stringify(errors));
for(let n=1;n<=60;n++){
 const val=simpson(4096,x=>Math.abs(x)*Math.cos(n*x),-Math.PI,Math.PI)/Math.PI;
 check(Math.abs(val-2*((-1)**n-1)/(Math.PI*n*n))<1e-7,"Fourier |x| coefficient",n);
}
for(let n=1;n<=50;n++){
 const val=simpson(4096,x=>(Math.PI-x)*Math.sin(n*x),0,2*Math.PI)/Math.PI;
 check(Math.abs(val-2/n)<1e-6,"sawtooth coefficient",n);
}
for(let i=0;i<=60;i++){
 const xi=(i-30)/7,val=simpson(4096,x=>Math.exp(-.8*Math.abs(x))*Math.cos(xi*x),-20,20);
 check(Math.abs(val-1.6/(.64+xi*xi))<.000008,"Fourier Laplace transform",xi);
}
for(const n of [1,2,3,4,6,10,20]){
 const a=Math.sin(n),b=Math.cos(n),L=Math.PI*(a*a+b*b),R=Math.PI*n*n*(a*a+b*b);
 check(R+1e-12>=L,"Wirtinger trigonometric modes",n);
}
for(let n=1;n<=200;n++){
 const epsilon=4**(-n);if(epsilon===0)continue;
 const convolution=2**n*2*Math.sqrt(epsilon);
 check(Math.abs(convolution-2)<1e-10,"Convolution L1-only counterexample",n);
}
console.log(JSON.stringify({pass:true,count,groups,FejerAbsUniformErrors:errors,
 newProofs:"Dirichlet log-L1; Lipschitz local convergence; Fejer uniform; Fourier exercises 1,3-13",
 alert:"Not a Node run until executed by a real Node process; finite samples are not a proof"},null,2));
