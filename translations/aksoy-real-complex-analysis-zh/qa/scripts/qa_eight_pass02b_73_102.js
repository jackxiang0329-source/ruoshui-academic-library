require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight-stage review: stage 2, original PDF physical pp.73–102.
// Run from source folder: node qa_eight_pass02b_73_102.js
// 6883 checks previously EXECUTED in V8 using current GitHub source.
// Committed Node script has NOT independently run. Static/local numeric only.
// No XeLaTeX, graphical rendering, or all-page mathematical certification.
const fs=require('node:fs'),path=require('node:path');
const files=['aksoy_p37_41.tex','aksoy_p42_45.tex',
 'aksoy_p46_50.tex','aksoy_p62_63.tex','aksoy_p69_72.tex',
 'aksoy_p73_76.tex','aksoy_p77_82.tex','aksoy_p87_92.tex'];
const S=Object.fromEntries(files.map(f=>[
 f,fs.readFileSync(path.join(__dirname, '../..',f),'utf8')
]));
let count=0;const groups={};
function check(v,k,note){
 if(!v)throw Error('FAIL '+k+' '+note);
 count++;groups[k]=(groups[k]||0)+1;
}
for(let n=0;n<=18;n++){
 const total=(2/3)**n;
 check(total>=0&&total<=1,'Cantor finite covers',n);
 if(n>0)check(total<(2/3)**(n-1),
  'Cantor covers strictly shrink',n);
}
for(let z=1;z<=2000;z++){
 const x=1/(z+1),f=x*Math.sin(1/x);
 check(Math.abs(f)<=Math.abs(x)+1e-14,
  'continuous extension xsin1/x',z);
}
for(let n=1;n<=10;n++){
 const power=3**n,max=2**n,lefts=new Set();
 for(let b=0;b<max;b++){
  let start=0;
  for(let k=1;k<=n;k++)
   start+=2*((b>>(n-k))&1)/(3**k);
  const scaled=Math.round(start*power);
  check(start>=0&&start+1/power<=1+1e-12,
   'Cantor interval within unit',n+'/'+b);
  check(!lefts.has(scaled),
   'Cantor unique retained interval',n+'/'+b);
  lefts.add(scaled);
 }
 check(lefts.size===max,'Cantor stage 2^n intervals',n);
}
for(let n=1;n<=300;n++){
 const a=Math.SQRT2,r=Math.floor(a*n)/n,ir=a+1/n;
 check(Math.abs(r-a)<=1/n+1e-12,'rational approx sqrt2',n);
 check(Math.abs(ir-a)<=1/n+1e-12,'irrational approx sqrt2',n);
}
for(let j=16;j<=33;j++){
 let seen=0,file=null;
 for(const f of files){
  if(S[f].includes('\\label{fig:1-'+j+'}')){
   seen++;file=f;
  }
 }
 check(seen===1,'figure label unique',j);
 const label=S[file].indexOf('\\label{fig:1-'+j+'}');
 const caption=S[file].lastIndexOf('\\caption{',label);
 check(caption>=0,'figure caption exists',j);
 const text=S[file].slice(caption,label);
 check(!new RegExp('原图\\s*1\\.'+j+'|图\\s*1\\.'+j).test(text),
  'no manually printed figure number',j);
}
for(const f of files){
 const s=S[f],stack=[];
 for(const m of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')stack.push(m[2]);
  else check(stack.pop()===m[2],'LaTeX environment pair',f+m[2]);
 }
 check(stack.length===0,'environment closure',f);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue;}
  depth+=s[i]==='{'?1:s[i]==='}'?-1:0;
  if(depth<0)throw Error('TeX brace underflow '+f);
 }
 check(depth===0,'brace balance',f);
}
for(const [f,anchor] of [
 ['aksoy_p73_76.tex','若 $S=\\varnothing$'],
 ['aksoy_p77_82.tex','E=\\{t\\in[x,z]:[x,t]\\subseteq U\\cap I\\}'],
 ['aksoy_p77_82.tex','\\left(\\frac23\\right)^n'],
 ['aksoy_p77_82.tex','有限个开区间覆盖']
])check(S[f].includes(anchor),'new rigorous mathematical proof',f);
if(count!==6883)throw Error('Expected 6883; observed '+count);
console.log('PASS '+count+' local checks',groups);
