"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function div(a,b){return q(a[0]*b[1],a[1]*b[0])}
function neg(a){return[-a[0],a[1]]}
function pow(a,n){return q(a[0]**B(n),a[1]**B(n))}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function fact(n){let a=1n;for(let i=1;i<=n;i++)a*=B(i);return a}
function choose(n,k){return fact(n)/fact(k)/fact(n-k)}
for(let den=3;den<=18;den++)for(let num=1;2*num<den;num++){let r=q(B(num),B(den)),s=add(q(1n),neg(r)),one=q(1n),mom=[one];for(let k=1;k<=6;k++){let v=q(0n);for(let j=0;j<k;j++)v=add(v,mul(q(choose(2*k,2*j)),mul(pow(r,2*j),mul(pow(s,2*k-2*j),mom[j]))));mom.push(div(v,mul(q(2n),add(one,neg(pow(r,2*k))))))}
ck("I869 variance",eq(mom[1],div(s,mul(q(2n),add(one,r)))));
let m4=add(div(pow(s,3),mul(q(2n),mul(add(one,r),add(one,pow(r,2))))),div(mul(q(3n),mul(pow(r,2),pow(s,2))),mul(q(2n),mul(pow(add(one,r),2),add(one,pow(r,2))))));
ck("I869 fourth moment",eq(mom[2],m4));
ck("I869 cumulant check",eq(mom[2],add(mul(q(3n),pow(mom[1],2)),neg(div(pow(s,4),mul(q(4n),add(one,neg(pow(r,4)))))))))}
for(let n=2;n<=18;n++){let H=q(0n),U=q(0n),S=[],V=[];for(let j=n;j>=1;j--){H=add(H,q(1n,B(j)));U=add(U,q(1n,B(j*j)));S.push(H);V.push(U)}for(let i=0;i<n;i++){let sum=q(0n);for(let j=0;j<n;j++)sum=add(sum,add(mul(q(B(n)),V[Math.min(i,j)]),neg(mul(S[i],S[j]))));ck("I866 covariance row sum",eq(sum,q(0n)))}}
for(let n=1;n<=10;n++){for(let mode=0;mode<3;mode++){let as=Array.from({length:n},(_,i)=>mode===0?1:mode===1?2**i:i+1);let groups={};for(let mask=0;mask<2**n;mask++){let f=0,k=0;for(let i=0;i<n;i++){let sg=(mask>>i&1)?-1:1;f+=sg*as[i];if(sg<0)k++}let a=groups[f]??[0n,0n];let t=k%4;a[t%2]+=t<2?1n:-1n;groups[f]=a}let v=Object.values(groups).reduce((s,a)=>s+a[0]**2n+a[1]**2n,0n);if(mode===0)ck("I897 equal lengths",v===choose(2*n,n));if(mode===1)ck("I897 nonresonant lengths",v===2n**B(n));ck("I897 positive mean",v>0n)}}
function det(A){let n=A.length;if(n===0)return 1n;if(n===1)return A[0][0];let v=0n;for(let k=0;k<n;k++)v+=(-1n)**B(k)*A[0][k]*det(A.slice(1).map(r=>r.filter((_,j)=>j!==k)));return v}
for(let n=3;n<=6;n++)for(let k=1;k<=7;k++)for(let mask=0;mask<2**(n-1);mask++){let l=Array.from({length:n-1},(_,i)=>B((i+k)%5+1)*((mask>>i&1)?-1n:1n));let a=-l.reduce((s,x)=>s+x,0n);if(a<=0n)continue;let m=n-2,last=l[m];let H=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>(i===j?l[i]*last*last:0n)+last*l[i]*l[j]));let lhs=det(H),rhs=-a*l.reduce((s,x)=>s*x,1n)*last**B(2*m-2);ck("I889 constrained determinant",lhs===rhs)}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
