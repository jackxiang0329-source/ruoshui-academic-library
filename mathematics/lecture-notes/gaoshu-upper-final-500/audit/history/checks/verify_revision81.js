"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function bin(n,k){let v=1;for(let i=1;i<=k;i++)v*= (n-i+1)/i;return v}
for(let j=1;j<=100;j++){let x=-.999+j*.0099;let s=Math.sqrt(1+x),q=(1-s)/(1+s),prev=1;for(let m=1;m<=8;m++){let A=0,B=0;for(let k=0;k<=m;k++){A+=bin(2*m+1,2*k)*(1+x)**k;B+=bin(2*m+1,2*k+1)*(1+x)**k}let value=A/B;near(value,s*(1+q**(2*m+1))/(1-q**(2*m+1)),1e-12,"rational identity");ok(value<=prev+1e-13&&value>=s-1e-13,"decreasing lower domain");prev=value}}
for(let j=1;j<=100;j++){let x=j*.2,s=Math.sqrt(1+x),q=(1-s)/(1+s),prev=1;for(let m=1;m<=8;m++){let A=0,B=0;for(let k=0;k<=m;k++){A+=bin(2*m+1,2*k)*(1+x)**k;B+=bin(2*m+1,2*k+1)*(1+x)**k}let value=A/B;near(value,s*(1+q**(2*m+1))/(1-q**(2*m+1)),1e-12,"rational identity");ok(value>=prev-1e-13&&value<=s+1e-13,"increasing positive domain");prev=value}}
for(let m=1;m<=8;m++){let x=1e-6,s=Math.sqrt(1+x),B=0;for(let k=0;k<=m;k++)B+=bin(2*m+1,2*k+1)*(1+x)**k;near((2**(4*m+1))/((1+s)**(2*m+1)*B),1,3e-5,"contact coefficient")}
function mul(a,b,K){let c=Array(K+1).fill(0);for(let i=0;i<=K;i++)for(let j=0;j+i<=K;j++)c[i+j]+=a[i]*b[j];return c}
for(let m=2;m<=8;m++){let K=8,g=Array(K+1).fill(0);for(let k=1;k<=K;k++)g[k]=bin(m*k,k-1)/k;let a=g.slice();a[0]=1;let power=Array(K+1).fill(0);power[0]=1;for(let i=0;i<m;i++)power=mul(power,a,K);for(let k=1;k<=K;k++)near(g[k],power[k-1],1e-10,"inverse coefficient equation");
let T=1/(m-1),b=T/(1+T)**m,D=(m-1)/(1+T)**(m+1),goal=1/Math.sqrt(2*D);for(let r of [.001,.0003,.0001]){let t=T*(1-r),x=t/(1+t)**m,der=(1-(m-1)*t)/(1+t)**(m+1);near(Math.sqrt(b-x)/der,goal,.004,"fold limit")}}
function moments(n,K){let u=(n+.5)/(3*n+1),M=[1,0];for(let k=1;k<K;k++)M.push(k*(u*(1-u)*M[k-1]+(1-2*u)*M[k])/(3*n+1+k));return M}
function simp(fn,l,r,N=8000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(let n of [1,2,4,10,30]){let u=(n+.5)/(3*n+1),M=moments(n,9),w=t=>Math.exp((n-.5)*Math.log(t)+(2*n-.5)*Math.log1p(-t)+n*Math.log(27/4));let Z=simp(w,0,1);for(let k=0;k<=9;k++)near(simp(t=>w(t)*(t-u)**k,0,1)/Z,M[k],2e-6,"moment integral")}
for(let n of [1000,10000,100000]){let M=moments(n,13),V=1;for(let j=1;j<=6;j++){V*= (2*j-1)*2/27;let W=2*j*(2*j+1)*V/27;ok(Math.abs(n**j*M[2*j]/V-1)<.035,"even scale");ok(Math.abs(n**(j+1)*M[2*j+1]/W-1)<.035,"odd scale")}}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
