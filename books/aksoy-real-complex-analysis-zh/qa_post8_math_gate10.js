#!/usr/bin/env node
'use strict';
/* Aksoy post8 gate10 mathematical numeric regression, standalone Node 22.
 * No TeX compilation or universal mathematical proof is implied. */
let count=0;const groups={};
function ck(cond,key,label){count++;groups[key]=(groups[key]||0)+1;if(!cond)throw Error(key+': '+label)}
function simpson(fn,a,b,N=4000){
 const step=(b-a)/N;let s=fn(a)+fn(b);
 for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(a+i*step);
 return s*step/3;
}
function gauss(eps,y){return Math.exp(-((y/eps)**2))/(Math.sqrt(Math.PI)*eps)}
function smoothedStep(eps,x){return simpson(t=>gauss(eps,x-t),0,1,20000)}
function spectralStep(eps,x){
 // Real part of exp(ix xi)*hat[1_(0,1)](xi).
 return simpson(xi=>{
 const sinc=xi===0?1:2*Math.sin(xi/2)/xi;
 return sinc*Math.cos(xi*(x-.5))*Math.exp(-eps*eps*xi*xi/4);
 },-400,400,24000)/(2*Math.PI);
}
// Both sides of Gaussian inversion, midpoint at genuine jumps and single-point invariance.
for(const eps of [.6,.3,.15,.075,.0375]){
 for(const x of [-.5,0,.25,.5,.75,1,1.5]){
  const spatial=smoothedStep(eps,x),spectral=spectralStep(eps,x);
  ck(Math.abs(spatial-spectral)<2e-6,'Abel real/frequency equality',eps+':'+x);
  ck(spatial>=-1e-12&&spatial<=1+1e-12,'positive Abel approximate identity',eps+':'+x);
 }
}
for(const eps of [.15,.075,.0375,.01875]){
 for(const x of [0,1]){
  const v=smoothedStep(eps,x);
  ck(Math.abs(v-.5)<2e-6,'Abel jump midpoint',eps+':'+x);
 }
 ck(Math.abs(smoothedStep(eps,.5)-1)<.001,'Abel continuity point',eps);
 ck(smoothedStep(eps,-.5)<.001,'Abel outside interval',eps);
}
// Parseval and real/complex coefficient normalization.
for(let j=0;j<180;j++){
 const a=(j%17-8)/6,b=(j%13-6)/5,c=(j%11-5)/4,d=(j%7-3)/3;
 const f=x=>a+b*Math.cos(x)+c*Math.sin(2*x)+d*Math.cos(3*x);
 const energy=simpson(x=>f(x)**2,-Math.PI,Math.PI,2048)/(2*Math.PI);
 const coef=a*a+(b*b+c*c+d*d)/2;
 ck(Math.abs(energy-coef)<2e-12,'Parseval real orthogonal harmonics',j);
 // Finite projection at frequencies <=1: residual sin2 and cos3.
 const trunc=simpson(x=>(f(x)-a-b*Math.cos(x))**2,-Math.PI,Math.PI,2048)/(2*Math.PI);
 ck(Math.abs(trunc-(c*c+d*d)/2)<2e-12,'L2 projection energy identity',j);
}
// Complex Fourier coefficients for f(x)=3+e^{ix}+2i e^{-2ix}.
const energy=simpson(x=>{
 const real=3+Math.cos(x)+2*Math.sin(2*x);
 const imag=Math.sin(x)+2*Math.cos(2*x);
 return real*real+imag*imag;
},-Math.PI,Math.PI,4096)/(2*Math.PI);
ck(Math.abs(energy-14)<1e-12,'complex Parseval normalization','3+exp(ix)+2i exp(-2ix)');
let rhs=Math.PI*Math.PI/2;
for(let k=1;k<=5001;k+=2)rhs+=16/(Math.PI*Math.PI*k**4);
ck(Math.abs(rhs-2*Math.PI*Math.PI/3)<1e-11,'Parseval absolute value coefficients','|x|');
// For square-wave Fourier energy, finite truncations stay <= exact L2 norm and tend to it.
let sq=0;
for(let k=1;k<=5001;k+=2){
 sq+=16/(Math.PI*Math.PI*k*k);
 ck(sq<=2+1e-11,'Bessel bound square wave',k);
}
ck(Math.abs(sq-2)<.002,'Parseval square wave limit',sq);
// Standard orthogonality of periodic complex frequencies.
for(let n=-24;n<=24;n++)for(let m=-24;m<=24;m++){
 const frequency=n-m;
 const real=frequency===0?1:simpson(x=>Math.cos(frequency*x),-Math.PI,Math.PI,1024)/(2*Math.PI);
 ck(Math.abs(real-(frequency===0?1:0))<2e-12,'complex exponential orthogonality',n+':'+m);
}
console.log(JSON.stringify({pass:true,assertions:count,groups,node:process.version,limitations:'Finite mathematical checks; no XeLaTeX build'},null,2));
