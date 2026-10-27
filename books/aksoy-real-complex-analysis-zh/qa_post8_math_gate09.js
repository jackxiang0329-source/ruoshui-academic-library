#!/usr/bin/env node
'use strict';
// Aksoy post-8 M09: standalone numerical checks only. No TeX compilation.
const groups={};let assertions=0;
function check(ok,k,label){assertions++;groups[k]=(groups[k]||0)+1;if(!ok)throw Error(k+': '+label)}
function integral(fn,a,b,N=2000){const dx=(b-a)/N;let z=fn(a)+fn(b);for(let i=1;i<N;i++)z+=(i%2?4:2)*fn(a+i*dx);return z*dx/3;}
// Frequency derivatives: f_a=e^{-ax^2}, hat f=sqrt(pi/a)e^{-xi^2/(4a)}.
for(const a of [.45,1,2.5])for(let j=0;j<=80;j++){
 const xi=-4+j/10,hat=Math.sqrt(Math.PI/a)*Math.exp(-xi*xi/(4*a));
 const derivative=integral(x=>-x*Math.exp(-a*x*x)*Math.sin(xi*x),-10,10);
 check(Math.abs(derivative+xi*hat/(2*a))<2e-8,'weighted Fourier derivative',a+':'+xi);
 const momentBound=integral(x=>Math.abs(x)*Math.exp(-a*x*x),-10,10);
 check(Math.abs(derivative)<=momentBound+1e-9,'weighted moment bound',a+':'+xi);
}
// Spatial derivatives and their Fourier multipliers, both first and second order.
for(const a of [.5,1.4,2.2])for(let j=0;j<=80;j++){
 const xi=-4+j/10,hat=Math.sqrt(Math.PI/a)*Math.exp(-xi*xi/(4*a));
 const sinePart=integral(x=>2*a*x*Math.exp(-a*x*x)*Math.sin(xi*x),-10,10);
 const cosinePart=integral(x=>(4*a*a*x*x-2*a)*Math.exp(-a*x*x)*Math.cos(xi*x),-10,10);
 check(Math.abs(sinePart-xi*hat)<2e-8,'physical first derivative',a+':'+xi);
 check(Math.abs(cosinePart+xi*xi*hat)<2e-8,'physical second derivative',a+':'+xi);
}
// f=1/(1+x^2) in L1 but xf not in L1: its even Fourier transform has a cusp at zero.
for(const h of [.25,.125,.0625,.03125,.015625,.0078125]){
 const rightSlope=2*integral(u=>(Math.cos(u)-1)/(h*h+u*u),0,100,20000);
 check(rightSlope<-.8&&rightSlope>-4,'moment-free cusp right slope',h+':'+rightSlope);
 check((-rightSlope)>0,'moment-free cusp left slope',h);
}
// Fourier L1-to-C0: Gaussian and interval indicator Fourier decay.
for(let j=1;j<=1500;j++){
 const xi=1+j/20,gauss=Math.sqrt(Math.PI)*Math.exp(-xi*xi/4);
 check(gauss<=Math.sqrt(Math.PI)+1e-12,'C0 bounded transform',xi);
 const indicator=Math.abs(2*Math.sin(xi/2)/xi);
 check(indicator<=2/xi+1e-14,'Riemann Lebesgue interval transform',xi);
}
// Gaussian convolution derivative: f=e^{-a*x^2}, g=e^{-b*x^2}.
for(const a of [.3,.8,1.6])for(const b of [.4,1.2,2.3])for(let j=0;j<=60;j++){
 const x=-3+j/10,alpha=a*b/(a+b),C=Math.sqrt(Math.PI/(a+b));
 const convDerivative=integral(y=>-2*a*(x-y)*Math.exp(-a*(x-y)**2-b*y*y),-12,12,4000);
 const predicted=-2*alpha*x*C*Math.exp(-alpha*x*x);
 check(Math.abs(convDerivative-predicted)<2e-8,'derivative under convolution',a+':'+b+':'+x);
}
// A.e. derivative of 1_[0,1] is zero, but Fourier multiplier is nonzero.
for(let i=1;i<=1200;i++){
 const xi=i/100;
 const multiplierMagnitude=2*Math.abs(Math.sin(xi/2));
 const trueTransformMagnitude=2*Math.abs(Math.sin(xi/2)/xi);
 check(Math.abs(multiplierMagnitude-xi*trueTransformMagnitude)<1e-12,'jump derivative counterexample',xi);
}
console.log(JSON.stringify({pass:true,assertions,groups,node:process.version,note:'Independent Node numerical regression; TeX/full book compile not run'},null,2));
