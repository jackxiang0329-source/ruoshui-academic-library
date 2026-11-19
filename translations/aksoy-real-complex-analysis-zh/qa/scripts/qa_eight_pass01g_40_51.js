require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy: eight fixed consecutive PDF QA rounds, pass 1/8, physical pages 40–51.
// Run from this source folder: node qa_eight_pass01g_40_51.js
// 7355 local assertions checked in the in-memory JS environment at authoring time.
// NOT a XeLaTeX run, a render test, a full-page proof, or a whole-book acceptance.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p27_31.tex','aksoy_p32_36.tex','aksoy_p37_41.tex','aksoy_main.tex'];
const S=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let total=0;const counts={};
function check(v,group,label){
 if(!v)throw Error('FAIL '+group+': '+label);
 total++;counts[group]=(counts[group]||0)+1;
}
// Example 19: direct algebraic witnesses, without citing the later density theorem.
for(let q=1;q<=50;q++)for(let p=q;p<=4*q;p++){
 const s=p/q;
 if(s*s===2)throw Error('Rational sqrt(2) candidate unexpectedly found');
 if(s*s<2){
  const delta=(2-s*s)/(4*(s+1)),t=s+delta;
  check(delta>0&&delta<1&&t>s&&t*t<2,'rational below sqrt2 witness',p+'/'+q);
 }else{
  const u=(s+2/s)/2;
  check(u<s&&u>Math.SQRT2&&u*u>2,'rational above sqrt2 descent',p+'/'+q);
 }
}
// Sequence x_n=1-10^-n tends to 1 but first two decimal digits never agree.
for(let n=3;n<=10;n++){
 const x=1-10**(-n);
 check(Math.abs(x-1)<.005,'decimal counterexample','distance '+n);
 check(Math.floor(x*100)===99&&Math.floor(1*100)%100===0,
  'decimal counterexample','digits '+n);
}
// Example 21: N must be a positive integer and n>=N gives a STRICT error bound.
for(const eps of [.0001,.001,.005,.01,.2,.5,1,5,70,100]){
 const N=Math.max(1,Math.floor(7/eps-5)+1);
 for(let k=0;k<=25;k++){
  const n=N+k,x=(2*n+3)/(n+5);
  check(Number.isInteger(N)&&N>=1&&Math.abs(x-2)<eps,
   'epsilon N actual strict inequality',eps+'/'+n);
 }
}
// Use *integer* cross-multiplication to avoid float-floor boundary failures.
for(let q=5;q<=50;q++)for(let ia=-20;ia<=20;ia++){
 const p=Math.floor(ia*q/7)+1;
 check((p-1)*7<=ia*q&&ia*q<7*p&&7*p<ia*q+14,
  'density integer grid incl negative',q+'/'+ia);
}
for(let n=2;n<=50;n++){
 let prime=true;
 for(let x=2;x*x<=n;x++)if(n%x===0){prime=false;break}
 let allUnits=true;
 for(let a=1;a<n;a++){
  let invertible=false;
  for(let b=1;b<n;b++)if(a*b%n===1)invertible=true;
  if(!invertible)allUnits=false;
  check(invertible||Array.from({length:n-1},(_,i)=>i+1)
   .some(b=>(a*b)%n===0),
   'mod n invertible or zero divisor',a+'/'+n);
 }
 check(allUnits===prime,'field iff prime n',n);
}
for(const [file,terms] of [
 ['aksoy_p27_31.tex',[
  '所有下界','所有上界','\\delta=\\frac{2-s^2}{4(s+1)}',
  'u^2-2=\\frac{(s^2-2)^2}{4s^2}']],
 ['aksoy_p32_36.tex',[
  '\\frac{p-1}q','q(b-a)>1','\\lfloor qa\\rfloor+1',
  'a-\\sqrt2<r<b-\\sqrt2']],
 ['aksoy_p37_41.tex',[
  '\\node[below] at (4,-.08) {$N$}',
  'n\\ge N\\ \\Longrightarrow\\ |x_n-L|<\\varepsilon',
  'x_n=1-10^{-n}','$|x_n-L|=10^{-n}\\to0$',
  '\\left|\\frac{2n+3-2(n+5)}{n+5}\\right|']]
])for(const token of terms)
 check(S[file].includes(token),'source math and figures',file+': '+token);
for(const n of names.slice(0,3)){
 const s=S[n],stack=[];
 for(const match of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(match[1]==='begin')stack.push(match[2]);
  else check(stack.pop()===match[2],'LaTeX env',n);
 }
 check(stack.length===0,'LaTeX env','end '+n);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('Unbalanced TeX braces '+n);
 }
 check(depth===0,'TeX braces',n);
}
check(names.slice(0,3).every(n=>S['aksoy_main.tex'].includes('\\input{'+n+'}')),
 'master wiring','three modules');
if(total!==7355)throw Error('Expected exactly 7355, actual '+total);
console.log('PASS '+total+' local math/TeX assertions',counts);
