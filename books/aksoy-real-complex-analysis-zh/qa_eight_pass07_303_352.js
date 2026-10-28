#!/usr/bin/env node
/* Aksoy strict QA pass 7/8: original PDF physical 303--352 (printed 293--342).
 * Run from this directory: node qa_eight_pass07_303_352.js
 * This is a finite-sample source/math check, not formal proof or XeLaTeX.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
const names=[
 "aksoy_p283_293.tex","aksoy_p294_302.tex","aksoy_p303_310.tex",
 "aksoy_p311_314.tex","aksoy_p315_322.tex","aksoy_p323_331.tex",
 "aksoy_p332_338.tex","aksoy_p339_343.tex","aksoy_figures_314.tex",
 "aksoy_figures_313_320.tex","aksoy_figures_321_324.tex",
 "aksoy_figures_325_327.tex","aksoy_figures_329.tex",
 "aksoy_figures_331_334.tex","aksoy_solutions_303_1_13_eightpass.tex",
 "aksoy_main.tex"
];
const doc=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,n),"utf8")]));
let count=0;const groups={};
function check(v,c,d){if(!v)throw Error(c+": "+d);count++;groups[c]=(groups[c]||0)+1;}
for(let j=14;j<=34;j++){
 const label="\\label{fig:3-"+j+"}";
 check(Object.values(doc).reduce((a,s)=>a+s.split(label).length-1,0)===1,"unique figure label",j);
 check(Object.values(doc).every(s=>!s.includes("\\figlabel{3."+j+"}")),"no manual figure number",j);
}
for(let n=1;n<=13;n++)
 check(doc["aksoy_solutions_303_1_13_eightpass.tex"].includes("\\textbf{第"+n+"题"),"exercise 1-13",n);
check(doc["aksoy_p303_310.tex"].includes("\\input{aksoy_solutions_303_1_13_eightpass.tex}"),"proof included","yes");
check(!doc["aksoy_p303_310.tex"].includes("\\input{aksoy_figures_313_320.tex}"),"no repeat image import","yes");
for(const n of names.slice(0,8))
 check(doc["aksoy_main.tex"].includes("\\input{"+n+"}"),"main module",n);
for(const n of names.slice(0,15)){
 const stack=[];
 for(const m of doc[n].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else check(stack.pop()===m[2],"TeX environment",n);
 }
 check(stack.length===0,"TeX environment sealed",n);
}
for(let i=-20;i<=20;i++)for(let j=1;j<=40;j++){
 const x=i/3,y=j/8;
 const den=x*x+(y+1)**2,num=x*x+(y-1)**2;
 check(num<den,"Cayley half-plane into unit disc",i+":"+j);
 const xx=(i/20)*Math.PI/2,yy=j/10;
 const a=Math.sin(xx)*Math.cosh(yy),b=Math.cos(xx)*Math.sinh(yy),v=a*a+b*b;
 check(v+1e-11>=Math.sinh(yy)**2&&v<=Math.cosh(yy)**2+1e-11,"complex sine bounds",i+":"+j);
}
for(let j=0;j<=512;j++){
 const t=(Math.PI/4)*j/512;
 check(Math.sin(2*t)+1e-12>=4*t/Math.PI,"outer arc sine bound",j);
}
const a=[.1,-.06];
for(let n=2;n<=120;n++){
 a.push(-(6*a[n-1]+a[n-2])/10);
 check(Math.abs(10*a[n]+6*a[n-1]+a[n-2])<1e-13,"Taylor coefficient recurrence",n);
}
for(let n=101;n<=120;n++){
 const root=Math.abs(a[n])**(1/n);
 check(root<1/Math.sqrt(10)+.03&&root>.2,"Taylor growth radius",n);
}
for(let i=1;i<=700;i++){
 const real=(i%71-35)/100,imag=((i*17)%73-36)/110;
 let ar=1,ai=0,tr=1,ti=0;
 for(let j=1;j<=55;j++){
  const nr=tr*real-ti*imag,ni=tr*imag+ti*real;
  tr=nr;ti=ni;ar+=tr;ai+=ti;
 }
 const den=(1-real)**2+imag**2;
 check(Math.abs(ar-(1-real)/den)+Math.abs(ai-imag/den)<1e-7,
       "complex geometric power series",i);
}
console.log(JSON.stringify({pass:true,count,groups,round:"7/8",originalPdfPages:"303-352"},null,2));
