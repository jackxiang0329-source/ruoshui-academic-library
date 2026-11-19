// Fixed 8-round page review; pass 1/8, original PDF physical pages 14, 22–25.
// Run in this TeX source directory: node qa_eight_pass01e_sets_cardinals.js
// Verifies 1,259 finite/computational and structural assertions.
// These tests do not replace the general proof, textual page QA, or XeLaTeX.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname, '../..','aksoy_main.tex'),'utf8');
let checks=0;
function ok(condition,context){if(!condition)throw Error('FAIL '+context);checks++}
for(let n=0;n<=5;n++)for(let m=0;m<=5;m++){
 let hasInjection=false,hasSurjection=false,count=0;
 const visit=values=>{
  if(values.length===n){
   count++;
   if(new Set(values).size===n)hasInjection=true;
   if(new Set(values).size===m)hasSurjection=true;
   return;
  }
  for(let y=0;y<m;y++)visit([...values,y]);
 };
 visit([]);
 ok(count===(n===0?1:m===0?0:m**n),'finite function count '+n+'/'+m);
 ok(hasInjection===(n<=m),'finite injectivity '+n+'/'+m);
 ok(hasSurjection===(m===0?n===0:n>=m),'surjective with empty case '+n+'/'+m);
}
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
const seq=[];
for(let s=2;s<=40;s++)for(let p=1;p<s;p++){
 const q=s-p;
 if(gcd(p,q)!==1)continue;
 const key=p+'/'+q;
 ok(!seq.includes(key),'coprime diagonal unique '+key);
 seq.push(key);
}
const expected=['1/1','1/2','2/1','1/3','3/1','1/4','2/3','3/2','4/1'];
for(let i=0;i<expected.length;i++)
 ok(seq[i]===expected[i],'diagonal prefix '+i);
for(let q=1;q<=12;q++)for(let p=1;p<=12;p++)
 if(gcd(p,q)===1)ok(seq.includes(p+'/'+q),'diagonal coverage '+p+'/'+q);
for(let n=0;n<=18;n++)ok(2**n>n,'finite Cantor cardinality n='+n);
for(let i=-70;i<=70;i++){
 const x=i/7,y=.5*(1+x/(1+Math.abs(x))),t=2*y-1,
  x2=t/(1-Math.abs(t));
 ok(y>0&&y<1,'R to interval '+i);
 ok(Math.abs(x2-x)<1e-9,'interval inverse '+i);
}
for(let k=1;k<=199;k++){
 const y=k/200,t=2*y-1,x=t/(1-Math.abs(t));
 ok(Math.abs(.5*(1+x/(1+Math.abs(x)))-y)<1e-12,'interval to R '+k);
}
for(const needle of [
 '真类是不能作为集合的类',
 '\\mathcal R\\in\\mathcal R',
 'p^{-1}(\\{y\\})',
 '\\exists\\text{满射 }p:X\\to Y',
 '\\lvert Y\\rvert\\le\\lvert X\\rvert',
 'y_0\\in Y',
 '3/1$ 是第 $5$ 项',
 '\\gcd(p,q)=1',
 '$X=Y=\\varnothing$',
 '集合可以具有\\textbf{算法上不可判定}'
])ok(src.includes(needle),'mathematical source text '+needle);
const env=[];
for(const v of src.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
 if(v[1]==='begin')env.push(v[2]);
 else ok(env.pop()===v[2],'TeX environment '+v[2]);
}
ok(env.length===0,'TeX environments closed');
let level=0;
for(let k=0;k<src.length;k++){
 if(src[k]==='%'&&(k===0||src[k-1]!=='\\')){
  const next=src.indexOf('\n',k);if(next<0)break;k=next;continue;
 }
 if(src[k]==='\\'&&['{','}'].includes(src[k+1])){k++;continue}
 if(src[k]==='{')level++;
 if(src[k]==='}')level--;
 if(level<0)throw Error('TeX brace underflow');
}
ok(level===0,'TeX braces balanced');
if(checks!==1259)throw Error('Expected 1259 checks; observed '+checks);
console.log('PASS:',checks,'finite math/structural checks; PDF compilation not run');
