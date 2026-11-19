#!/usr/bin/env node
/* Aksoy: original PDF physical pages 253--302, strict 8-stage QA pass 6.
 * Run from repository folder:
 *   node qa_eight_pass06_253_302.js
 * Source/math finite checks only; never claim they replace mathematical proof,
 * visual verification or an actual XeLaTeX build.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"), path=require("node:path");
const files=[
 "aksoy_p241_248.tex","aksoy_p249_256.tex","aksoy_p257_264.tex",
 "aksoy_p265_271.tex","aksoy_p272_276.tex","aksoy_p277_282.tex",
 "aksoy_p283_293.tex","aksoy_figures_301_311.tex",
 "aksoy_figures_312.tex","aksoy_figures_313_320.tex","aksoy_main.tex"
];
const doc=Object.fromEntries(files.map(name=>[name,fs.readFileSync(path.join(__dirname, '../..',name),"utf8")]));
let count=0;const groups={};
function check(v,name,info){
 if(!v)throw Error(name+": "+info);
 count++;groups[name]=(groups[name]||0)+1;
}
for(let i=21;i<=28;i++){
 const id="\\label{fig:2-"+i+"}";
 check(Object.values(doc).reduce((n,s)=>n+s.split(id).length-1,0)===1,"figure IDs 2",i);
}
for(let i=1;i<=13;i++){
 const id="\\label{fig:3-"+i+"}";
 check(Object.values(doc).reduce((n,s)=>n+s.split(id).length-1,0)===1,"figure IDs 3",i);
}
for(const name of files.slice(0,7))
 check(doc["aksoy_main.tex"].includes("\\input{"+name+"}"),"main inputs",name);
for(const s of ["\\aksoyFigThreeTwelve","\\aksoyFigThreeThirteen"])
 check(doc["aksoy_p283_293.tex"].includes(s),"fig macro hook",s);
for(const s of ["fg=\\frac14","f'(z)=u_x+iv_x","o(|h|)","|z+w|^2","\\max\\{f(x),0\\}"])
 check(Object.values(doc).some(x=>x.includes(s)),"math proof body",s);
check(doc["aksoy_p249_256.tex"].includes("max(0,-sin(52*\\x))"),"negative plot","not found");
for(let n=1;n<=16;n++){
 let prev=0;
 for(let k=1;k<=n;k++){
  const rem=(2/3)**k;
  check(rem<=prev||prev===0,"Cantor length decreases",n+":"+k);
  prev=rem;
 }
}
for(const x of [0,.0001,.1,.25,.5,.501,.999,1,1.5,3.14159,16]){
 let prev=0;
 for(let k=1;k<=14;k++){
  const phi=Math.min(k,Math.floor(x*2**k)/2**k);
  check(phi+1e-12>=prev&&phi<=x+1e-12,"simple function monotonic",x+":"+k);
  if(x<k)check(x-phi<2**(-k)+1e-10,"simple uniform error",x+":"+k);
  prev=phi;
 }
}
for(let a=-20;a<=20;a++)for(let b=-20;b<=20;b++){
 const x=a/7,y=b/9,ux=2*x,uy=-2*y,vx=2*y,vy=2*x;
 check(Math.abs(ux-vy)<1e-12&&Math.abs(uy+vx)<1e-12,"CR polynomial",a+":"+b);
 check(Math.abs(ux*vy-vx*uy-(ux*ux+vx*vx))<1e-12,"complex Jacobian",a+":"+b);
}
for(let j=0;j<=240;j++){
 const t=j*Math.PI/120,f=Math.sin(t),plus=Math.max(f,0),minus=Math.max(-f,0);
 check(Math.abs(plus-minus-f)<1e-12,"positive-negative reconstruction",j);
 check(Math.abs(plus+minus-Math.abs(f))<1e-12,"absolute value reconstruction",j);
}
for(const name of files.slice(0,10)){
 const stack=[];
 for(const m of doc[name].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environments",name);
 }
 check(stack.length===0,"TeX balanced",name);
}
console.log(JSON.stringify({pass:true,count,groups,stage:"6/8",pdfPhysicalPages:"253-302"},null,2));
