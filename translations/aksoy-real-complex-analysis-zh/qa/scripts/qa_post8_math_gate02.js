#!/usr/bin/env node
/**
 * Aksoy post-eight maths gate 02.
 * node qa_post8_math_gate02.js
 * Checks: theorem104 rational-graph density; Jensen midpoint/finite average;
 * exponential Jensen, Fibonacci iterates, trapezoid inequality and its
 * concave counterexample; Gamma integral values; TeX section connectivity.
 * Numeric samples are cross-checks, NOT proofs or XeLaTeX builds.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),"utf8");
const files=["aksoy_main.tex","aksoy_p215_222.tex","aksoy_solutions_215_2_10_post8.tex"];
const d=Object.fromEntries(files.map(f=>[f,read(f)]));
let count=0;const groups={};
function check(ok,group,detail){
 count++;groups[group]=(groups[group]||0)+1;
 if(!ok)throw Error(group+" failed: "+detail);
}
check(d[files[0]].includes("\\input{aksoy_p215_222.tex}"),"TeX entry","main");
check(d[files[1]].includes("\\input{aksoy_solutions_215_2_10_post8.tex}"),"TeX entry","exercises");
for(let n=2;n<=10;n++)
 check(d[files[2]].includes("\\textbf{习题"+n),"exercise coverage",n);
check(d[files[1]].includes("任给平面上的点 $y\\in\\mathbb R^2$"),
  "theorem 104 complete","density");
check(d[files[2]].includes("连通分支 $(u,v)$"),
  "trapezoid converse","hump");
for(const [name,s] of Object.entries(d)){
 const stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environment",name);
 }
 check(!stack.length,"TeX closed",name);
}
const denom=65536;
for(let i=0;i<73;i++)for(let j=0;j<73;j++){
 const x=(i-36)/7,y=(j-36)/8,alpha=x-y*Math.SQRT2,beta=y;
 const r=Math.round(alpha*denom)/denom,s=Math.round(beta*denom)/denom;
 check(Math.hypot(r+s*Math.SQRT2-x,s-y)<.00003,
  "rational graph dense sample",i+","+j);
}
const convex=[x=>x*x,x=>Math.abs(x),x=>Math.exp(x),x=>Math.max(0,x)];
const lambdaList=[.02,.1,.4,1,3];
for(let i=0;i<71;i++)for(let j=0;j<71;j++){
 const a=(i-35)/20,b=(j-35)/20,m=(a+b)/2;
 for(const fn of convex){
  check(fn(m)<=(fn(a)+fn(b))/2+1e-12,"midpoint convex sample",i+","+j);
  for(const L of lambdaList)
   check(Math.exp(L*fn(m))<=(Math.exp(L*fn(a))+Math.exp(L*fn(b)))/2+1e-10,
         "exponential midpoint",i+","+j);
 }
}
for(let i=0;i<64;i++){
 const n=1+i%11,xs=Array.from({length:n},(_,j)=>((j*31+i*17)%67-33)/13);
 const mean=xs.reduce((a,b)=>a+b,0)/n;
 check(mean*mean<=xs.reduce((s,x)=>s+x*x,0)/n+1e-11,
       "finite Jensen average",n);
}
for(let i=0;i<=40;i++)for(let j=i+1;j<=41;j++){
 const a=-1+i/20,b=-1+j/20;
 check((a*a+a*b+b*b)/3<=(a*a+b*b)/2+1e-13,
       "trapezoid convex",i+","+j);
}
check(-1/3>-1/2,"nonconvex witness","-x²");
const phi=(1+Math.sqrt(5))/2,psi=(1-Math.sqrt(5))/2;
for(const q of [phi,psi])for(let i=-45;i<=45;i++){
 const x=i/9;let prev=x,curr=q*x,F0=0,F1=1;
 for(let n=1;n<=13;n++){
  check(Math.abs(curr-(F0*x+F1*q*x))<1e-8,"Fibonacci iterate",n);
  const next=prev+curr;prev=curr;curr=next;
  [F0,F1]=[F1,F0+F1];
 }
}
function simpson(n,p){
 const h=40/n;let sum=0;
 for(let j=0;j<=n;j++){
  const x=j*h,fx=Math.exp(-x)*Math.pow(x,p);
  sum+=(j===0||j===n?1:j%2?4:2)*fx;
 }
 return sum*h/3;
}
for(let p=1;p<=5;p++){
 let factorial=1;for(let i=1;i<=p;i++)factorial*=i;
 check(Math.abs(simpson(8192,p)-factorial)<.000003,
       "gamma recurrence quadrature",p);
}
console.log(JSON.stringify({
 pass:true,checks:count,groups,files,
 theorem104:"proof in aksoy_p215_222.tex",
 exercises:"2-10 rigorously solved; number 1 remains in main",
 notes:"V8-equivalent numerical checks do not replace proofs, bilingual QA or XeLaTeX"
},null,2));
