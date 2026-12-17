'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};
function H(x){let sum=.5,term=.5;for(let k=1;k<24;k++){term*=x/(k+2);sum+=term}return sum}
for(let k=1;k<=20;k++){const x=k/10000,eps=H(x)-.5;t(Math.abs((x-6*eps)/eps**2+9)<.03,"048 inverse")}
for(let k=1;k<=100;k++){const x=k/20;t(Math.abs(32/9-6*x*x+3*x**3-3*(x-4/3)**2*(x+2/3))<1e-11,"049 factor")}
for(const p of [1.1,1.5,1.9,2,2.2,2.5,2.9,3,3.2,3.5,3.9]){const D=4*(1-2**(1-p)),c=D-2**(3-p)*p*(p-1)/2;for(const u of [.01,.02,.04,.08]){const z=(1+u)/2,H=(1-z**p-(1-z)**p)/(z*(1-z));t(Math.abs((H-D)/u**2-c)<.005,"050 center")}}
for(let k=1;k<=20;k++){const d=k/1000000,E=(Math.asin(Math.sqrt(d))-Math.PI/2*d/(1+Math.sqrt(1-d)))/Math.sqrt(1-d);t(Math.abs((E-Math.sqrt(d))/d+Math.PI/4)<.01,"051 next")}
for(const x of [.1,.5,1,2,3,5,10,20]){const Dm=x*x-Math.SQRT2*x+1,Dp=x*x+Math.SQRT2*x+1;const f=(x/(2*Math.SQRT2))*(1/Dm-1/Dp);t(Math.abs(f-x*x/(1+x**4))<1e-12,"052 decomposition")}
for(const R of [1,2,3,4,5,10]){let sum=0,N=4000;for(let i=0;i<N;i++){const u=(i+.5)/N;sum+=1/(1+(u/R)**4)/N}const val=R**4*(sum-1);t(val>=-.200001&&val<=-.2+1/(9*R**4)+.000001,"052 tail")}
for(let k=1;k<=20;k++){const y=k/100000;let z=y;for(let i=0;i<10;i++)z=y*Math.exp(-z);t(Math.abs((z+z*z/2-y)/y**2+.5)<.001,"053 negative")}
return n}
console.log('通过：'+tests());
