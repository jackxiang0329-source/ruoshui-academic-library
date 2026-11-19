require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy strict stage 4/8, original PDF physical pages 153–202.
// Run from source folder: node qa_eight_pass04_153_202.js
// These 3196 finite-sample/source assertions were executed in V8 against
// the current GitHub content; this committed JS has not run independently in Node.
// No local output artifacts, XeLaTeX or visual/PDF proof is claimed.
const fs=require('node:fs'),path=require('node:path');
const names=[
 'aksoy_p139_147.tex','aksoy_p148_155.tex','aksoy_p155_161.tex',
 'aksoy_p162_164.tex','aksoy_p165_173.tex','aksoy_p173_182.tex',
 'aksoy_p183_191.tex','aksoy_p191_199.tex','aksoy_p199_203.tex'
];
const S=Object.fromEntries(names.map(n=>
 [n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let total=0;const groups={};
function ck(valid,key,why){
 if(!valid)throw Error('FAIL '+key+' '+why);
 total++;groups[key]=(groups[key]||0)+1;
}
const e=Math.exp(-1/3);
for(let i=0;i<=200;i++){
 const x=1/3+(2/3)*i/200,y=Math.exp(-x);
 ck(y>=1/3-1e-12&&y<=1+1e-12,'exp selfmap',i);
 ck(Math.exp(-x)<=e+1e-12,'exp derivative contraction',i);
}
for(let i=0;i<=200;i++){
 const x=.6+.2*i/200,y=1/(1+x*x),der=2*x/(1+x*x)**2;
 ck(y>=.6-1e-12&&y<=.8+1e-12,'g selfmap',i);
 ck(der<=9/(8*Math.sqrt(3))+1e-12,'g contraction bound',i);
}
let xx=.5;
for(let n=1;n<=200;n++){
 xx=Math.exp(-xx);
 ck(xx>=1/3&&xx<=1,'exp iteration invariant',n);
}
xx=.5;
for(let n=1;n<=200;n++){
 xx=1/(1+xx*xx);
 ck(xx>=.6&&xx<=.8,'g iteration enters J',n);
}
for(const p of [2,3,5]){
 const val=x=>{
  if(x===0)return 0;
  let k=0;x=Math.abs(x);
  while(x%p===0){x/=p;k++;}
  return p**(-k);
 };
 for(let a=-12;a<=12;a++)
  for(let b=-12;b<=12;b++)
   ck(val(a+b)<=Math.max(val(a),val(b))+1e-12,
    'p-adic strong triangle',p+'/'+a+'/'+b);
}
const gamma=[
 1/25,1/4,1/16,1/9,1/9,1/16,1/16,4/225,1/16
].reduce((a,b)=>a+b,0);
ck(Math.abs(gamma-39/50)<1e-13,'matrix norm exact',gamma);
ck(Math.sqrt(gamma)<1,'matrix Frobenius contraction',gamma);
for(let j=6;j<=11;j++)
 ck(names.reduce((c,n)=>
   c+S[n].split('\\label{fig:2-'+j+'}').length-1,0)===1,
  'unique figure 2.x',j);
for(const [n,token] of [
 ['aksoy_p173_182.tex','I=[1/3,1]'],
 ['aksoy_p173_182.tex','g(J)=[25/41,25/34]'],
 ['aksoy_p183_191.tex','L\\beta<1'],
 ['aksoy_p191_199.tex','\\varepsilon/2'],
 ['aksoy_p148_155.tex','\\overline w_1'],
 ['aksoy_p165_173.tex','\\sum_{k=m+1}^n']
])ck(S[n].includes(token),'mathematical source anchors',n);
for(const n of names){
 const stack=[];
 for(const m of S[n].matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else ck(stack.pop()===m[2],'TeX environments match',n);
 }
 ck(stack.length===0,'TeX environments closed',n);
 let depth=0,s=S[n];
 for(let k=0;k<s.length;k++){
  if(s[k]==='%'&&(k===0||s[k-1]!=='\\')){
   k=s.indexOf('\n',k);if(k<0)break;continue;
  }
  if(s[k]==='\\'&&['{','}'].includes(s[k+1])){k++;continue;}
  depth+=s[k]==='{'?1:s[k]==='}'?-1:0;
  if(depth<0)throw Error('TeX braces underflow '+n);
 }
 ck(depth===0,'TeX braces balanced',n);
}
if(total!==3196)throw Error('Expected 3196, observed '+total);
console.log('PASS '+total+' local checks',groups);
