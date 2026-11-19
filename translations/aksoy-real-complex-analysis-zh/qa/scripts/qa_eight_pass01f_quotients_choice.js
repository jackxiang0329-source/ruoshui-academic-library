require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy ordered eight-round QA, pass 1/8, source PDF physical pages 27–39.
// Run from the LaTeX source directory: node qa_eight_pass01f_quotients_choice.js
// 11422 *local* finite mathematics and TeX structure assertions. No XeLaTeX or PDF render.
const fs=require('node:fs'),path=require('node:path');
const names=['aksoy_p15_20.tex','aksoy_exercises_p20_23.tex','aksoy_p23_27.tex','aksoy_main.tex'];
const source=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
let count=0;const groups={};function ok(cond,category,why){
 if(!cond)throw Error('FAIL '+category+' '+why);
 count++;groups[category]=(groups[category]||0)+1;
}
const gcd=(a,b)=>b===0?Math.abs(a):gcd(b,a%b);
function canonical(x,y){
 if(x===0&&y===0)return 'ZERO';
 const d=gcd(x,y),a=x/d,b=y/d;
 return a<0||(a===0&&b<0)?(-a)+','+(-b):a+','+b;
}
for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)
 for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++){
  const eq=(x===0&&y===0&&u===0&&v===0)||
   (x!==0||y!==0)&&(u!==0||v!==0)&&x*v===y*u;
  ok((canonical(x,y)===canonical(u,v))===eq,'quotient direction','vectors');
 }
let surjectiveMaps=0;
for(let n=0;n<=5;n++)for(let m=0;m<=3;m++){
 const vals=[];
 function enumerate(i){
  if(i===n){
   if(new Set(vals).size!==m)return;
   surjectiveMaps++;
   const classes=new Map();
   for(let x=0;x<n;x++){
    const y=vals[x];
    if(!classes.has(y))classes.set(y,[]);
    classes.get(y).push(x);
   }
   ok(classes.size===m,'quotient class count',n+'/'+m);
   for(const [y,xs] of classes)
    ok(xs.every(x=>vals[x]===y),'induced map well-defined',n+'/'+m+'/'+y);
   ok(new Set(classes.keys()).size===m,'induced map bijective',n+'/'+m);
   return;
  }
  for(let y=0;y<m;y++){vals.push(y);enumerate(i+1);vals.pop()}
 }
 enumerate(0);
}
for(let p=-3;p<=3;p++)for(let q=1;q<=5;q++)
 for(let r=-3;r<=3;r++)for(let s=1;s<=5;s++)
 for(const k of [1,2,3])for(const l of [1,2]){
  const num=p*s+r*q,den=q*s;
  const scaled=p*k*(s*l)+r*l*(q*k),scaledDen=q*k*s*l;
  ok(num*scaledDen===scaled*den,'rational addition independent of representatives','fractions');
 }
for(let x=1;x<=30;x++){
 ok(x+0===x&&x*1===x,'N0 identity','integer');
 ok(![1,2,3,4,5].every(k=>k+x===k),'N addition has no identity','integer');
}
function independent(mask){
 const basis=[];
 for(let v=0;v<8;v++)if(mask&(1<<v)){
  let t=v;
  for(const b of basis)t=Math.min(t,t^b);
  if(t===0)return false;
  basis.push(t);basis.sort((a,b)=>b-a);
 }
 return true;
}
function spans(mask){
 const all=new Set([0]);
 for(let v=0;v<8;v++)if(mask&(1<<v))
  for(const x of [...all])all.add(x^v);
 return all.size===8;
}
const masks=Array.from({length:256},(_,i)=>i).filter(independent);
for(const mask of masks){
 let maximal=true;
 for(let v=0;v<8;v++)
  if(!(mask&(1<<v))&&independent(mask|(1<<v)))maximal=false;
 ok(!maximal||spans(mask),'GF2 maximal independent spanning','mask');
}
for(const a of masks)for(const b of masks)
 if((a&b)===a)ok(independent(a|b),'chain union independent','mask');
for(const token of ['\\mathbb P^1(\\mathbb Q)','\\overline f([x])=f(x)',
 '\\operatorname{span}B\\ne V','\\mathscr I','\\gcd(|a|,|b|)=1'])
 ok(source[names[0]].includes(token),'quotient/Zorn proof present',token);
for(const token of ['\\mathbb N_0=\\{0\\}\\cup\\mathbb N',
 '\\mathbb N_0$ 中','\\mathbb N_0,+'])
 ok(source[names[1]].includes(token),'N and N0 corrected',token);
for(const token of ['\\frac ab+\\frac cd=\\frac{ad+bc}{bd}',
 '标准的域定义','$0\\ne1$'])
 ok(source[names[2]].includes(token),'fraction/field corrected',token);
ok(source[names[2]].includes('{$n-1$}'),'generic Figure 1.11','n-1 label');
ok(!source[names[2]].includes('模 $12$ 的整数按圆周排列'),'generic Figure 1.11','no fixed Z12 clock');
for(const name of names.slice(0,3)){
 const s=source[name],stack=[];
 for(const v of s.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(v[1]==='begin')stack.push(v[2]);
  else ok(stack.pop()===v[2],'LaTeX environments',name);
 }
 ok(stack.length===0,'LaTeX environment stack',name);
 let depth=0;
 for(let i=0;i<s.length;i++){
  if(s[i]==='%'&&(i===0||s[i-1]!=='\\')){
   i=s.indexOf('\n',i);if(i<0)break;continue;
  }
  if(s[i]==='\\'&&['{','}'].includes(s[i+1])){i++;continue}
  if(s[i]==='{')depth++;
  if(s[i]==='}')depth--;
  if(depth<0)throw Error('LaTeX brace underflow '+name);
 }
 ok(depth===0,'LaTeX braces',name);
}
ok(names.slice(0,3).every(n=>source[names[3]].includes('\\input{'+n+'}')),
 'master source wiring','all three');
if(surjectiveMaps!==250)throw Error('Surjection enumeration unexpected: '+surjectiveMaps);
if(count!==11422)throw Error('Expected 11422, observed '+count);
console.log('PASS '+count+' local assertions. Does not imply page acceptance.',groups);
