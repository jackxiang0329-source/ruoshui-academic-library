"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simp(f,l,r,n=8000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
for(let n=1;n<=7;n++)for(const x of [.2,.8,1.5,2.5]){let G=m=>simp(t=>t**(2*m)*Math.exp(-t*t),0,x);near(G(n),(2*n-1)/2*G(n-1)-x**(2*n-1)*Math.exp(-x*x)/2,1e-9,"Gaussian recurrence")}
for(const c of [-2,-1,0,1,2]){let exact=simp(v=>Math.exp(-c*v-v*v/2),0,30);let prev=Infinity;for(const n of [100,400,1600,6400]){let val=simp(v=>Math.exp((n-.5)*Math.log1p(v/(Math.sqrt(n)+c))-Math.sqrt(n)*v),0,60);let err=Math.abs(val-exact);ok(err<prev,"critical convergence sample");near(val,exact,12/Math.sqrt(n),"Gaussian limit");prev=err}}
const f=x=>-Math.log(Math.log(Math.E+x)),fp=x=>-1/((Math.E+x)*Math.log(Math.E+x)),fpp=x=>(Math.log(Math.E+x)+1)/((Math.E+x)**2*Math.log(Math.E+x)**2);
for(const R of [.2,1,5,20,100]){near(f(0)-f(R),-R*fp(R)+simp(t=>t*fpp(t),0,R),2e-9,"curvature identity");ok(fpp(R)>0&&fp(R)<0,"convex example")}
for(const x of [10,100,1000,10000]){let ratio=x*x*Math.log(x)*fpp(x);near(ratio,1,2/Math.log(x)+6/x,"counterexample tail")}
function tail(p,L){return simp(s=>Math.exp(-s)*(1+s/L)**(-p),0,60)}
for(const p of [-3,-1,0,.5,1,2,4])for(const L of [20,50,100,200]){let T=tail(p,L);near(T,1-p/L,30/L**2,"tail expansion");near(L*(T-1),-p,30/L,"next coefficient")}
for(const p of [-2,0,.5,1,2,3]){let J=x=>tail(p,Math.log(x))*Math.log(x)**(-p)/x;let B=x=>p===1?Math.log(Math.log(x)):(Math.log(x)**(1-p)-1)/(1-p);let u=x=>2-B(x)-x*J(x);for(const x of [3,5,10,30]){let h=1e-4*x;near((u(x+h)-u(x-h))/(2*h),-J(x),2e-6,"boundary solution derivative")}}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
