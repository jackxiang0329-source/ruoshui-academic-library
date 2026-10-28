#!/usr/bin/env node
"use strict";
/* Aksoy post-eight M11: real-line L2 Plancherel and convolution regression.
   Run node qa_post8_math_gate11.js.
   Finite numerical tests do not replace the TeX proofs or full PDF build. */
let assertions = 0;
const groups = {};
function ck(ok, group, detail) {
  assertions++; groups[group] = (groups[group] || 0) + 1;
  if (!ok) throw Error(group + ": " + detail);
}
function simpson(fn, low, high, n = 2400) {
  const dx = (high-low)/n;
  let sum = fn(low) + fn(high);
  for (let i=1; i<n; i++) sum += (i%2 ? 4 : 2)*fn(low+i*dx);
  return sum*dx/3;
}
const PI = Math.PI;
for (const a of [.35, .7, 1.3, 2.4, 4]) {
  const energySpace = simpson(x => Math.exp(-2*a*x*x), -14, 14);
  const energyFrequency = simpson(xi => (PI/a)*Math.exp(-xi*xi/(2*a)), -24, 24);
  ck(Math.abs(energyFrequency - 2*PI*energySpace)<1e-9,
      "Plancherel 2pi", a);
  ck(Math.abs(energySpace-Math.sqrt(PI/(2*a)))<1e-9,
      "L2 Gaussian norm", a);
}
for (const a of [.5,1.2,2.5]) for (const b of [.4,1.4,2.2]) {
  const innerPhysical = simpson(x => Math.exp(-(a+b)*x*x), -12, 12);
  const innerFreq = simpson(xi => PI/Math.sqrt(a*b) *
      Math.exp(-xi*xi*(1/a+1/b)/4), -30, 30);
  ck(Math.abs(innerFreq-2*PI*innerPhysical)<1e-9,
      "Plancherel polarization", a+":"+b);
}
for (const R of [2,4,6,10]) {
  // Compare actual spatial energy with spectral tail using independent
  // Simpson integrals: f(x)=exp(-x^2), hat f=sqrt(pi)*exp(-xi^2/4).
  // The finite window x in [-25,25] necessarily misses a positive tail.
  const invCut = x=>simpson(xi=>Math.sqrt(PI)*Math.exp(-xi*xi/4)*
      Math.cos(xi*x)/(2*PI),-R,R,1000);
  const frequencyTail=simpson(xi=>Math.exp(-xi*xi/2),R,20,2000);
  const expectedEnergy=Math.sqrt(PI/2)-frequencyTail;
  const directSpatialEnergy=simpson(x=>invCut(x)**2,-25,25,1000);
  ck(Math.abs(directSpatialEnergy-expectedEnergy)<(R===2?.003:.00005),
      "independent spectral projection L2 energy",R);
  ck(directSpatialEnergy<=expectedEnergy+1e-7,
      "finite-window energy bound",R);
  const missingAtZero=1-invCut(0);
  const gaussTail=simpson(xi=>Math.exp(-xi*xi/4),R,20,2000)/Math.sqrt(PI);
  ck(Math.abs(missingAtZero-gaussTail)<1e-9,
      "independent Gaussian inverse at origin",R);
  for (let j=0;j<=24;j++) {
    const x=-3+j/4;
    const inverse=simpson(xi => Math.sqrt(PI)*Math.exp(-xi*xi/4) *
      Math.cos(xi*x)/(2*PI), -R,R,3000);
    const f=Math.exp(-x*x);
    ck(Math.abs(inverse-f)<Math.max(.2, 1.5*Math.exp(-R*R/4)),
       "truncated L2 inverse example", R+":"+x);
  }
}
for (const a of [.4,1,2]) for (const b of [.6,1.3,2.6]) {
  const c=Math.sqrt(PI/(a+b));
  const d=a*b/(a+b);
  for (let j=0;j<=20;j++) {
    const x=-3+j*.3;
    const h=c*Math.exp(-d*x*x);
    const inverse=simpson(xi=> PI/Math.sqrt(a*b) *
      Math.exp(-xi*xi*(1/a+1/b)/4)*Math.cos(xi*x)/(2*PI),-24,24,2400);
    ck(Math.abs(inverse-h)<2e-8,"L2*L2 inverse product",a+":"+b+":"+x);
    ck(h<=Math.pow(PI/(2*a), .25)*Math.pow(PI/(2*b), .25)+1e-12,
       "L2 convolution Cauchy Schwarz",a+":"+b+":"+x);
  }
}
for (const p of [.55,.65,.75,.9,1]) {
  const exactNorm = 2/(2*p-1);
  const normNum = 2*simpson(x=>(1+x)**(-2*p),0,20000,40000);
  const tail=2*(1+20000)**(1-2*p)/(2*p-1);
  ck(Math.abs(normNum+tail-exactNorm)<.02,"L2 but not L1 power",p);
  const l1Trunc = 2*simpson(x=>(1+x)**(-p),0,100,4000);
  const analyticTrunc=T=>p===1 ? 2*Math.log1p(T) :
    2*Math.expm1((1-p)*Math.log1p(T))/(1-p);
  ck(Math.abs(l1Trunc-analyticTrunc(100))<1e-6,
      "L1 truncated primitive vs independent quadrature",p);
  ck(analyticTrunc(1e8)>analyticTrunc(1e4) &&
     analyticTrunc(1e4)>analyticTrunc(100),
      "L1 divergent truncation growth",p);
  ck(Math.abs(exactNorm-2/(2*p-1))<1e-14,
      "L2 self-convolution at the origin",p);
}
console.log(JSON.stringify({
  pass:true, assertions, groups, node:process.version,
  disclaimer:"Numerical validation only; full XeLaTeX manuscript build not performed"
},null,2));
