'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
let rho=.28;for(let i=0;i<12;i++)rho-=(rho+Math.log(rho)+1)/(1+1/rho);
const K=rho/(1+rho)*Math.log(Math.sqrt(2*Math.PI)*(1+rho)/rho);
function lj(n,a){let sum=0,N=4000,R=12;for(let i=0;i<N;i++){const s=(i+.5)*R/N;if(s<a)sum+=Math.exp(n*Math.log1p(-s/a)-s)*R/N}return n*Math.log(a)+a+Math.log(sum)}
for(const n of [101,201,501,1001]){let fact=0;for(let i=1;i<=n;i++)fact+=Math.log(i);let l=.2*n,h=.4*n;for(let j=0;j<45;j++){const m=(l+h)/2;if(lj(n,m)<fact)l=m;else h=m}t(Math.abs((l+h)/2-rho*n-rho*Math.log(n)/(2*(1+rho))-K)<.04,"054 constant")}
const c=k=>(-1)**k*2**(-(k+1)/2)*Math.sin((k+1)*Math.PI/4);
for(let m=1;m<=40;m++){const d=c(m-1)+2*c(m);t(Math.abs((d-c(m-1))/2-c(m))<1e-12,"055 slope");t((Math.abs(d)<1e-14)===(m%4===2),"055 jump")}
for(let M of [4,8,16,32,64]){let sum=0,N=4096;for(let k=0;k<N;k++){const x=Math.PI*(k+.5)/N;sum+=(Math.sin(M*x)/(M*Math.sin(x)))**4*Math.PI/N}t(Math.abs(sum-Math.PI*(2*M*M+1)/(3*M**3))<1e-12,"056 fourth")}
for(let m=1;m<=20;m++)for(let x of [.001,.002,.004]){let sum=0,N=100;for(let k=0;k<N;k++){const s=x*(k+.5)/N;sum+=-Math.expm1((m+.5)*Math.log1p(-s*s))/s*x/N}t(Math.abs(sum/x**2-(2*m+1)/4)<.002,"057 endpoint")}
for(let m=0;m<=10;m++)for(let x of [10,20,50,100]){const z=1/x,L=Math.log(2*x);let sum=0,N=2000;for(let k=0;k<N;k++){const v=z*(k+.5)/N;const log=Math.log(2/v);const correction=Math.log1p((Math.sqrt(1+v*v)-1)/2);sum+=v*(Math.expm1(-(m+2)*Math.log1p(v*v))*log+Math.exp(-(m+2)*Math.log1p(v*v))*correction)*z/N}const target=-(m+2)*L/4-(m+1)/16;t(Math.abs(sum*x**4-target)<.8,"058 next")}
for(let u of [100,200,500,1000]){const z=1/u;let s0=0,s1=0,s2=0,N=1000;for(let i=0;i<N;i++){const v=z*(i+.5)/N,D=1+v+v*v;s0+=1/D*z/N;s1+=(1+v)/D*z/N;s2+=v/D*z/N}t(Math.abs(-u*s0+1)<.01,"059 r0");t(Math.abs(u*s1-1)<.01,"059 r1");t(Math.abs(-u*u*s2+.5)<.01,"059 r2")}
return n}
console.log('通过：'+tests());
