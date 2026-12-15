'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
for(const j of [20,100,1000])for(let k=0;k<=100;k++){const v=k/100,x=1/(j+v),h=z=>(z-1)**2/(2*(1+z*z));const D=Math.min(h(Math.floor(1/x)*x),h(Math.ceil(1/x)*x))/(x*x);t(Math.abs(D-Math.min(v,1-v)**2/4)<x/4,"013 cluster")}
for(const N of [20,50,100,200,1000]){let S=0;for(let k=1;k<=N;k++)S+=1/(N+k);t(Math.abs(N*N*(S-Math.log(2)+1/(4*N))-1/16)<.001,"014 second")}
let P=1,W=1;for(let k=2;k<=10000;k++){P*=1-1/(2*k-1)**2;const j=k-1;W*=4*j*j/(4*j*j-1);if([2,10,100,1000,10000].includes(k))t(Math.abs(P-k/(2*k-1)*W)<1e-11,"015 product")}t(Math.abs(P-Math.PI/4)<.0001,"015 limit");
for(const x of [.02,.03,.04,.05,.08]){const l=-x*x/2-x**4/12-x**6/45-17*x**8/2520;const z=.5+(1/(x*x)-1/6)*l;t(Math.abs(Math.expm1(z)/x**4+1/120)<.0001,"016 coefficient")}
for(const p of [.5,1,2,3]){const N=1000000,d=N**(-1/p),lower=d*(1-1/N)**N,upper=d*(1+1/p)*2;t(lower>0&&upper>lower,"017 local mass");const n1=1000;let s=0;const K=20000,L=Math.min(1,20*n1**(-1/p));for(let j=0;j<K;j++){let x=L*(j+.5)/K;s+=Math.exp(n1*Math.log1p(-(x**p)))*L/K}const ratio=n1/Math.log(n1)*(-Math.expm1(Math.log(s)/n1));t(Math.abs(ratio-1/p)<.5,"017 rate")}
for(let k=1;k<=150;k++){const x=k/100;t(Math.tan(x)-Math.sin(x)-x**3/2-x**5/8>=-1e-15,"018 sharp inequality")}
return n}
console.log('通过：'+tests());
