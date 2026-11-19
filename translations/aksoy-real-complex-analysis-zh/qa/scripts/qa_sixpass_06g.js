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
