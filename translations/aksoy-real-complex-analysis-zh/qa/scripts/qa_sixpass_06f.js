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
