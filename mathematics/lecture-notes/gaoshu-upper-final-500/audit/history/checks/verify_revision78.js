"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l);
function simp(fn,l,r,n=2000){let h=(r-l)/n,s=fn(l)+fn(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
function bis(fn,l,r){let fl=fn(l);for(let i=0;i<60;i++){let m=(l+r)/2;if(fn(m)*fl>0)l=m;else r=m}return(l+r)/2}
for(const m of [1,2,5,10,30,100]){let I=simp(t=>(1-t*t)**m,-1,1);ok(I>=1/Math.sqrt(2*m)-1e-10&&I<=Math.sqrt(Math.PI/m)+1e-10,"normalization");for(let j=1;j<20;j++){let x=j/20;let J=simp(t=>(1-t*t)**m,x,1);let z=(1-x*x)**(m+1)/(2*(m+1));ok(J>=z*(1-1e-6)&&J<=z/x*(1+1e-6),"tail bounds")}}
for(const alpha of [.15,.5,1,2]){let r=Math.sqrt(-Math.expm1(-alpha));for(const m of [200,1000,5000]){let I=simp(t=>Math.exp(m*Math.log1p(-t*t)),-1,1,12000);
function logTail(x){let z=1-x*x;let J=simp(v=>Math.exp(m*Math.log1p(-v/m))/Math.sqrt(1-z*(1-v/m)),0,Math.min(m,45),4000);return (m+1)*Math.log(z)-Math.log(2*m)+Math.log(J)-Math.log(I)}
let x=bis(x=>logTail(x)+alpha*m,r*.5,(1+r)/2);near(logTail(x),-alpha*m,1e-10,"quantile residual");ok(Math.abs(x-r)<.04,"scale");ok(Math.abs(m*(x-r)/Math.log(m)+(1-r*r)/(4*r))<.25,"log correction")}}
for(const p of [1.1,1.4,1.9,2,2.1,2.5,2.9,3,3.1,3.5,3.9]){let D=4*(1-2**(1-p)),prev=D;for(let j=1;j<100;j++){let t=(1-j/100)/2;let h=(-Math.expm1(p*Math.log1p(-t))-t**p)/(t*(1-t));ok(h>=Math.min(D,p)-1e-11&&h<=Math.max(D,p)+1e-11,"sharp bounds");if(p===2||p===3)near(h,p,1e-12,"identity");else ok((h-prev)*(p-D)>-1e-12,"monotonicity");prev=h}}
const E=(a,U)=>a===0?U:Math.expm1(a*U)/a;
for(const L of [20,100,500,1000])for(const lambda of [-8,-3,-1,-.01,0,.01,1,3,8]){let U=L+Math.log((1+Math.sqrt(1+4*Math.exp(-2*L)))/2);let F=(E(-lambda/L,U)+E(-2-lambda/L,U))/2;let phi=lambda===0?1:-Math.expm1(-lambda)/lambda;
near(L*(F-L*phi/2-.25),-lambda/8,Math.abs(lambda)**2/(8*L)+1e-5,"uniform correction")}
for(const p of [-3,-1,0,1,1.5,2,4])for(const x of [.1,.5,2,5]){let U=Math.asinh(x),F=(E(1-p,U)+E(-1-p,U))/2;near(F,simp(t=>Math.exp(-p*Math.asinh(t)),0,x,4000),1e-9,"primitive")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
