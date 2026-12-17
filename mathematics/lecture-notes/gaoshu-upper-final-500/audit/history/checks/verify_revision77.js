"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l);
function poly(a,x){let v=0;for(let i=a.length-1;i>=0;i--)v=v*x+a[i];return v}
function bis(fn,l,r){let fl=fn(l);for(let i=0;i<65;i++){let m=(l+r)/2;if(fn(m)*fl>0)l=m;else r=m}return(l+r)/2}
let P=[1],roots=[],fact=1;
for(let n=2;n<=12;n++){let Q=Array(P.length+1).fill(0);P.forEach((a,k)=>{Q[k]+=(k+1)*a;Q[k+1]+=(k-2*n+2)*a});fact*=n;near(Q[0],1,1e-13,"constant");near(Q.at(-1),(-1)**(n-1)*fact,1e-13,"leading");let endpoints=[0,...roots,Math.max(1,2*(roots.at(-1)||0))];while(poly(Q,endpoints.at(-1))*poly(Q,endpoints.at(-2))>0)endpoints[endpoints.length-1]*=2;let next=[];for(let i=0;i<endpoints.length-1;i++){let l=endpoints[i],r=endpoints[i+1];ok(poly(Q,l)*poly(Q,r)<0,"sign bracket");let z=bis(x=>poly(Q,x),l,r);ok(z>l&&z<r,"interlacing");next.push(z)}near(next.reduce((a,b)=>a*b,1)*fact,1,1e-7,"root product");P=Q;roots=next}
function simp(fn,l,r,n=4000){let h=(r-l)/n,s=fn(l)+fn(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
const rho=bis(c=>c+Math.log(c)+1,.01,1);
for(const n of [101,301,1001,3001]){let logfac=0;for(let j=1;j<=n;j++)logfac+=Math.log(j);function logJ(a){return n*Math.log(a)+a+Math.log(simp(v=>v>=a?0:Math.exp(n*Math.log1p(-v/a)-v),0,30,3000))}let a=bis(x=>logJ(x)-logfac,n*.2,n*.4);near(logJ(a),logfac,1e-11,"root residual");ok(Math.abs(a/n-rho)<.02,"scale");ok(Math.abs((a-rho*n)/Math.log(n)-rho/(2*(1+rho)))<.2,"log correction")}
for(const m of [1,2,5,10,30])for(const x of [.1,.3,.6,.85]){let u=Math.sqrt(1-x*x),sum=0;for(let j=0;j<=m;j++)sum+=u**(2*j+1)/(2*j+1);near(Math.atanh(u)-sum,simp(t=>(1-t*t)**(m+.5)/t,x,1),2e-8,"primitive")}
for(const s of [.3,.7,1,2,3])for(const m of [100,300,1000]){const low=s*s,hi=low+40;let integral=simp(w=>{let a=w>=m?-Infinity:(m+.5)*Math.log1p(-w/m)+w;return .5*m*Math.exp(-w)*Math.expm1(a)/w},low,hi,8000);near(integral,-(s*s+2)*Math.exp(-s*s)/4,.025,"Gaussian correction");for(let j=1;j<=50;j++){let w=j*m/30;let A=w>=m?0:Math.exp((m+.5)*Math.log1p(-w/m));ok(m*(Math.exp(-w)-A)/w<=(3+2*w)*Math.exp(-w)+1e-15,"uniform bound")}}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
