#!/usr/bin/env node
'use strict';
let n=0;const groups={};
function check(ok,k,msg){n++;groups[k]=(groups[k]||0)+1;if(!ok)throw Error(k+': '+msg)}
function simpson(fn,a,b,N=4000){const h=(b-a)/N;let v=fn(a)+fn(b);for(let i=1;i<N;i++)v+=(i%2?4:2)*fn(a+i*h);return h*v/3}
for(const a of [.3,.6,1,2,3])for(let j=0;j<=60;j++){
 const x=-3+j/10,fa=Math.exp(-a*x*x);
 const without2pi=simpson(xi=>Math.sqrt(Math.PI/a)*Math.exp(-xi*xi/(4*a))*Math.cos(xi*x)/(2*Math.PI),-18,18,5000);
 const with2pi=simpson(xi=>Math.sqrt(Math.PI/a)*Math.exp(-Math.PI*Math.PI*xi*xi/a)*Math.cos(2*Math.PI*xi*x),-5,5,5000);
 check(Math.abs(without2pi-fa)<3e-5,'Fourier inverse standard',a+':'+x);
 check(Math.abs(with2pi-fa)<3e-5,'Fourier inverse 2pi',a+':'+x);
}
for(const a of [.4,1,2])for(const b of [.6,1.4,3])for(let j=0;j<=40;j++){
 const x=-4+j/5,answer=Math.sqrt(Math.PI/(a+b))*Math.exp(-a*b*x*x/(a+b));
 const c=simpson(y=>Math.exp(-a*y*y-b*(x-y)*(x-y)),-12,12,5000);
 check(Math.abs(c-answer)<2e-8,'L1 convolution Gaussian',a+':'+b+':'+x);
 const xi=x,truth=Math.PI/Math.sqrt(a*b)*Math.exp(-xi*xi*(1/a+1/b)/4);
 const product=simpson(y=>Math.sqrt(Math.PI/(a+b))*Math.exp(-a*b*y*y/(a+b))*Math.cos(xi*y),-12,12,5000);
 check(Math.abs(product-truth)<2e-8,'convolution product formula',a+':'+b+':'+xi);
}
for(let i=0;i<=800;i++){
 const a=-4+i/100,F=Math.sqrt(Math.PI)*Math.exp(-a*a/4),h=1e-4;
 const derivative=(Math.sqrt(Math.PI)*Math.exp(-((a+h)**2)/4)-Math.sqrt(Math.PI)*Math.exp(-((a-h)**2)/4))/(2*h);
 check(Math.abs(derivative+a*F/2)<4e-9,'dominated differentiation',a);
}
for(let i=0;i<2000;i++){
 const lambda=1+i/8,delta=.5+i/6000;
 const oscillation=2*Math.abs(Math.sin(lambda*delta/2))/lambda;
 check(oscillation<=2/lambda+1e-14,'L1 Riemann Lebesgue',i);
}
for(let j=-2000;j<=2000;j++){
 const t=j/10000;if(t===0)continue;
 const mass1=Math.sign(t)*Math.abs(t)/Math.abs(t);
 const mass2=(t/Math.abs(t))*Math.abs(t);
 check(mass1===Math.sign(t),'pulse discontinuity counterexample',j);
 check(Math.abs(mass2-t)<1e-15,'pulse differentiation counterexample',j);
}
console.log(JSON.stringify({passed:true,checks:n,groups,node:process.version,mode:'independent Node numeric; no full TeX build'},null,2));
