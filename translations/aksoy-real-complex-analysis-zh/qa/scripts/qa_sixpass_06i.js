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
