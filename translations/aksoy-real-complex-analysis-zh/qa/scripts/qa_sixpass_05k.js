require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第5轮跨轮深审：原书印刷265—271页、第2.7节习题9—20。
 // 无第三方依赖。在本目录运行：node qa_sixpass_05k.js
 // 局部数值/源码检查不是数学证明，不意味着整书XeLaTeX或PDF视觉验收。
const fs=require('node:fs'),path=require('node:path');
let total=0;
function ok(cond,name){if(!cond)throw Error('FAIL '+name);total++;}
function simpson(f,a,b,N=8192){
 const h=(b-a)/N;let s=0;
 for(let j=0;j<=N;j++)s+=(j===0||j===N?1:j%2?4:2)*f(a+j*h);
 return s*h/3;
}
// Exercise 18: Gaussian moments
for(let n=0;n<=14;n++){
 const val=simpson(x=>x**(2*n)*Math.exp(-x*x),0,9);
 let exact=Math.sqrt(Math.PI)/2;
 for(let k=1;k<=n;k++)exact*=(2*k-1)/2;
 ok(Math.abs(val/exact-1)<2e-8,'Gaussian moment n='+n);
}
// Exercise 19: Fourier transform of Gaussian
for(const a of [-6,-4,-2,-1,0,.5,1,2,3,5]){
 const val=simpson(x=>Math.exp(-x*x)*Math.cos(a*x),-9,9);
 ok(Math.abs(val-Math.sqrt(Math.PI)*Math.exp(-a*a/4))<3e-10,
  'Gaussian Fourier at a='+a);
}
// Exercise 17c: parameter-free primitive, derivative, and real limit cases
for(const n of [1,2,5,12,40,100])for(const a of [-2,-.5,0,.2,1]){
 const v=Math.PI/2-Math.atan(n*a),h=1e-7;
 const numericalDerivative=(-Math.atan(n*(a+h))+Math.atan(n*(a-h)))/(2*h);
 const analyticDerivative=-n/(1+n*n*a*a);
 // Central-difference cancellation and O(n^3 h^2) truncation require tolerance.
 ok(Math.abs(numericalDerivative-analyticDerivative)<3e-5,'17c derivative');
 ok(v>=-1e-12&&v<=Math.PI+1e-12,'17c primitive nonnegative');
}
for(const n of [2,3,4,5,9,20,50,100])for(const x of [0,.02,.1,.5,1,2,5,10,30,80]){
 const lhs=(1+x/n)**n,lower=1+x+x*x/4;
 ok(lhs+1e-8>=lower,'17a binomial lower bound');
 ok(Math.abs(Math.sin(x/n))/lhs<=1/lower+1e-12,'17a integrable bound');
}
for(const n of [1,2,5,10,100,1000])
 for(const x of [.01,.04,.2,.5,1,2,5,10,50,100,1000])
  ok(Math.abs(n*Math.sin(x/n))<=x+1e-12,'17b sine estimate');
for(const a of [-3,-1,-.1,0,.3,1,5]){
 const limit=a<0?Math.PI:a>0?0:Math.PI/2;
 ok(Math.abs(Math.PI/2-Math.atan(1e8*a)-limit)<1e-6,'17c case '+a);
}
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const names=['aksoy_solutions_271_9_16.tex','aksoy_solutions_271_17_20.tex'];
const contents=names.map(read);
for(let q=0;q<names.length;q++){
 const s=contents[q],stack=[];
 for(const v of s.matchAll(/\\(begin|end)\{([a-zA-Z*]+)\}/g)){
  if(v[1]==='begin')stack.push(v[2]);
  else ok(stack.pop()===v[2],'TeX environment pairing');
 }
 ok(stack.length===0,'TeX environments closed');
}
for(const s of contents){
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
    let k=s.indexOf('\n',i);if(k<0)break;i=k;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue;}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('TeX braces underflow');
 }
 ok(depth===0,'TeX braces balanced');
}
for(let j=9;j<=16;j++)ok(contents[0].includes('\\item['+j+'.]'),'item '+j);
for(let j=17;j<=20;j++)ok(contents[1].includes('\\item['+j+'.]'),'item '+j);
const chapter=read('aksoy_p265_271.tex');
for(const name of names)ok(chapter.includes('\\input{'+name+'}'),'chapter input '+name);
ok(read('aksoy_main.tex').includes('\\input{aksoy_p265_271.tex}'),'master input');
ok(['a<0','a=0','a>0'].every(s=>contents[1].includes(s)),'17c parameter coverage');
if(total!==343)throw Error('Expected 343 focused checks, observed '+total);
console.log('PASS: '+total+' focused checks; not a book-wide XeLaTeX run');
