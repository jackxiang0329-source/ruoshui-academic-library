require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight segments, stage 2/8. Original PDF physical pp.52–72.
// Run from the source folder: node qa_eight_pass02a_52_72.js
// The 3523 assertions below were actually run in in-memory V8 against GitHub
// source. This committed script has not separately been executed under Node.
// Only LOCAL finite-sample and LaTeX-static checks: no XeLaTeX or rendered PDF.
const fs=require('node:fs'),path=require('node:path');
const files=[
 'aksoy_p37_41.tex','aksoy_p42_45.tex','aksoy_p46_50.tex',
 'aksoy_p51_55.tex','aksoy_p56_61.tex'
];
const S=Object.fromEntries(files.map(f=>[
 f,fs.readFileSync(path.join(__dirname, '../..',f),'utf8')
]));
let checks=0;const groups={};
function a(condition,category){
 if(!condition)throw Error('FAIL '+category);
 checks++;groups[category]=(groups[category]||0)+1;
}
let harmonic=0;
for(let n=1;n<=4096;n++){
 harmonic+=1/n;
 if(n>=2&&(n&(n-1))===0){
  const k=Math.log2(n);
  a(harmonic+1e-10>=1+k/2,'harmonic ≥');
  a(k===1?Math.abs(harmonic-1.5)<1e-12:harmonic>1+k/2,
   'harmonic strict k>1');
 }
}
for(let n=1;n<=80;n++)for(let m=n;m<n+20;m++){
 let sum=0,tail=0,prefix=0;
 for(let j=1;j<=m;j++){
  const v=2**(-j);sum+=v;
  if(j>=n)tail+=v;else prefix+=v;
 }
 a(Math.abs(sum-prefix-tail)<2e-12,'Cauchy sums');
 a(tail<=2**(1-n)+1e-12,'geometric bound');
}
for(let n=1;n<=120;n++){
 const x=(n%2===0?1:-1)-1/n;
 a(x<=1,'bounded above');
 a(Math.abs(x-(n%2===0?1:-1))<=1/n+1e-12,'subseq limit');
}
for(let k=16;k<=19;k++)
 a(files.reduce((v,f)=>v+S[f].split('\\label{fig:1-'+k+'}').length-1,0)===1,
  'figure unique');
for(const [f,k] of [
 ['aksoy_p37_41.tex',16],
 ['aksoy_p46_50.tex',18],
 ['aksoy_p46_50.tex',19]
])a(S[f].includes('\\ref{fig:1-'+k+'}'),'figure references');
for(const [x,y] of [[1.67,-.13],[1.23,.41],[.92,.64],[.40,.42]])
 a(Math.hypot(x-.6,y-.2)<1.33,'epsilon points inside');
for(const [x,y] of [[-2.8,-1.6],[-2.15,-1.3],[-1.50,-1.20]])
 a(Math.hypot(x-.6,y-.2)>1.33,'initial points outside');
const xs=[.6,1.55,2.30,4.12,5.16];
for(let i=0;i<xs.length;i++)
 a(xs[i]<8.28&&(i===0||xs[i]>xs[i-1]),'monotone plot');
for(const f of files){
 const stack=[],s=S[f];
 for(const z of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(z[1]==='begin')stack.push(z[2]);
  else a(stack.pop()===z[2],'TeX environment');
 }
 a(stack.length===0,'TeX closed');
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  depth+=s[i]==='{'?1:s[i]==='}'?-1:0;
  if(depth<0)throw Error('TeX brace underflow '+f);
 }
 a(depth===0,'TeX braces');
}
for(const part of [
 's_{2^k}\\ge1+k/2',
 '$s_2=3/2=1+1/2$',
 '\\sum_{k=n}^{m}a_k=s_m-s_{n-1}',
 '$\\varepsilon/2$'
])a(S['aksoy_p56_61.tex'].includes(part),'formula source');
a(S['aksoy_p51_55.tex'].includes('无限多个指标'),
 'subsequence nonempty proof');
if(checks!==3523)throw Error('Expected 3523, got '+checks);
console.log('PASS '+checks+' LOCAL assertions',groups);
