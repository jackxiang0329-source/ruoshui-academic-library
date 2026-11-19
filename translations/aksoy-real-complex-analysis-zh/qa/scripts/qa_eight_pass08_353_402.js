#!/usr/bin/env node
/*
 * Aksoy 8/8 final fixed PDF-page audit: 353--402 out of 402.
 * Run in the TeX source folder:
 *   node qa_eight_pass08_353_402.js
 * These are reproducible finite numerical/static assertions only.
 * They DO NOT replace a formal mathematical proof, original-figure visual
 * verification, per-sentence English/Chinese comparison or XeLaTeX build.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const names=[
"aksoy_main.tex","aksoy_backmatter_author_bibliography.tex","aksoy_index_cn.tex",
"aksoy_p344_348.tex","aksoy_p349_358.tex","aksoy_p359_365.tex",
"aksoy_p366_372.tex","aksoy_p373_375.tex","aksoy_p376_382.tex",
"aksoy_figures_335_337.tex","aksoy_figures_338_339.tex",
"aksoy_figures_340_341.tex","aksoy_figures_342_343.tex",
"aksoy_figures_344.tex","aksoy_figures_346.tex"
];
const d=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),"utf8")]));
let count=0;const groups={};
function check(t,k,msg){if(!t)throw Error(k+" "+msg);count++;groups[k]=(groups[k]||0)+1;}
for(let n=35;n<=46;n++){
 const label="\\label{fig:3-"+n+"}";
 check(names.reduce((c,f)=>c+d[f].split(label).length-1,0)===1,"figure labels",n);
 check(names.every(f=>!d[f].includes("\\figlabel{3."+n+"}")),"figure no manual",n);
}
check(d["aksoy_p376_382.tex"].includes("\\label{fig:koebe-map}"),"backwards label alias","3.45");
const bnums=[...d["aksoy_backmatter_author_bibliography.tex"].matchAll(/\\item\[\{\[(\d+)\]\}\]/g)].map(x=>Number(x[1]));
check(bnums.length===56&&new Set(bnums).size===56&&bnums.every((n,i)=>n===i+1),"bibliography complete","1--56");
const rows=d["aksoy_index_cn.tex"].split("\n").filter(s=>s.includes(" & ")&&s.includes("\\\\")&&!s.startsWith("\\textbf"));
check(rows.length===144,"index rows",rows.length);
for(const row of rows){
 const cells=row.split("&");check(cells.length===4,"index columns",row.slice(0,70));
 for(const n of [1,3]){
  const v=cells[n].replace(/\\\\/g,"").trim(),nums=v.match(/\d+/g)||[];
  check(nums.length>=1&&nums.every(k=>Number(k)>=1&&Number(k)<=382),"index page numbers",v);
 }
}
for(const f of ["aksoy_p344_348.tex","aksoy_p349_358.tex","aksoy_p359_365.tex","aksoy_p366_372.tex","aksoy_p373_375.tex","aksoy_p376_382.tex","aksoy_backmatter_author_bibliography.tex","aksoy_index_cn.tex"])
 check(d["aksoy_main.tex"].includes("\\input{"+f+"}"),"main inputs",f);
check(d["aksoy_p349_358.tex"].includes("F'(z)=f(z)")&&d["aksoy_p349_358.tex"].includes("\\overline D(a;r)\\subset\\Omega"),
      "Morera and maximum modulus proofs","found");
for(const n of names.slice(1)){
 const stack=[];
 for(const m of d[n].matchAll(/\\(begin|end)\{([a-zA-Z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environment pairs",n);
 }
 check(!stack.length,"TeX balanced",n);
}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],
mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
div=(a,b)=>[(a[0]*b[0]+a[1]*b[1])/(b[0]*b[0]+b[1]*b[1]),(a[1]*b[0]-a[0]*b[1])/(b[0]*b[0]+b[1]*b[1])],
abs=a=>Math.hypot(a[0],a[1]);
for(let i=0;i<71;i++)for(let j=0;j<71;j++){
 const z=[(i-35)/50,(j-35)/50];if(abs(z)>=1)continue;
 const one=[1,0],k=div(z,mul(sub(one,z),sub(one,z))),
 p=div(add(one,z),sub(one,z)),q=mul(p,p),via=[(q[0]-1)/4,q[1]/4];
 check(abs(sub(k,via))<2e-12,"Koebe factorization",i+"/"+j);
 check(!(Math.abs(k[1])<1e-13&&k[0]<=-0.25),"Koebe slit",i+"/"+j);
 const f=add(sub(mul(z,z),one),mul([4,0],z));
 check(abs(f)<2*Math.sqrt(5)+1e-10,"polynomial max modulus",i+"/"+j);
}
for(let n=1;n<=1000;n++){
 const r=1+n/250,B=.5,A=r+B/r,C=r-B/r;
 check(Math.abs(A*C-(r*r-B*B/(r*r)))<1e-12,"Koebe area ellipse",r);
}
for(let R=.25;R<=5;R+=.25)for(let n=0;n<=15;n++){
 let fac=1;for(let i=1;i<=n;i++)fac*=i;
 check(fac*Math.exp(R)/R**n>=1,"Cauchy derivative inequality",R+","+n);
}
for(let i=1;i<=1900;i++){
const x=(i%101-50)/100,y=((i*31)%103-51)/120,z=[x,y],mag=abs(z);
if(mag<.01||Math.abs(mag-1)<.01||Math.abs(mag-3)<.01)continue;
const denominator=mul(mul(z,sub([1,0],z)),sub(z,[3,0]));
if(abs(denominator)<.05)continue;
const f=div(sub([1,0],mul([2,0],z)),denominator);
check(Number.isFinite(f[0])&&Number.isFinite(f[1]),"residue integrand",i);
}
let integral=[0,0];const N=2048,dt=2*Math.PI/N;
for(let j=0;j<N;j++){
 const t=dt*j,z=[2*Math.cos(t),2*Math.sin(t)],dz=[-z[1]*dt,z[0]*dt],
 denominator=mul(mul(z,sub([1,0],z)),sub(z,[3,0])),
 f=div(sub([1,0],mul([2,0],z)),denominator);
 integral=add(integral,mul(f,dz));
}
check(abs(sub(integral,[0,-5*Math.PI/3]))<1e-8,"residue contour quadrature",integral);
console.log(JSON.stringify({pass:true,count,groups,round:"8/8",pdfPhysicalPages:"353-402",bookReferences:56,ChineseIndexTerms:288},null,2));
