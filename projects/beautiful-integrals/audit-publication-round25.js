"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function div(a,b){return q(a[0]*b[1],a[1]*b[0])}
function neg(a){return[-a[0],a[1]]}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function fact(n){let a=1n;for(let i=1;i<=n;i++)a*=B(i);return a}
function choose(n,k){return fact(n)/fact(k)/fact(n-k)}
for(let m=1;m<=20;m++)for(let k=0;k<=2*m;k++){let S=0n;for(let j=0;j<=2*m;j++)S+=(-1n)**B(j)*choose(2*m,j)*B(j)**B(k);ck("I905 finite difference",S===(k===2*m?fact(k):0n))}
for(let m=1;m<=10;m++)for(let a=1;a<=10;a++)for(let h=1;h<=4;h++){let x=Array.from({length:m},(_,i)=>B(a+h*i)),w=x.map((v,i)=>x.reduce((s,z,j)=>i===j?s:mul(s,q(z,z-v)),q(1n)));for(let k=0;k<=m;k++){let S=w.reduce((s,v,i)=>add(s,mul(v,q(x[i]**B(k)))),q(0n));let want=k===0?1n:k===m?(-1n)**B(m-1)*x.reduce((s,v)=>s*v,1n):0n;ck("I903 interpolation moment",eq(S,q(want)))}}
for(let n=5;n<=10;n++)for(let a=1;a<=7;a++)for(let h=0;h<=4;h++){let as=Array.from({length:n},(_,i)=>B(a+h*i)),s=q(B(n-2),2n),coef=[q(1n),s,div(mul(s,add(s,q(-1n))),q(2n))];for(let x of as){let b=[q(1n),q(-x*x,2n),q(3n*x**4n,32n)];coef=coef.map((_,i)=>{let v=q(0n);for(let k=0;k<=i;k++)v=add(v,mul(coef[i-k],b[k]));return v})}let S1=as.reduce((v,x)=>v+x*x,0n),S2=as.reduce((v,x)=>v+x**4n,0n);let v=add(add(div(mul(s,add(s,q(-1n))),q(2n)),neg(mul(s,q(S1,2n)))),add(q(S1*S1,8n),q(-S2,32n)));ck("I929 second low-frequency coefficient",eq(coef[2],v));ck("I929 first low-frequency coefficient",eq(coef[1],add(s,q(-S1,2n))))}
for(let p=1;p<=25;p++){for(let k=0;k<p;k++){let v=0n;let s=q(0n);for(let j=0;j<=k;j++)s=add(s,q(fact(p-1-j),fact(k-j)));ck("I934 tail Taylor coefficient",eq(div(s,q(fact(p))),q(1n,fact(k)*B(p-k))))}let s=q(0n),H=q(0n);for(let j=0;j<p;j++){s=add(s,q(fact(p-1-j),fact(p-j)));H=add(H,q(1n,B(j+1)))}ck("I934 harmonic coefficient",eq(s,H))}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
