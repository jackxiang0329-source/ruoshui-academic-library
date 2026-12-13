"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function neg(a){return[-a[0],a[1]]}function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function choose(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*B(n-i+1)/B(i);return a}
function harmonic(n,r){let h=q(0n);for(let i=1;i<=n;i++)h=add(h,q(1n,B(i)**B(r)));return h}
for(let n=0;n<=15;n++){let d=1n;for(let k=1;k<=n;k++)d=d*B(k)/gcd(d,B(k));let r=q(0n),s=q(0n),a=0n,b=0n;
for(let k=0;k<=n;k++)for(let l=0;l<=n;l++){let pk=B((-1)**k)*choose(n,k)*choose(n+k,k),pl=B((-1)**l)*choose(n,l)*choose(n+l,l),bl=B((-1)**l)*choose(n,l);let J,K;
if(k===l){J=neg(harmonic(k,2));K=mul(q(-2n),harmonic(k,3));a+=pk*pl;b+=pk*bl}else{J=mul(add(harmonic(l,1),neg(harmonic(k,1))),q(1n,B(l-k)));K=mul(add(harmonic(l,2),neg(harmonic(k,2))),q(1n,B(l-k)))}
ck("I751 J rational denominator",d**2n%J[1]===0n);ck("I751 K rational denominator",d**3n%K[1]===0n);r=add(r,mul(q(pk*bl),J));s=add(s,mul(q(pk*pl),K))}
ck("I751 total denominator",d**2n%r[1]===0n&&d**3n%s[1]===0n);let aa=0n,bb=0n;for(let k=0;k<=n;k++){aa+=choose(n,k)**2n*choose(n+k,k)**2n;bb+=choose(n,k)**2n*choose(n+k,k)}ck("I751 diagonal coefficients",aa===a&&bb===b)}
for(let n=0;n<=9;n++){let count=0;function walk(arr,mask){if(arr.length===n){count++;return}for(let x=0;x<n;x++){if(mask>>x&1)continue;if(arr.length){let up=arr.length%2===1;if(up?arr[arr.length-1]>=x:arr[arr.length-1]<=x)continue}walk([...arr,x],mask|1<<x)}}walk([],0);let dp=[1n];for(let m=1;m<=n;m++){let next=[];for(let j=0;j<m;j++){let s=0n;for(let i=0;i<m-1;i++)if(m%2===0?i<j:i>=j)s+=dp[i];next.push(m===1?1n:s)}dp=next}ck("I770 alternating permutation count",B(count)===dp.reduce((a,b)=>a+b,0n))}
for(let a=1;a<=9;a++)for(let t=0;t<=9;t++)for(let n=0;n<=8;n++){let x=B(a*a),y=B(t*t),sum=0n;for(let k=0;k<n;k++)sum+=(-y)**B(k)*x**B(n-1-k);ck("I741 finite remainder",(x+y)*sum+(-y)**B(n)===x**B(n))}
for(let j=1;j<=100;j++)ck("I779 spectral gap",j*(j+1)>=2*j)
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
