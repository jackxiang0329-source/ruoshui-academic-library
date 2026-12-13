"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function neg(a){return[-a[0],a[1]]}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function pow(a,n){return q(a[0]**B(n),a[1]**B(n))}
for(let N=3;N<=64;N++){let n=B(N),p1=0n,p2=0n,b=[];for(let r=0;r<N;r++){let p=B(r)*(n-B(r));p1+=p;p2+=p*p;b.push(n*n-1n-6n*p)}ck("I798 zero mean",b.reduce((a,x)=>a+x,0n)===0n);ck("I799 polynomial sums",6n*p1===n*(n*n-1n)&&30n*p2===n**5n-n);for(let r=0;r<N;r++)ck("I798 discrete Poisson",2n*b[r]-b[(r+1)%N]-b[(r+N-1)%N]===12n*(r===0?n-1n:-1n));ck("I799 squared trace",5n*b.reduce((s,x)=>s+x*x,0n)===n*(n*n-1n)*(n*n+11n))}
for(let v=2;v<=7;v++)for(let u=1;u<v;u++){let x=q(B(u),B(v)),x2=mul(x,x),d=add(q(1n),neg(x2));for(let K=1;K<=8;K++){for(let i=0;i<=K;i++)for(let j=0;j<=K;j++){let a=mul(pow(x,Math.abs(i-j)),j===0||j===K?q(1n):add(q(1n),x2));if(j>0)a=add(a,neg(mul(x,pow(x,Math.abs(i-j+1)))));if(j<K)a=add(a,neg(mul(x,pow(x,Math.abs(i-j-1)))));ck("I818 inverse multiplication",eq(a,i===j?d:q(0n)))}}}
function J(n,k){let sum=0n;for(let d=1;d<=n;d++)if(n%d===0&&d<n)sum+=J(d,k);return B(n)**B(k)-sum}
for(let k=2;k<=8;k+=2){let j=Array.from({length:31},(_,n)=>n?J(n,k):0n);for(let m=1;m<=30;m++)for(let n=1;n<=30;n++){let s=0n;for(let d=1;d<=Math.min(m,n);d++)if(m%d===0&&n%d===0)s+=j[d];ck("I814 Jordan Gram factor",s===gcd(B(m),B(n))**B(k))}}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
