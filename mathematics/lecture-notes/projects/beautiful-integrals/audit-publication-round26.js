"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function cmp(a,b){let x=a[0]*b[1]-a[1]*b[0];return x<0n?-1:x>0n?1:0}
function fact(n){let a=1n;for(let i=1;i<=n;i++)a*=B(i);return a}
function choose(n,k){return fact(n)/fact(k)/fact(n-k)}
for(let m=1;m<=12;m++){let moments=[q(1n)];for(let k=1;k<=10;k++)moments.push(q(0n));for(let i=0;i<m;i++){let old=moments;moments=old.map((_,k)=>{let s=q(0n);for(let j=0;j<=k;j++)s=add(s,mul(q(choose(k,j),B(k-j+1)),old[j]));return s})}for(let k=0;k<=10;k++){let s=0n;for(let j=0;j<=m;j++)s+=(-1n)**B(m-j)*choose(m,j)*B(j)**B(m+k);ck("I949 uniform-sum moment",eq(moments[k],q(fact(k)*s,fact(m+k))))}}
for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let d=1;d<=5;d++){let weights=[a,b,d].map(B);for(let N=3;N<=15;N++){let ns=[1,1,1];for(let z=3;z<N;z++){let i=0;for(let j=1;j<3;j++)if(cmp(q(weights[j],B(ns[j]*(ns[j]+1))),q(weights[i],B(ns[i]*(ns[i]+1))))>0)i=j;ns[i]++}let cost=ns.reduce((s,n,i)=>add(s,q(weights[i],B(n))),q(0n));let min=null,count=0;for(let i=1;i<N-1;i++)for(let j=1;j<N-i;j++){let k=N-i-j;let x=add(add(q(weights[0],B(i)),q(weights[1],B(j))),q(weights[2],B(k)));if(min===null||cmp(x,min)<0){min=x;count=1}else if(eq(x,min))count++}ck("I968 greedy exhaustive optimum",eq(cost,min));if(N>3){let left=ns.map((n,i)=>q(weights[i],B(n*(n+1)))).reduce((x,y)=>cmp(x,y)>0?x:y);let right=ns.flatMap((n,i)=>n>1?[q(weights[i],B((n-1)*n))]:[]).reduce((x,y)=>cmp(x,y)<0?x:y);ck("I968 uniqueness threshold",(cmp(left,right)<0)===(count===1))}}}
for(let n=1;n<=25;n++)for(let k=0;k<=n;k++){let s=0n;for(let j=0;j<=n;j++)s+=(-1n)**B(n-j)*choose(n,j)*B(j)**B(k);ck("I952 finite difference moment",s===(k===n?fact(n):0n))}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
