"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
for(const n of [1,2,3,4,5,6])for(const e of [-.001,-.0001,.0001,.001]){let r=n+e,lam=r*r,delta=e*(2*n+e),B=-Math.tan(Math.PI*r/2)/(r*r),y=x=>(1-Math.cos(r*x))/(r*r)+B*Math.sin(r*x);near(y(0),0,1e-12,"left boundary");near(y(Math.PI),0,1e-9,"right boundary");for(const x of [.2,.7,1.4,2.6]){let U=(1-Math.cos(n*x))/(n*n),R=n%2?4*Math.sin(n*x)/(Math.PI*n):0,Q=U+(n%2?2*x*Math.cos(n*x)/(Math.PI*n*n)-3*Math.sin(n*x)/(Math.PI*n**3):0);near(delta*y(x),R,12*Math.abs(e),"residue");near(y(x)-R/delta,Q,12*Math.abs(e),"finite part");}}
for(const p of [-2,0,1.5])for(const q of [-1,.5,2])for(const s of [10,30,100])for(const t of [.3,.5,1,2,3]){let err=Math.sin((t*s)**2)/(t*s)-Math.sin(s*s)/s;ok(Math.abs(err)<=(1+1/.3)/s+1e-13,"uniform counterexample");near(Math.exp(q*Math.log(t)+err)/t**q,Math.exp(err),1e-13,"ratio")}
for(const k of [10,100,1000]){let s=Math.sqrt(2*k*Math.PI),v=Math.sqrt((2*k+1)*Math.PI);near((2*s*Math.cos(s*s)-Math.sin(s*s)/s)/s,2,1e-12,"positive subsequence");near((2*v*Math.cos(v*v)-Math.sin(v*v)/v)/v,-2,1e-12,"negative subsequence")}
const a=Math.PI/2;
for(let n=2;n<=12;n++)for(const u of [-1.3,-.5,.2,.8,a]){let F=m=>simpson(v=>v**m*Math.cos(v),0,u);near(F(n),Math.sin(u)*u**n+n*u**(n-1)*Math.cos(u)-n*(n-1)*F(n-2),1e-8,"primitive recurrence")}
for(const n of [10,25,50,100,200]){let z=simpson(t=>(1-t)**n*Math.sin(a*t)/a,0,1,20000),lead=1/((n+1)*(n+2)),next=a*a/((n+1)*(n+2)*(n+3)*(n+4)),bound=a**4/((n+1)*(n+2)*(n+3)*(n+4)*(n+5)*(n+6));ok(Math.abs(z-lead+next)<=bound+1e-12,"uniform moment remainder");near(n**4*(z-lead),-a*a,30/n,"fourth order defect")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
