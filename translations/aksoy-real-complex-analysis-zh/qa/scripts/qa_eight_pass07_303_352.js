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
const doc=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),"utf8")]));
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

// 第3.15--3.19图数学与图稿门禁：exp在半开基本带上单射，像为C*。
const expFigure=doc["aksoy_figures_313_320.tex"];
for(const label of ["fig:3-15","fig:3-16","fig:3-17","fig:3-18","fig:3-19"])
 check(expFigure.split("\\label{"+label+"}").length===2,
       "exponential figure label unique",label);
check(expFigure.includes("半开竖直线段 $z=a+it$") &&
      expFigure.includes("$-\\pi<t\\le\\pi$") &&
      expFigure.includes("(-1.25,0) circle (2.6pt)"),
      "exponential figure boundary and image endpoints","3.16");
check(expFigure.includes("\\fill[white] (.85,-1.35) circle") &&
      expFigure.includes("\\fill[chapnavy] (.85,1.35) circle"),
      "exponential figure open/closed endpoints","3.16");
check(expFigure.includes("并非指数像中被删除的射线"),
      "Riemann surface cut distinguished from image","3.19");
const circleExp=(a,t)=>[Math.exp(a)*Math.cos(t),Math.exp(a)*Math.sin(t)];
const cdist=(u,v)=>Math.hypot(u[0]-v[0],u[1]-v[1]);
for(const a of [-2,-.4,0,.75,2]) {
  const radius=Math.exp(a);
  for(let j=0;j<401;j++) {
    const t=-Math.PI+2*Math.PI*(j+1)/401;
    const z=circleExp(a,t);
    check(Math.abs(Math.hypot(...z)-radius)<2e-14,
          "vertical segment maps to circle",a+":"+j);
    const raw=Math.atan2(z[1],z[0]);
    const recovered=raw<=-Math.PI+1e-14?Math.PI:raw;
    check(cdist(z,circleExp(a,recovered))<2e-14 &&
          recovered>-Math.PI-1e-13 && recovered<=Math.PI+1e-13,
          "half-open representative recovers circle point",a+":"+j);
  }
  check(cdist(circleExp(a,-Math.PI),circleExp(a,Math.PI))<2e-14,
        "excluded bottom and included top have same image",a);
}
for(let j=1;j<=400;j++) {
 const a=-1.6+j/100, z=circleExp(a,1.13);
 check(Math.abs(Math.hypot(...z)-Math.exp(a))<2e-13,
       "horizontal line maps to a ray",j);
 check(Math.abs(Math.hypot(...circleExp(a,5.72))-Math.exp(a))<2e-13,
       "exponential modulus fixed on vertical line",j);
}

console.log(JSON.stringify({pass:true,count,groups,round:"7/8",originalPdfPages:"303-352"},null,2));
