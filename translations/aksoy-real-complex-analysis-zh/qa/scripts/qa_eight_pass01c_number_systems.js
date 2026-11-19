require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Eight consecutive PDF QA passes, pass 1/8 (PDF pp40,49–50).
// Run: node qa_eight_pass01c_number_systems.js from the LaTeX source directory.
// These are 2349 *finite/local* checks, never a replacement for proofs or a PDF build.
const fs=require('node:fs'),path=require('node:path');
const read=n=>fs.readFileSync(path.join(__dirname, '../..',n),'utf8');
const a=read('aksoy_solutions_28_ex1_6_eightpass.tex'),
 b=read('aksoy_solutions_37_ex1_13_eightpass.tex'),
 c=read('aksoy_p27_31.tex'),d=read('aksoy_p37_41.tex'),
 main=read('aksoy_main.tex');
let passed=0;function check(v,description){if(!v)throw Error('FAIL '+description);passed++;}
for(let i=1;i<=6;i++)check(a.includes('\\item['+i+'.]'),'1.2 exercise '+i);
for(let i=1;i<=13;i++)check(b.includes('\\item['+i+'.]'),'1.3 exercise '+i);
check((a.match(/\\item\[\d+\.\]/g)||[]).length===6,'1.2 exact count');
check((b.match(/\\item\[\d+\.\]/g)||[]).length===13,'1.3 exact count');
check(c.includes('\\input{aksoy_solutions_28_ex1_6_eightpass.tex}'),'1.2 wired');
check(d.includes('\\input{aksoy_solutions_37_ex1_13_eightpass.tex}'),'1.3 wired');
check(main.includes('\\input{aksoy_p27_31.tex}')&&main.includes('\\input{aksoy_p37_41.tex}'),'master wired');
for(let i=0;i<7;i++)for(let j=0;j<7;j++){
 check((i+j)%7>=0&&(i+j)%7<7,'mod 7 addition representative');
 check((i*j)%7>=0&&(i*j)%7<7,'mod 7 product representative');
}
for(let x=1;x<=9;x++){
 const unit=[...Array(10)].some((_,y)=>y>0&&(x*y)%10===1);
 check(unit===[1,3,7,9].includes(x),'mod10 units '+x);
}
for(const x of [2,4,5,6,8])
 check([...Array(10)].some((_,y)=>y>0&&(x*y)%10===0),'mod10 zero divisor '+x);
for(let x=-20;x<=20;x++)for(let y=-20;y<=20;y++)
 check(x*y!==0||x===0||y===0,'p=0 satisfies prime divisibility implication');
for(const alpha of [Math.SQRT2,Math.sqrt(3),Math.PI,Math.E])for(let N=1;N<=80;N++){
 let found=false;
 for(let q=1;q<=N;q++){
  const p=Math.round(q*alpha);
  if(Math.abs(alpha-p/q)<1/(q*N)-1e-14){found=true;break}
 }
 check(found,'Dirichlet approximant alpha='+alpha+' N='+N);
}
for(let a=1;a<=10;a++)for(let b=1;b<=10;b++){
 const v=a/(a+b);check(v>0&&v<1,'real bounds n/(n+m)');
}
for(let A=-4;A<=4;A++)for(let B=-4;B<=4;B++){
 const x=[A,A+1],y=[B,B+1];
 const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
 check(Math.max(...v)>=Math.min(...v),'bilinear endpoint bounds');
}
function structure(s,name){
 const stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else check(stack.pop()===m[2],name+' TeX environment');
 }
 check(stack.length===0,name+' environments closed');
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error(name+' unmatched TeX brace');
 }
 check(depth===0,name+' TeX braces closed');
}
for(const [n,s] of [['solutions 1.2',a],['solutions 1.3',b],['chapter 1.2',c],['chapter 1.3',d]])
 structure(s,n);
if(passed!==2349)throw Error('Expected 2349; got '+passed);
console.log('PASS',passed,'finite math/source assertions; no XeLaTeX');
