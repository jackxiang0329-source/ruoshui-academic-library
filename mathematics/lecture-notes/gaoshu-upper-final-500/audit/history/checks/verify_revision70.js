"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
for(const h of [.2,1,2,4,10]){let M=2*Math.atan(h/2),G=x=>Math.atan(x+h)-Math.atan(x);near(G(-h/2),M,1e-13,"maximum");for(const f of [.1,.25,.5,.75,.99]){let theta=f*M,L=Math.sqrt(h*h-4+4*h/Math.tan(theta));near(G(-h/2-L/2),theta,1e-12,"left level");near(G(-h/2+L/2),theta,1e-12,"right level");ok(G(-h/2+L/4)>theta,"inside level");ok(G(-h/2+L)>0&&G(-h/2+L)<theta,"outside level")}let d=1e-7,L=2*Math.sqrt(h*(1/Math.tan(M-d)-1/Math.tan(M)));near(L/Math.sqrt(d),2*Math.sqrt(h)/Math.sin(M),2e-6,"peak coefficient");let R=1e5;near(simpson(Math.atan,R,R+h,100)-simpson(Math.atan,-R,-R+h,100),Math.PI*h,1e-5,"integral invariant")}
for(const C of [-2,0,1,3])for(const b of [0,.2,2])for(const k of [1,2,3,5]){let w=x=>b+C*(1-x)+(1-x)**3,F=x=>x**k,fp=x=>k*x**(k-1);let D=simpson(x=>fp(x)*w(x)-C*F(x),0,1);near(D,b+simpson(x=>3*(1-x)**2*F(x),0,1),1e-11,"positive cone identity");ok(D>=0,"positive cone")}
for(const e of [.1,.01,.001]){let w1=-1,g=3;ok(w1+g*e/3<0,"endpoint negative witness");near(simpson(t=>t*t,0,1)*e,e/3,1e-13,"endpoint ramp")}
function sinc(u){return u===0?1:Math.sin(u)/u}
function P(n,x){let s=n*x;for(let k=1;k<n;k++)s+=(n-k)/k*Math.sin(2*k*x);return s}
for(const n of [1,2,3,5,10,20])for(const x of [-2.1,-.3,.15,.8,2.4]){let s=n;for(let k=1;k<n;k++)s+=2*(n-k)*Math.cos(2*k*x);near(s,(Math.sin(n*x)/Math.sin(x))**2,1e-10,"frequency identity");near(P(n,x),simpson(t=>{let v=Math.sin(t);return Math.abs(v)<1e-12?n*n:(Math.sin(n*t)/v)**2},0,x),1e-8,"primitive")}
for(const n of [20,50,100,200])for(const z of [-4,-1,-.2,.2,1,4]){let H=simpson(u=>sinc(u)**2,0,z),Q=n*n*(P(n,z/n)/n-H),target=z/6-Math.sin(2*z)/12;near(Q,target,20*Math.abs(z)**3/n**2+1e-8,"scaled correction")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
