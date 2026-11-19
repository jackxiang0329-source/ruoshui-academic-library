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
