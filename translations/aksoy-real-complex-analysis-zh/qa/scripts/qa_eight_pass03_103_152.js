require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Strict eight-stage ordered audit, pass 3/8: original PDF physical 103-152.
// Run in source directory: node qa_eight_pass03_103_152.js
// Assertions below were executed in V8 in-memory against current GitHub source:
// 1314 PASS, without compiling XeLaTeX or generating PDF/PNG.
// Uploaded Node script has not been independently run under Node.
// Finite checks do not certify full textual/math/visual page acceptance.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p87_92.tex','aksoy_p93_97.tex','aksoy_p97_102.tex',
 'aksoy_p103_107.tex','aksoy_p108_112.tex','aksoy_p113_118.tex',
 'aksoy_p119_125.tex','aksoy_p126_133.tex','aksoy_p134_139.tex',
 'aksoy_p139_147.tex'];
const src=Object.fromEntries(names.map(n=>[
 n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')
]));
let count=0;const groups={};
function assert(v,key,description){
 if(!v)throw Error('FAIL '+key+' '+description);
 count++;groups[key]=(groups[key]||0)+1;
}
const fact=n=>{let x=1;for(let k=2;k<=n;k++)x*=k;return x};
const valuation=(v,p)=>{let k=0,d=BigInt(p);
 while(v!==0n&&v%d===0n){v/=d;k++}return k};
for(const p of [2,3,5,7]){
 const s=[0n];
 for(let n=1;n<=6;n++)
  s[n]=s[n-1]+BigInt(p)**BigInt(fact(n));
 for(let n=1;n<=5;n++)
  for(let m=n+1;m<=6;m++)
   assert(valuation(s[m]-s[n],p)===fact(n+1),
    'p-adic factorial Cauchy valuation',p+'/'+n+'/'+m);
}
for(let n=2;n<=30;n++)
 assert(fact(n)-fact(n-1)>=n-1,
  'factorial gaps lower bound',n);
for(const eps of [.0001,.01,.1,1,100])
 for(let a=-10;a<=10;a++){
  const delta=Math.min(1,eps/(2*Math.abs(a)+1));
  for(const t of [-.99,-.4,.4,.99]){
   const x=a+t*delta;
   assert(Math.abs(x*x-a*a)<eps,
    'x-square corrected local delta',eps+'/'+a+'/'+t);
  }
 }
for(const eps of [.0001,.01,.1,1]){
 const delta=eps/6;
 for(let i=0;i<=80;i++){
  const x=-3+6*i/80;
  for(const t of [-.9,.9]){
   const y=x+t*delta;
   if(y>=-3&&y<=3)
    assert(Math.abs(x*x-y*y)<eps,
     'x-square compact uniform continuity',eps+'/'+i+'/'+t);
  }
 }
}
for(let n=1;n<=15;n++)
 assert(2**(-n)<=1/(n+1),'geometric decay',n);
for(const [n,token] of [
 ['aksoy_p93_97.tex','\\textbf{定理 42'],
 ['aksoy_p93_97.tex','|y_{n_k}-x|'],
 ['aksoy_p139_147.tex','\\sum_{k=1}^N p^{k!}'],
 ['aksoy_p139_147.tex','最终周期'],
 ['aksoy_p103_107.tex','$a<b$']
])assert(src[n].includes(token),'proof text preserved',n);
const figures=[
 ...Array.from({length:16},(_,i)=>'1-'+(i+34)),
 ...Array.from({length:5},(_,i)=>'2-'+(i+1))
];
for(const key of figures){
 const appearances=names.reduce((sum,n)=>
  sum+src[n].split('\\label{fig:'+key+'}').length-1,0);
 assert(appearances===1,'figure labels unique',key);
}
for(const n of names){
 const s=src[n],stack=[];
 for(const match of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(match[1]==='begin')stack.push(match[2]);
  else assert(stack.pop()===match[2],'environments matched',n);
 }
 assert(stack.length===0,'environment closes',n);
 let braces=0;
 for(let k=0;k<s.length;k++){
  if(s[k]==='%'&&(k===0||s[k-1]!=='\\')){
   k=s.indexOf('\n',k);if(k<0)break;continue;
  }
  if(s[k]==='\\'&&['{','}'].includes(s[k+1])){k++;continue}
  braces+=s[k]==='{'?1:s[k]==='}'?-1:0;
  if(braces<0)throw Error('TeX braces underflow '+n);
 }
 assert(braces===0,'braces match',n);
}
if(count!==1314)throw Error('Expected 1314; got '+count);
console.log('PASS '+count+' local static/numeric checks',groups);
