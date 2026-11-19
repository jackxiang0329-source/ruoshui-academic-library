require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Fixed 8-pass review, pass 1/8, original PDF physical 44–48 (printed 32–36).
// Run from this GitHub source directory: node qa_eight_pass01d_core_proofs.js
// 1048 finite sample + static checks, NOT a universal mathematical proof;
// no XeLaTeX, PDF build, or rendered TikZ has been tested by this script.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname, '../..','aksoy_p32_36.tex'),'utf8');
let total=0;const groups={};
function check(cond,group,label){if(!cond)throw Error('FAIL '+group+': '+label);total++;groups[group]=(groups[group]||0)+1;}
for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++){
 check(Math.abs(x+y)<=Math.abs(x)+Math.abs(y),'triangle','x='+x+' y='+y);
 check(Math.abs(Math.abs(x)-Math.abs(y))<=Math.abs(x-y),'reverse-triangle','x='+x+' y='+y);
}
for(let k=2;k<=50;k++)for(const c of [.2,.5,1,1.7,4.8]){
 const left=0,right=1/k,witness=1/(k*k);
 check(left<=witness&&witness<=right,'nested-interval','k='+k);
}
for(let i=-50;i<=50;i++)for(const epsilon of [.01,.1,1]){
 const x=i/7,r=Math.floor((x-epsilon)*10000)+1,q=r/10000;
 check(q>x-epsilon&&q<x+epsilon,'rational density','x='+x+' eps='+epsilon);
}
for(let i=-30;i<=30;i++)for(const epsilon of [.1,.3,1,2]){
 const a=i*.11,b=a+epsilon;
 const ra=a-Math.SQRT2,rb=b-Math.SQRT2;
 const r=(Math.floor(ra*100000)+Math.ceil(rb*100000))/200000;
 const alpha=r+Math.SQRT2;
 check(alpha>a&&alpha<b,'irrational-shift','a='+a+' b='+b);
}
for(const token of [
 '0\\le b-a\\le b_n-a_n',
 '\\boxed{\\bigcap_{n=1}^{\\infty}I_n=\\{a\\}}.',
 'a-\\sqrt2<r<b-\\sqrt2',
 '-(|x|+|y|)\\le x+y\\le|x|+|y|',
 '\\boxed{|x+y|\\le|x|+|y|}'
])check(src.includes(token),'TeX proofs','token='+token);
let env=[];
for(const m of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(m[1]==='begin')env.push(m[2]);
 else check(env.pop()===m[2],'TeX environments',m[2]);
}
check(env.length===0,'TeX environments','closed');
let depth=0;
for(let i=0;i<src.length;i++){
 if(src[i]==='%'&&(i===0||src[i-1]!=='\\')){
  i=src.indexOf('\n',i);if(i<0)break;continue;
 }
 if(src[i]==='\\'&&['{','}'].includes(src[i+1])){i++;continue}
 if(src[i]==='{')depth++;
 if(src[i]==='}')depth--;
 if(depth<0)throw Error('TeX brace underflow');
}
check(depth===0,'TeX braces','balanced');
if(total!==1048)throw Error('Expected exactly 1048; got '+total);
console.log('PASS:',total,'local proof and TeX assertions',groups);
