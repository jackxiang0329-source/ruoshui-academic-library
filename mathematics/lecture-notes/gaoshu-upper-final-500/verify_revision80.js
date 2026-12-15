"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
const d=k=>1/(Math.sqrt(k+1)+Math.sqrt(k));
function energy(n,p){let s=0;for(let k=1;k<=n;k++)s+=d(k)**p;return s}
let n=300000,C=energy(n,2)-Math.log(n)/4;
for(const lam of [-2,-1,-.3,0,.3,1,2]){let target=C-Math.log(2)/2*(-Math.expm1(-lam)),prev=null;for(const m of [1000,10000,100000]){let p=2+2*lam/Math.log(m),phi=lam===0?1:-Math.expm1(-lam)/lam;let value=energy(m,p)-Math.log(m)*phi/4,err=Math.abs(value-target);ok(err<2,"energy finite part");if(prev!==null&&lam!==0)ok(err<=prev+0.0001,"energy convergence");prev=err}}
for(const a of [0,.5,1,3])for(const b of [.5,1,2,4])for(const c of [.5,1,3,4]){let L=(b+c)/2,U=Math.sqrt(a*a+(b*b+c*c)/2);function F(x){return (Math.hypot(x-a,b)+Math.hypot(x+a,c))/2}
for(let j=-25;j<=25;j++){let x=j*.4;ok(F(x)>=Math.hypot(x,L)-1e-12&&F(x)<=Math.hypot(x,U)+1e-12,"envelopes")}
if(b!==c){let x=a*(b+c)/(c-b);near(F(x),Math.hypot(x,L),1e-12,"lower equality")}
if(a>0){let x=(b*b-c*c)/(4*a);near(F(x),Math.hypot(x,U),1e-12,"upper equality")}
for(const sign of [-1,1]){let x=sign*1e4;let stable=.5*(b*b/(Math.hypot(x-a,b)+Math.abs(x-a))+c*c/(Math.hypot(x+a,c)+Math.abs(x+a)));near(x*stable,sign*(b*b+c*c)/4,.001,"asymptote")}}
function integrate(fn,l,r,N=10000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
// t=e^u: truncate tails with parameters chosen away from the two critical exponents.
function K(p){return integrate(u=>Math.exp((1-p)*u)/(1+Math.exp(2*u)),-70,70)}
function J(p){return integrate(u=>Math.exp((3-p)*u)/(1+Math.exp(2*u)),-70,70)}
function IScaled(p,a){return integrate(u=>Math.exp(u-p*Math.log(a+Math.exp(u)))/(1+Math.exp(2*u)),-70,70)/p}
function RScaled(p,a){return integrate(u=>Math.exp(3*u-p*Math.log(a+Math.exp(u)))/(1+Math.exp(2*u)),-70,70)/p}
for(const p of [.2,.4,.6])near(IScaled(p,1e-6),K(p)/p,.025,"first subcritical");
for(const p of [1.3,1.7,2,2.4,2.6])near(RScaled(p,1e-6),J(p)/p,.025,"remainder subcritical");
for(const a of [.001,.01,.1,.5,1,2,10,100]){let exact=a*(-Math.log(a)+Math.PI*a/2)/(1+a*a);near(a*IScaled(1,a),exact,1e-9,"exact p1");let b=1/a;near(exact+b*(-Math.log(b)+Math.PI*b/2)/(1+b*b),Math.PI/2,1e-12,"reciprocal")}
for(const a of [1e-4,1e-6,1e-8])near(RScaled(3,a)/Math.log(1/a),1/3,.08,"critical remainder");
for(const p of [3.5,4,5,6]){let a=1e-5;let r=integrate(u=>Math.exp(3*u-p*Math.log1p(Math.exp(u)))/(1+a*a*Math.exp(2*u)),-60,60)/p;near(r,2/(p*(p-1)*(p-2)*(p-3)),.025,"supercritical remainder")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
