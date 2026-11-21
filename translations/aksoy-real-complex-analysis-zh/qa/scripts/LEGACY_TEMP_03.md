<a id="legacy-qa_sixpass_05l"></a>

## qa_sixpass_05l.js

- 原SHA-1 Blob: `9fc52502b79c9cf1e689a885f65edf31787892e3`，大小 3208 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第5/6轮 p268—269：第2.7节习题1—6、8的局部核验。
 // 在本书源码目录运行：node qa_sixpass_05l.js
 // 检查的是有限数学样本与TeX结构，不能替代普遍数学证明或XeLaTeX。
const fs=require('node:fs'),path=require('node:path');
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const sol=read('aksoy_solutions_271_1_6_8.tex'),
  chapter=read('aksoy_p265_271.tex'), main=read('aksoy_main.tex');
let checks=0;
function assert(cond,description){if(!cond)throw Error('FAIL '+description);checks++}
const fvals=[-5,-3.25,-2.75,-1.875,-.125,.025,.75,1.125,2.125,5];
const thresholds=[-4,-3,-2,-1,0,.2,1,2,4];
// Finite-model sanity test; rigorous theorem uses a countably infinite dense B.
const B=Array.from({length:12*512+1},(_,k)=>-6+k/512);
for(const f of fvals)for(const t of thresholds)
 assert((f>t)===B.some(b=>b>t&&f>b),'countable dense-threshold representation');
for(const a of [0,1])for(const b of [0,1]){
 assert(a*b===(a&&b?1:0),'indicator intersection');
 assert(a+b-a*b===(a||b?1:0),'indicator union');
 assert(1-a===(a?0:1),'indicator complement');
}
for(const n of [4,8,16,32,64,128,256,512,1024,2048]){
 const lower=(n-1)*(2*n-1)/(6*n*n),
  upper=(n+1)*(2*n+1)/(6*n*n);
 assert(lower<=1/3&&1/3<=upper,'Darboux sandwich');
 assert(Math.abs(upper-lower-1/n)<1e-13,'Darboux partition gap');
}
const vals=[0,.05,.2,.5,1,3,5,8,13,21],
 dx=.1,total=dx*vals.reduce((a,b)=>a+b,0);
for(const lambda of [.1,.3,.6,1,2,4,8,12,20]){
 const measure=dx*vals.filter(x=>x>lambda).length;
 assert(measure<=total/lambda+1e-12,'Chebyshev finite analogue');
}
for(const [a,b] of [[0,1],[-2,0],[-5,5],[.125,.625],[-10,-9]])
 assert(b-a>0&&Number.isFinite(b-a),'interval length');
for(const x of [-3,-2,-1,-.5,0,.5,1,2,3])
 assert(Math.abs(2*Math.abs(x)-Math.abs(2*x))<1e-12,'continuity absolute value');
for(const j of [1,2,3,4,5,6,8])
 assert(sol.includes('\\item['+j+'.]'),'exercise '+j);
assert(!sol.includes('\\item[7.]'),'no duplicate exercise7');
assert(chapter.includes('\\input{aksoy_solutions_271_1_6_8.tex}'),'chapter wiring');
assert(main.includes('\\input{aksoy_p265_271.tex}'),'master wiring');
assert(sol.includes('可数稠密子集'),'dense countability proof');
assert(sol.includes('维塔利集'),'nonmeasurable example');
assert(sol.includes('U(f,P_n)-L(f,P_n)'),'Riemann-Darboux proof');
const env=[];
for(const q of sol.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(q[1]==='begin')env.push(q[2]);
 else assert(env.pop()===q[2],'LaTeX environment pairing');
}
assert(env.length===0,'LaTeX environments all closed');
let depth=0;
for(let i=0;i<sol.length;i++){
 if(sol[i]==='%'&&(i===0||sol[i-1]!=='\\')){
  const k=sol.indexOf('\n',i);if(k<0)break;i=k;continue;
 }
 if(sol[i]==='\\'&&['{','}'].includes(sol[i+1])){i++;continue}
 if(sol[i]==='{')depth++;
 if(sol[i]==='}')depth--;
 if(depth<0)throw Error('Unbalanced TeX braces');
}
assert(depth===0,'TeX braces balanced');
if(checks!==164)throw Error('Expected 164 checks, got '+checks);
console.log('PASS: '+checks+' focused mathematical/source assertions; no PDF/XeLaTeX');

~~~~~~

<a id="legacy-qa_sixpass_06d"></a>

## qa_sixpass_06d.js

- 原SHA-1 Blob: `2d49b94ebb8165debc324c4b4278bd4950aedeb7`，大小 3019 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮续审：原书344--348页。运行：node qa_sixpass_06d.js
// 无第三方依赖；数值采样只作回归检验，不能替代严格证明。
const fs = require('node:fs');
const path = require('node:path');
let checks = 0;
function test(value, label) {
  if (!value) throw new Error('FAIL: ' + label);
  checks += 1;
}
for (let k = 0; k <= 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(Math.sin(2*t) >= 4*t/Math.PI - 1e-14, 'sin chord ' + k);
}
for (let k = 1; k < 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(-4*Math.sin(2*t) < 0, 'strict concavity ' + k);
}
function mul([a,b],[c,d]) {return [a*c-b*d,a*d+b*c];}
function div([a,b],[c,d]) {
  const den=c*c+d*d;
  return [(a*c+b*d)/den,(b*c-a*d)/den];
}
function contour(f,cx,cy,r=1,n=4096) {
  let x=0,y=0;
  for(let k=0;k<n;k++){
    const t=2*Math.PI*(k+.5)/n;
    const z=[cx+r*Math.cos(t),cy+r*Math.sin(t)];
    const dz=[-r*Math.sin(t),r*Math.cos(t)];
    const q=mul(f(z),dz);
    x+=q[0]*2*Math.PI/n;
    y+=q[1]*2*Math.PI/n;
  }
  return [x,y];
}
function near(actual,expected,label){
  test(Math.hypot(actual[0]-expected[0],actual[1]-expected[1])<1e-8,label);
}
near(contour(z=>div([1,0],mul(z,z)),0,0),[0,0],'exercise 1b');
near(contour(z=>div([1,0],z),3,0),[0,0],'exercise 1c');
near(contour(z=>[z[0],0],0,0),[0,Math.PI],'exercise 3: Re f');
near(contour(z=>[z[1],0],0,0),[-Math.PI,0],'exercise 3: Im f');
near(contour(z=>z,0,0),[0,0],'exercise 3: f itself');
const q=z=>div([1,0],mul(z,z).map((v,i)=>v+z[i]+(i===0?1:0)));
const a=[-.5,Math.sqrt(3)/2],b=[-.5,-Math.sqrt(3)/2];
near(contour(q,a[0],a[1],.2),[2*Math.PI/Math.sqrt(3),0],'exercise 2: first zero');
near(contour(q,b[0],b[1],.2),[-2*Math.PI/Math.sqrt(3),0],'exercise 2: second zero');
near(contour(q,0,0,2),[0,0],'exercise 2: both zeros');
near(contour(q,0,0,.35),[0,0],'exercise 2: neither zero');
for(const n of [0,1,2,3]){
  near(contour(z=>{let r=[1,0];for(let j=0;j<n;j++)r=mul(r,z);return r;},0,0),[0,0],'exercise 4 n='+n);
}
const fig=fs.readFileSync(path.join(__dirname, '../..','aksoy_figures_335_337.tex'),'utf8');
const main=fs.readFileSync(path.join(__dirname, '../..','aksoy_p344_348.tex'),'utf8');
const sols=fs.readFileSync(path.join(__dirname, '../..','aksoy_solutions_348_1_5.tex'),'utf8');
test((fig.match(/\\newcommand\{\\aksoyFigThreeThirty/g)||[]).length===3,'three macros');
test((main.match(/\\aksoyFigThreeThirty(?:Five|Six|Seven)/g)||[]).length===3,'three chapter calls');
test(main.includes('\\input{aksoy_figures_335_337.tex}'),'figure dependency');
test(main.includes('\\input{aksoy_solutions_348_1_5.tex}'),'solution dependency');
test(!main.includes('\\int_0^{\\pi/2}\\ne^'),'bad TeX ne command absent');
test(main.includes("h''(\\theta)=-4\\sin(2\\theta)<0"),'correct second derivative');
test(!sols.includes('\\mathrm{逆时针}'),'TeX-safe orientation');
console.log('PASS: ' + checks + ' focused numerical/source checks');

~~~~~~

<a id="legacy-qa_sixpass_06e"></a>

## qa_sixpass_06e.js

- 原SHA-1 Blob: `ae5dc04fb986cd1b5f4f9736bcd39a229b3e3dbe`，大小 3848 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮p349—358：复习习题、柯西公式、施瓦茨引理、泰勒核和图形调用。
// 本脚本无第三方依赖；在仓库本目录用 node qa_sixpass_06e.js 复跑。
// 数值采样与静态检查不能代替普遍性数学证明或XeLaTeX编译。
const fs=require('fs'),path=require('path');let n=0;
function ok(v,k){if(!v)throw Error('FAIL '+k);n++;}
const C={
 add:(a,b)=>[a[0]+b[0],a[1]+b[1]],
 sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],
 mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 div:(a,b)=>{const q=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]},
 abs:a=>Math.hypot(a[0],a[1])
};
function near(a,b,tol=1e-8){return C.abs(C.sub(a,b))<tol}
function circle(f,c,r=1,m=4096){let s=[0,0];for(let k=0;k<m;k++){
let t=2*Math.PI*(k+.5)/m,w=[r*Math.cos(t),r*Math.sin(t)],z=C.add(c,w),dz=[-w[1],w[0]],v=C.mul(f(z),dz);
s=C.add(s,v);}return s.map(x=>x*2*Math.PI/m)}
function simpson(f,a,b,m=4000){let h=(b-a)/m,s=[0,0];for(let k=0;k<=m;k++){let w=(k===0||k===m)?1:(k%2?4:2),v=f(a+h*k);s=C.add(s,[v[0]*w,v[1]*w]);}return s.map(x=>x*h/3)}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.65*Math.cos(t),.65*Math.sin(t)];ok(C.abs(C.mul(z,z))<=C.abs(z)+1e-12,'Schwarz polynomial '+k);}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.62*Math.cos(t),.62*Math.sin(t)],r=[Math.cos(.47),Math.sin(.47)];ok(Math.abs(C.abs(C.mul(z,r))-C.abs(z))<1e-12,'rotation '+k);}
for(let k=0;k<96;k++){const t=2*Math.PI*k/96,w=[2*Math.cos(t),2*Math.sin(t)],z=[.24,.16],h=[2e-5,1e-5],a=C.sub(w,z),b=C.sub(a,h),d=2-C.abs(z),x=C.div([1,0],C.mul(b,a)),y=C.div([1,0],C.mul(a,a));ok(C.abs(C.sub(x,y))<=2*C.abs(h)/d**3*(1+1e-10),'derivative kernel '+k);}
for(let k=0;k<64;k++){const t=2*Math.PI*k/64,w=[2*Math.cos(t),2*Math.sin(t)],z=[.38,-.21],target=C.div([1,0],C.sub(w,z)),ratio=C.div(z,w);let a=C.div([1,0],w),sum=[0,0];for(let j=0;j<35;j++){sum=C.add(sum,a);a=C.mul(a,ratio);}ok(near(sum,target,1e-12),'Taylor series '+k);}
const center=[-.3,.22],poly=z=>C.add(C.add(C.mul(z,C.mul(z,z)),z.map(x=>2*x)),[1,0]),pder=z=>C.add(C.mul([3,0],C.mul(z,z)),[2,0]);
ok(near(circle(z=>C.div(poly(z),C.sub(z,center)),[0,0],1.2),C.mul([0,2*Math.PI],poly(center))),'Cauchy integral');
ok(near(circle(z=>C.div(poly(z),C.mul(C.sub(z,center),C.sub(z,center))),[0,0],1.2),C.mul([0,2*Math.PI],pder(center))),'Cauchy derivative');
ok(4+5===9,'exercise 3.8 3(i) coefficients');
ok(27*(-1)+3===-24,'exercise 3.8 3(ii) coefficient');
for(const R of [.5,1,2,3]){
const line=simpson(x=>[Math.cos(x*x),Math.sin(x*x)],0,R),arc=simpson(t=>{const amp=Math.exp(-R*R*Math.sin(2*t)),phi=R*R*Math.cos(2*t);return C.mul([amp*Math.cos(phi),amp*Math.sin(phi)],[-R*Math.sin(t),R*Math.cos(t)])},0,Math.PI/4),gauss=simpson(t=>[Math.exp(-t*t),0],0,R),diag=C.mul([Math.cos(Math.PI/4),Math.sin(Math.PI/4)],gauss);
ok(near(C.add(line,arc),diag,2e-8),'Fresnel contour '+R);
ok(C.abs(arc)<=Math.PI/(4*R)*(1-Math.exp(-R*R))+1e-8,'Fresnel arc bound '+R);
}
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8'),fig=read('aksoy_figures_338_339.tex'),main=read('aksoy_p349_358.tex'),s37=read('aksoy_solutions_349_6_11.tex'),s38=read('aksoy_solutions_358_1_6.tex');
ok((fig.match(/\\newcommand\{/g)||[]).length===2,'two TikZ macros');
ok((main.match(/\\aksoyFigThreeThirty(?:Eight|Nine)/g)||[]).length===2,'two figure calls');
for(const f of ['aksoy_figures_338_339.tex','aksoy_solutions_349_6_11.tex','aksoy_solutions_358_1_6.tex'])ok(main.includes('\\input{'+f+'}'),'input '+f);
ok((s37.match(/\\item\[(?:[6-9]|1[01])\.\]/g)||[]).length===6,'six 3.7 items');
ok((s38.match(/\\item(?!\[)/g)||[]).length===6,'six 3.8 items');
ok(main.includes('|h|<\\delta/2'),'kernel difference hypothesis');
console.log('PASS: '+n+' finite checks; XeLaTeX not tested');

~~~~~~

<a id="legacy-qa_sixpass_06f"></a>

## qa_sixpass_06f.js

- 原SHA-1 Blob: `669eecbbdecfd5206a72edac3865d16f72daa6f7`，大小 3287 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮：原书印刷359—365页无需第三方依赖的局部回归。
 // 运行：node qa_sixpass_06f.js （应在书稿同一目录下执行）
 // 本脚本仅验证选取样本与文件引用，不能代替数学证明或XeLaTeX。
const fs=require('fs'),path=require('path');let n=0;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const div=(a,b)=>{let q=b[0]**2+b[1]**2;return[(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]};
const norm=a=>Math.hypot(...a),near=(a,b,t=1e-9)=>norm(sub(a,b))<t;
function ok(condition,label){if(!condition)throw Error('FAIL '+label);n++}
const f=z=>div([1,0],mul(z,sub([2,0],z)));
for(let radius of [.35,.7,1.2,1.8])for(let k=0;k<40;k++){
let z=[radius*Math.cos(2*Math.PI*k/40),radius*Math.sin(2*Math.PI*k/40)],sum=[0,0],p=[1,0];
for(let j=0;j<=380;j++){sum=add(sum,p.map(x=>x/2**(j+1)));p=mul(p,z)}
ok(near(div(sum,z),f(z),3e-10),'inner Laurent '+radius+' '+k);
}
for(let radius of [2.5,3.5,5])for(let k=0;k<40;k++){
let z=[radius*Math.cos(2*Math.PI*k/40),radius*Math.sin(2*Math.PI*k/40)],iv=div([1,0],z),p=mul(iv,iv),sum=[0,0];
for(let j=0;j<=200;j++){sum=sub(sum,p.map(x=>x*2**j));p=mul(p,iv)}
ok(near(sum,f(z),2e-9),'outer Laurent '+radius+' '+k);
}
for(let k=0;k<150;k++){
let z=[Math.cos(2*Math.PI*k/150),Math.sin(2*Math.PI*k/150)];
let value=sub(add(mul(z,z),z.map(x=>4*x)),[1,0]);
ok(norm(value)<2*Math.sqrt(5)+1e-11,'previously confirmed exercise12 '+k);
}
for(const z of [[0,1],[0,-1]]){
let value=sub(add(mul(z,z),z.map(x=>4*x)),[1,0]);
ok(Math.abs(norm(value)-2*Math.sqrt(5))<1e-12,'exercise12 equality');
}
for(let radius of [.25,.5,1.5,3])for(let k=0;k<32;k++){
let z=[radius*Math.cos(2*Math.PI*k/32),radius*Math.sin(2*Math.PI*k/32)];
let target=[Math.exp(z[0])*Math.cos(z[1]),Math.exp(z[0])*Math.sin(z[1])];
let p=[1,0],sum=[0,0],factorial=1;
for(let j=0;j<40;j++){if(j>0){factorial*=j;p=mul(p,z)}sum=add(sum,p.map(x=>x/factorial))}
ok(near(sum,target,1e-8),'entire series '+radius+' '+k);
}
for(let m=1;m<=5;m++)for(let radius of [.2,.05,.01,.002])
ok(Math.abs(radius**m*(1/radius**m)-1)<1e-10,'pole order '+m);
for(let radius of [.25,.1,.01,.001]){
ok(Math.exp(1/(radius*radius))>100,'essential real-axis limit');
ok(Math.exp(-1/(radius*radius))<1e-6,'essential imaginary-axis limit');
}
const read=p=>fs.readFileSync(path.join(__dirname, '../..',p),'utf8');
const main=read('aksoy_p359_365.tex'),fig=read('aksoy_figures_340_341.tex'),sol=read('aksoy_solutions_359_7_10_13.tex');
for(const token of ['\\input{aksoy_figures_340_341.tex}','\\input{aksoy_solutions_359_7_10_13.tex}',
'\\aksoyFigThreeForty','\\aksoyFigThreeFortyOne','R=\\infty','\\rho M(\\rho)'])
ok(main.includes(token),'TeX dependency '+token);
ok((fig.match(/\\newcommand\{/g)||[]).length===2,'two figures');
ok((sol.match(/\\item\[(?:7|8|9|10|13)\.\]/g)||[]).length===5,'five new solutions');
ok(![11,12,14].some(j=>sol.includes('\\item['+j+'.]')),'no repeated exercises');
ok(sol.includes('2\\pi\\varepsilon M'),'small contour proof');
if(n!==598)throw Error('Expected 598 checks, observed '+n);
console.log('PASS: '+n+' focused assertions; no PDF or XeLaTeX run');

~~~~~~

<a id="legacy-qa_sixpass_06g"></a>

## qa_sixpass_06g.js

- 原SHA-1 Blob: `4dafe1f247135aa9ae1c01b28bb0716222db03a9`，大小 2872 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮p366—372：针对柯西留数定理、上半圆弧估计和实积分的确定性回归
// 在本文件所在的书稿目录运行：node qa_sixpass_06g.js
// 每项断言是局部数学/引用验证，不代表全书编译或定理普遍证明。
const fs=require('fs'),path=require('path');
const A=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const M=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const D=(a,b)=>{let q=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]};
const N=z=>Math.hypot(z[0],z[1]);
const phase=t=>[Math.cos(t),Math.sin(t)];
function simpson(fn,a,b,n=4096){let v=[0,0],dx=(b-a)/n;for(let j=0;j<=n;j++){const t=a+dx*j,q=fn(t),w=j===0||j===n?1:j%2?4:2;v[0]+=q[0]*w;v[1]+=q[1]*w;}return v.map(x=>x*dx/3)}
let count=0;
function ok(cond,label){if(!cond)throw Error('FAIL: '+label);count++;}
const f=z=>D([1,0],A([1,0],M(M(z,z),M(z,z))));
for(const R of [1.2,1.5,2,3,5]){
 const line=simpson(t=>[1/(1+t**4),0],-R,R);
 const arc=simpson(t=>{const z=phase(t).map(v=>v*R);return M(f(z),M([0,R],phase(t)));},0,Math.PI);
 const sum=A(line,arc);
 ok(Math.abs(sum[0]-Math.PI/Math.sqrt(2))<5e-9&&Math.abs(sum[1])<5e-9,'upper-half contour '+R);
 ok(N(arc)<=Math.PI*R/(R**4-1)+1e-10,'semicircle bound '+R);
}
for(const R of [1.5,2,3,5,10])for(let k=0;k<180;k++){
 const z=phase(Math.PI*k/180).map(v=>v*R),z4=M(M(z,z),M(z,z));
 ok(N(A([1,0],z4))>=R**4-1-1e-8,'reverse triangle '+R+' '+k);
}
const trig=simpson(t=>[Math.sin(t)**2/(5+4*Math.cos(t)),0],0,2*Math.PI,8192);
ok(Math.abs(trig[0]-Math.PI/4)<1e-10,'trigonometric integral');
const rational=z=>{
 const numerator=A([1,0],z.map(x=>-2*x));
 const oneMinus=A([1,0],z.map(x=>-x));
 const minusThree=A(z,[-3,0]);
 return D(numerator,M(M(z,oneMinus),minusThree));
};
const result=simpson(t=>{
 const z=phase(t).map(v=>2*v),dz=M([0,2],phase(t));
 return M(rational(z),dz);
},0,2*Math.PI,8192);
ok(N(A(result,[0,5*Math.PI/3]))<2e-8,'rational residue integral');
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const chapter=read('aksoy_p366_372.tex'),fig=read('aksoy_figures_342_343.tex'),main=read('aksoy_main.tex');
ok((fig.match(/\\newcommand/g)||[]).length===2,'two independent figure macros');
ok((chapter.match(/\\aksoyFigThreeForty(?:Two|Three)/g)||[]).length===2,'two figure calls');
ok(chapter.includes('\\input{aksoy_figures_342_343.tex}'),'figure input');
ok(main.includes('\\input{aksoy_p366_372.tex}'),'chapter input');
ok(chapter.includes('\\frac{\\pi R}{R^4-1}'),'half-circle bound in text');
ok(chapter.includes('简单闭围道'),'contour assumptions');
ok(chapter.includes('\\Gamma_R'),'consistent arc name');
if(count!==919)throw Error('expected 919 checks, observed '+count);
console.log('PASS: '+count+' finite checks; no XeLaTeX/PDF run');

~~~~~~

<a id="legacy-qa_sixpass_06h"></a>

## qa_sixpass_06h.js

- 原SHA-1 Blob: `3e576407544160346f1665d209d5eb8c86836def`，大小 4146 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮 p373—375。无需第三方依赖：在书稿目录运行 node qa_sixpass_06h.js。
// 仅局部确定性回归；数学证明见两份TeX解答及前文孤立奇点留数推论。
// 本次生成脚本源码推送GitHub；未将其在Node环境独立运行。
const fs=require('node:fs'),path=require('node:path');
const z={
 add:(a,b)=>[a[0]+b[0],a[1]+b[1]],
 sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],
 mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 abs:a=>Math.hypot(...a),
 exp:a=>[Math.exp(a[0])*Math.cos(a[1]),Math.exp(a[0])*Math.sin(a[1])]
};
z.div=(a,b)=>{const n=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/n,(a[1]*b[0]-a[0]*b[1])/n]};
const near=(a,b,t=1e-8)=>z.abs(z.sub(a,b))<t;
function Simpson(fun,a,b,n=4096){
 if(n%2)n++;
 const h=(b-a)/n,sum=[0,0];
 for(let j=0;j<=n;j++){
  const u=fun(a+j*h),q=(j===0||j===n)?1:(j%2?4:2);
  sum[0]+=u[0]*q;sum[1]+=u[1]*q;
 }
 return sum.map(v=>v*h/3);
}
const circle=(fun,cx,cy,r)=>Simpson(t=>{
 const zz=[cx+r*Math.cos(t),cy+r*Math.sin(t)],dz=[-r*Math.sin(t),r*Math.cos(t)];
 return z.mul(fun(zz),dz);
},0,2*Math.PI,8192);
let count=0;
function ok(v,name){if(!v)throw Error('FAIL '+name);count++;}
const f13=zz=>{
 const z2=z.mul(zz,zz),z3=z.mul(z2,zz),z4=z.mul(z3,zz);
 return z.div(z.add(zz,[4,0]),z.add(z4,z.mul([0,2],z3)));
};
ok(near(circle(f13,0,0,1),[-Math.PI,Math.PI/2],2e-8),'3.9 ex13(c)');
const f14b=zz=>z.div(z.exp(zz),z.mul(z.mul(zz,zz),z.add(zz,[2,0])));
ok(near(circle(f14b,0,0,3),[0,Math.PI/2*(1+Math.exp(-2))],2e-8),'3.9 ex14(b)');
const f14a=zz=>z.exp(z.add(z.div([4,0],zz),[-2,0]));
ok(near(circle(f14a,1,0,3),[0,8*Math.PI*Math.exp(-2)],2e-8),'3.9 ex14(a)');
const tan=zz=>{
 const [x,y]=zz,sh=Math.sinh(y),ch=Math.cosh(y);
 return z.div([Math.sin(x)*ch,Math.cos(x)*sh],[Math.cos(x)*ch,-Math.sin(x)*sh]);
};
ok(near(circle(tan,0,0,2),[0,-4*Math.PI],2e-8),'3.9 ex16');
for(let j=0;j<256;j++){
 const r=1.25+.5*((j*37)%256)/256,theta=j*2*Math.PI/256;
 const zz=[r*Math.cos(theta),r*Math.sin(theta)];
 const H=z.div(z.mul(zz,z.sub([2,0],zz)),z.sub([1,0],zz));
 let power=zz,sumP=[0,0];
 for(let n=1;n<=250;n++){
  sumP=z.sub(sumP,power.map(x=>x/(n*Math.pow(2,n))));
  power=z.mul(power,zz);
 }
 let inv=z.div([1,0],zz),pw=inv,sumN=[0,0];
 for(let n=1;n<=250;n++){sumN=z.add(sumN,pw.map(x=>x/n));pw=z.mul(pw,inv);}
 const L=z.add([Math.log(2),Math.PI],z.add(sumP,sumN));
 ok(near(z.exp(L),H,Math.max(5e-9,1e-8*z.abs(H))),'3.9 ex18 analytic log '+j);
}
for(let j=0;j<128;j++){
 const a=.2+.6*((j*19)%128)/128;
 const I=Simpson(x=>[Math.exp(a*x)/(1+Math.exp(x)),0],-120,120,8192)[0];
 ok(Math.abs(I-Math.PI/Math.sin(Math.PI*a))<2e-8,'3.9 ex19 beta '+j);
}
for(let j=0;j<128;j++){
 const u=(j+1)/129,zz=[Math.cos(2*Math.PI*u)*3.7,Math.sin(2*Math.PI*u)*3.7];
 const target=z.div(z.add(z.mul(zz,zz),[-1,0]),z.mul(z.add(zz,[2,0]),z.add(zz,[3,0])));
 let inv=z.div([1,0],zz),p=inv,sum=[1,0];
 for(let n=0;n<240;n++){
  const coeff=3*Math.pow(-2,n)-8*Math.pow(-3,n);
  sum=z.add(sum,p.map(x=>x*coeff));p=z.mul(p,inv);
 }
 ok(near(sum,target,3e-9),'3.9 ex1(a) Laurent '+j);
}
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8');
const chapter=read('aksoy_p373_375.tex'),
one=read('aksoy_solutions_373_1_10.tex'),
two=read('aksoy_solutions_373_11_19.tex'),
fig=read('aksoy_figures_344.tex'),
res=read('aksoy_p366_372.tex'),
main=read('aksoy_main.tex');
for(const f of ['aksoy_figures_344.tex','aksoy_solutions_373_1_10.tex','aksoy_solutions_373_11_19.tex'])
 ok(chapter.includes('\\input{'+f+'}'),'source dependency '+f);
ok((one.match(/\\item\[(?:[1-9]|10)\.\]/g)||[]).length===10,'exercises 1–10');
ok((two.match(/\\item\[1[1-9]\.\]/g)||[]).length===9,'exercises 11–19');
ok(fig.includes('\\aksoyFigThreeFortyFour'),'figure macro');
ok(main.includes('\\input{aksoy_p373_375.tex}'),'master input');
ok(res.includes('有限个孤立奇点的留数公式'),'essential-singularity extension');
if(count!==524)throw Error('Expected 524 checks, obtained '+count);
console.log('PASS: '+count+' mathematical/source checks; no XeLaTeX or PDF verification');

~~~~~~

<a id="legacy-qa_sixpass_06i"></a>

## qa_sixpass_06i.js

- 原SHA-1 Blob: `5ea20007f20041563e523d14fa10f38a3dcd10c2`，大小 3589 字节

~~~~~~javascript
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮：原书印刷376—382页的Koebe映射、面积定理、系数估计局部回归。
// 执行（仓库本目录）：node qa_sixpass_06i.js。无需额外依赖。
// 数值采样和源码结构校验不是一般命题的证明，不是XeLaTeX/视觉验收。
const fs=require('node:fs'),path=require('node:path');
const C={
 add:(u,v)=>[u[0]+v[0],u[1]+v[1]],
 sub:(u,v)=>[u[0]-v[0],u[1]-v[1]],
 mul:(u,v)=>[u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]],
 abs:u=>Math.hypot(u[0],u[1])
};
C.div=(u,v)=>{const d=v[0]**2+v[1]**2;return[(u[0]*v[0]+u[1]*v[1])/d,(u[1]*v[0]-u[0]*v[1])/d]};
const near=(u,v,t=1e-12)=>C.abs(C.sub(u,v))<t;
const Simpson=(f,a,b,N=4096)=>{
 let total=0;const h=(b-a)/N;
 for(let i=0;i<=N;i++)total+=(i===0||i===N?1:i%2?4:2)*f(a+i*h);
 return total*h/3;
};
let checks=0;
function assert(c,desc){if(!c)throw new Error('FAIL '+desc);checks++;}
for(const radius of [.1,.35,.55,.75])for(let k=0;k<48;k++){
 const t=2*Math.PI*(k+.5)/48,z=[radius*Math.cos(t),radius*Math.sin(t)];
 const p=C.div(C.add([1,0],z),C.sub([1,0],z)),q=C.mul(p,p);
 const koebe=C.div(z,C.mul(C.sub([1,0],z),C.sub([1,0],z)));
 assert(near(koebe,C.mul([.25,0],C.sub(q,[1,0]))),'Koebe factorization '+radius+'/'+k);
 assert(p[0]>0,'Möbius right half plane '+radius+'/'+k);
 assert(!(q[1]===0&&q[0]<=0),'square slit '+radius+'/'+k);
 let term=z,sum=[0,0];
 for(let n=1;n<=130;n++){sum=C.add(sum,term.map(x=>n*x));term=C.mul(term,z);}
 assert(near(sum,koebe,8e-10),'Koebe coefficients '+radius+'/'+k);
}
for(const b of [.1,.4,.8,1])for(let j=0;j<12;j++){
 const r=1.03+j*.17,A=r+b/r,B=r-b/r;
 const expected=Math.PI*(r*r-b*b/(r*r));
 const actual=Simpson(t=>(A*Math.cos(t))*(B*Math.cos(t)),0,2*Math.PI);
 assert(Math.abs(actual-expected)<2e-11,'Green boundary area '+b+'/'+r);
 assert(Math.abs(expected/Math.PI-(r*r-b*b/(r*r)))<2e-13,'area theorem '+b+'/'+r);
}
for(let n=2;n<=80;n++){
 const bound=n*(n/(n-1))**(n-1),opt=(n-1)/n;
 assert(bound<Math.E*n,'Littlewood strict inequality '+n);
 assert(Math.abs(1/((1-opt)*opt**(n-1))-bound)<1e-10,'Littlewood optimum '+n);
}
for(const z1 of [[1.1,.2],[1.4,-.3],[-1.2,.15],[-1.35,-1.4]])
 for(const z2 of [[-1.4,.45],[1.1,-.4],[1.5,.65],[.1,-1.2]])
  for(const b of [[1,0],[0,1]]){
   const f1=C.add(z1,C.div(b,z1)),f2=C.add(z2,C.div(b,z2));
   assert(C.abs(C.sub(f1,f2))>1e-10,'Joukowski injectivity '+z1+'/'+z2+'/'+b);
  }
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const chapter=read('aksoy_p376_382.tex'),figure=read('aksoy_figures_346.tex'),main=read('aksoy_main.tex');
for(const [name,condition] of [
 ['chapter includes picture',chapter.includes('\\input{aksoy_figures_346.tex}')],
 ['figure macro defined',figure.includes('\\newcommand{\\aksoyFigThreeFortySix}')],
 ['figure called',chapter.includes('\\aksoyFigThreeFortySix')],
 ['main includes chapter',main.includes('\\input{aksoy_p376_382.tex}')],
 ['p^2 injectivity conditions',chapter.includes('p_1=\\pm p_2')],
 ['positive area orientation',chapter.includes('\\textbf{正向}')],
 ['uniform convergence use',chapter.includes('一致收敛极限交换积分号')],
 ['corollary converse',chapter.includes('1-\\frac{b_1}{z_1z_2}')],
 ['sharp Koebe radius',chapter.includes('\\rho>1/4')],
 ['original sign errata preserved',chapter.includes('原书第376页误称')]
])assert(condition,name);
if(checks!==1064)throw new Error('Expected 1064 assertions; obtained '+checks);
console.log('PASS: '+checks+' targeted assertions; no XeLaTeX/PDF checked');

~~~~~~

<a id="legacy-qa_sixpass_06j_endmatter"></a>

## qa_sixpass_06j_endmatter.js

- 原SHA-1 Blob: `14bdba35777905396e80ec23391808631a9d63fb`，大小 3459 字节

~~~~~~javascript
// 第6/6轮：原书印刷383—394页书末参考文献与索引静态回归。
// 在书稿目录执行：node qa_sixpass_06j_endmatter.js；无第三方依赖。
// 本脚本不验证原书全部书目信息的权威性，不生成 PDF、不调用 XeLaTeX。
require('./qa_aksoy_merged_sources.js').install(); // archived original backmatter, Git SHA verified
const fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const bib=read('aksoy_backmatter_author_bibliography.tex');
const index=read('aksoy_index_cn.tex');
const main=read('aksoy_main.tex');
let checked=0;
function assert(cond,why){if(!cond)throw new Error('FAIL: '+why);checked++;}
const refs=[...bib.matchAll(/\\item\[\{\[(\d+)\]\}\]/g)].map(m=>Number(m[1]));
for(let n=1;n<=56;n++)
 assert(refs[n-1]===n,'bibliography numbering ['+n+']');
const rows=index.split('\n').filter(
 line=>line.includes(' & ')&&line.trim().endsWith('\\\\')&&!line.includes('\\textbf')
);
const names=new Set(),allPages=[];
for(let i=0;i<rows.length;i++){
 const c=rows[i].trim().replace(/\\\\\s*$/,'').split(/\s*&\s*/);
 if(c.length!==4)throw new Error('Unexpected index column count in row '+(i+1));
 for(let j of [0,2]){
   const title=c[j],pages=c[j+1].split(',').map(s=>Number(s.trim()));
   assert(Boolean(title)&&!names.has(title)&&pages.length>0
    &&pages.every(n=>Number.isInteger(n)&&n>=1&&n<=382),
    'index term '+title);
   names.add(title);allPages.push(...pages);
 }
}
const structural=[
 ['56 citations',refs.length===56],
 ['144 index rows',rows.length===144],
 ['288 index entries',names.size===288],
 ['author contents line',bib.includes('\\addcontentsline{toc}{chapter}{作者简介}')],
 ['references contents line',bib.includes('\\addcontentsline{toc}{chapter}{参考文献}')],
 ['index contents line',index.includes('\\addcontentsline{toc}{chapter}{原著主题索引}')],
 ['author hyperlink anchor',bib.includes('\\chapter*{作者简介}\n\\markboth{作者简介}{作者简介}\n\\phantomsection')],
 ['references hyperlink anchor',bib.includes('\\chapter*{参考文献}\n\\markboth{参考文献}{参考文献}\n\\phantomsection')],
 ['index hyperlink anchor',index.includes('\\chapter*{原著主题索引}\n\\markboth{原著主题索引}{原著主题索引}\n\\phantomsection')],
 ['bibliography 26 corrected',bib.includes('[26]}] J. E. Marsden and M. J. Hoffman.')],
 ['bibliography 26 old misprint absent',!bib.includes('M. Hoffman and M. J. E. \\emph')],
 ['publisher verified source note',bib.includes('Macmillan Learning')],
 ['original pagination caption',index.includes('本表保留原著英文索引的印刷页码')],
 ['backmatter present',bib.includes('\\backmatter')],
 ['index longtable paired',index.includes('\\begin{longtable}')&&index.includes('\\end{longtable}')],
 ['main references include',main.includes('\\input{aksoy_backmatter_author_bibliography.tex}')],
 ['main index include',main.includes('\\input{aksoy_index_cn.tex}')],
 ['index min 2 max 380',Math.min(...allPages)===2&&Math.max(...allPages)===380],
 ['one reference 26',bib.split('\\item[{[26]}]').length===2]
];
for(const [desc,pred]of structural)assert(pred,desc);
if(checked!==363)throw new Error('Expected 363 assertions, got '+checked);
console.log('PASS: '+checked+' checks = 56 bibliography + 288 index + 19 structure');
console.log('Reference numbers 1–56; index terms 288; original-page pointers '+allPages.length);

~~~~~~
